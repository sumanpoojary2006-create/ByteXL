"""ByteXL catalogue, source review import and verified approval-gated publishing."""
import hashlib
import json
import time
from datetime import datetime, timezone
from urllib.parse import quote

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
import reviews

router = APIRouter(prefix='/reviews/api/library')
_reader = None


def configure(reader):
    global _reader
    _reader = reader


def cached_read(key, path, refresh=False, ttl=900):
    with reviews.database() as db:
        db.execute('CREATE TABLE IF NOT EXISTS review_source_cache (key TEXT PRIMARY KEY, body TEXT NOT NULL, refreshed REAL NOT NULL)')
        row = db.execute('SELECT body, refreshed FROM review_source_cache WHERE key=?', (key,)).fetchone()
    if row and not refresh and time.time()-row[1] < ttl:
        return json.loads(row[0]), row[1]
    if _reader is None:
        raise HTTPException(503, 'ByteXL reading access is not connected.')
    result = _reader(path)
    if not isinstance(result, dict) or result.get('status') == 'failed':
        raise HTTPException(502, 'ByteXL could not return this reading.')
    stamp = time.time()
    with reviews.database() as db:
        db.execute('INSERT OR REPLACE INTO review_source_cache VALUES(?,?,?)', (key, json.dumps(result), stamp))
    return result, stamp


def authors_for(item):
    authors = [{'_id':str(person.get('_id') or ''), 'name':str(person.get('name') or 'Unattributed')}
               for person in item.get('authors') or [] if isinstance(person,dict) and person.get('_id')]
    if not authors:
        creator = item.get('createdBy') or {}
        if creator.get('_id'):
            authors = [{'_id':str(creator['_id']), 'name':str(creator.get('name') or 'Author not named by ByteXL')}]
    return authors


def catalogue(refresh=False):
    result, stamp = cached_read('catalogue', '/api/content/v2/list?pageSize=10000', refresh=refresh, ttl=300)
    raw = result.get('items') or result.get('data') or []
    if not isinstance(raw, list):
        raise HTTPException(502, 'ByteXL returned an unexpected catalogue format.')
    total = result.get('total', len(raw))
    if total > len(raw):
        # Explicitly paginate rather than silently hiding courses.
        all_items = list(raw)
        page_size = result.get('pageSize') or len(raw) or 100
        for page in range(2, (int(total)+int(page_size)-1)//int(page_size)+1):
            batch, _ = cached_read('catalogue-page-'+str(page), f'/api/content/v2/list?pageSize={page_size}&page={page}', refresh=refresh, ttl=300)
            all_items.extend(batch.get('items') or [])
        raw = list({item['_id']:item for item in all_items if item.get('_id')}.values())
    return raw, stamp


def may_read_course(course, user):
    if user['role'] == 'reviewer':
        return True
    return bool(user.get('bytexlId')) and any(p['_id'] == user['bytexlId'] for p in authors_for(course))


def course_entry(course_id, user):
    raw, stamp = catalogue()
    course = next((item for item in raw if item.get('_id') == course_id), None)
    if course is None or not may_read_course(course, user):
        raise HTTPException(404, 'ByteXL reading collection not found for this content lead.')
    return course


def get_tree(course_id, user, refresh=False):
    entry = course_entry(course_id, user)
    result, stamp = cached_read('course:'+course_id, '/api/content/'+quote(course_id,safe=''), refresh=refresh)
    content = result.get('data')
    if not isinstance(content,dict):
        raise HTTPException(502, 'ByteXL did not return the collection structure.')
    return entry, content, stamp


def read_topic(course_id, page_id, user, refresh=False):
    entry, content, _ = get_tree(course_id,user)
    section = next((section for section in content.get('contentSections') or []
                    if any(page.get('_id') == page_id for page in section.get('contentPages') or [])), None)
    if section is None:
        raise HTTPException(404, 'This topic does not belong to the selected collection.')
    result, stamp = cached_read('topic:'+page_id, '/api/content-page/'+quote(page_id,safe=''), refresh=refresh, ttl=300)
    page = result.get('data')
    if not isinstance(page,dict):
        raise HTTPException(502, 'ByteXL did not return the reading content.')
    return {'id':page['_id'], 'title':page.get('title') or 'Untitled reading', 'courseId':course_id,
            'course':entry.get('title') or content.get('title'), 'sectionId':section.get('_id'), 'section':section.get('title'),
            'authors':authors_for(entry), 'content':page.get('markdown') or '', 'publishStatus':page.get('publishStatus') or 'Not supplied',
            'created':page.get('created'), 'updated':page.get('updated'), 'createdBy':page.get('createdBy'), 'updatedBy':page.get('updatedBy'),
            'sourceHash':hashlib.sha256(str(page.get('markdown') or '').encode()).hexdigest(),
            'syncedAt':datetime.fromtimestamp(stamp, timezone.utc).isoformat()}


@router.get('/courses')
def list_courses(refresh: bool = False, user=Depends(reviews.identity)):
    entries, stamp = catalogue(refresh=refresh)
    allowed = [item for item in entries if may_read_course(item,user)]
    # Collection details are the authoritative structure; list counts can lag.
    with reviews.database() as db:
        rows=db.execute("SELECT key,body FROM review_source_cache WHERE key LIKE 'course:%'").fetchall()
    indexed={key.split(':',1)[1]:json.loads(body).get('data',{}) for key,body in rows}
    courses = [{'id':item['_id'], 'title':item.get('title') or 'Untitled collection',
                'chapterCount':len(indexed[item['_id']].get('contentSections') or []) if item['_id'] in indexed else item.get('chapterCount') or 0,
                'topicCount':sum(len(section.get('contentPages') or []) for section in indexed[item['_id']].get('contentSections') or []) if item['_id'] in indexed else item.get('topicCount') or 0,
                'updated':item.get('lastUpdatedAt'), 'authors':authors_for(item)} for item in allowed]
    authors = {person['_id']:person for item in courses for person in item['authors']}
    return {'courses':courses, 'authors':list(authors.values()), 'courseCount':len(courses),
            'topicCount':sum(item['topicCount'] for item in courses),
            'syncedAt':datetime.fromtimestamp(stamp, timezone.utc).isoformat()}


@router.get('/courses/{course_id}')
def collection(course_id: str, refresh: bool = False, user=Depends(reviews.identity)):
    entry, content, stamp = get_tree(course_id,user,refresh)
    return {'id':course_id, 'title':entry.get('title'), 'authors':authors_for(entry),
            'updated':content.get('updated'), 'created':content.get('created'),
            'sections':[{'id':section.get('_id'), 'title':section.get('title'),
                         'topics':[{'id':p.get('_id'), 'title':p.get('title'), 'publishStatus':p.get('publishStatus')}
                                   for p in section.get('contentPages') or []]} for section in content.get('contentSections') or []],
            'syncedAt':datetime.fromtimestamp(stamp, timezone.utc).isoformat()}


@router.get('/courses/{course_id}/topics/{page_id}')
def topic(course_id: str, page_id: str, refresh: bool = False, user=Depends(reviews.identity)):
    return read_topic(course_id,page_id,user,refresh)


class ImportTopic(BaseModel):
    criteria: str


@router.post('/courses/{course_id}/topics/{page_id}/import', status_code=201)
def import_topic(course_id: str, page_id: str, payload: ImportTopic, user=Depends(reviews.identity)):
    reviews.require(user,'author')
    if not payload.criteria.strip() or len(payload.criteria)>3000:
        raise HTTPException(400,'Add the completion checklist before creating the review draft.')
    page = read_topic(course_id,page_id,user,refresh=True)
    if not page['content'].strip():
        raise HTTPException(400,'This ByteXL topic has no reading content to review.')
    if len(page['content'])>250000:
        raise HTTPException(400,'This reading is too large for a single review. Split it into smaller units.')
    # Do not manufacture a review request. Import creates a private draft only.
    # The content lead must explicitly submit it in a separate action.
    with reviews.database() as db:
        for row in db.execute('SELECT body FROM reviews'):
            existing=json.loads(row[0])
            if reviews.own(existing,user) and existing.get('source',{}).get('pageId')==page_id and existing['status']!='Approved':
                raise HTTPException(409,'This reading already has an open review. Open it from My readings.')
        draft=reviews.build_draft(reviews.NewReview(title=page['title'],course=page['course'],kind='Reading',content=page['content'],criteria=payload.criteria),user)
        draft['source']={'provider':'ByteXL','courseId':course_id,'pageId':page_id,'sectionId':page['sectionId'],
                         'section':page['section'],'updated':page['updated'],'publishStatus':page['publishStatus'],
                         'sourceHash':page['sourceHash'],'importedAt':page['syncedAt']}
        db.execute('INSERT INTO reviews VALUES(?,?,?)',(draft['id'],draft['sequence'],json.dumps(draft)))
    return draft


@router.post('/courses/{course_id}/units/{section_id}/import',status_code=201)
def import_unit(course_id: str, section_id: str, payload: ImportTopic, user=Depends(reviews.identity)):
    reviews.require(user,'author')
    if not payload.criteria.strip() or len(payload.criteria)>3000:
        raise HTTPException(400,'Add the completion checklist for the whole unit.')
    entry,tree,_=get_tree(course_id,user,refresh=True)
    section=next((section for section in tree.get('contentSections') or [] if section.get('_id')==section_id),None)
    if section is None or not section.get('contentPages'):
        raise HTTPException(404,'This unit has no readings or does not belong to your collection.')
    pages=[read_topic(course_id,page['_id'],user,refresh=True) for page in section['contentPages']]
    if any(not page['content'].strip() or len(page['content'])>250000 for page in pages):
        raise HTTPException(400,'Every reading needs reviewable text. Complete empty readings or split oversized readings before submitting this unit.')
    with reviews.database() as db:
        existing=[json.loads(row[0]) for row in db.execute('SELECT body FROM reviews')]
        duplicate=next((r for r in existing if reviews.own(r,user) and r['kind']=='Unit' and r.get('source',{}).get('courseId')==course_id and r.get('source',{}).get('sectionId')==section_id and r['status']!='Approved'),None)
        if duplicate:
            return reviews.detail_view(db,duplicate,user)
        title=section.get('title') or 'Untitled unit'
        overview='# '+title+'\n\nRead every reading below, check the unit flow, and leave unit feedback here or passage comments inside each reading.\n\n'+'\n'.join('- '+page['title'] for page in pages)
        unit=reviews.build_draft(reviews.NewReview(title=title,course=entry.get('title') or 'ByteXL collection',kind='Unit',content=overview,criteria=payload.criteria),user)
        unit['source']={'provider':'ByteXL','courseId':course_id,'sectionId':section_id,'section':title}
        unit['unitMembers']=[];snapshots=[]
        for page in pages:
            child=next((r for r in existing if reviews.own(r,user) and r.get('source',{}).get('pageId')==page['id'] and r['status']!='Approved'),None)
            if child and child.get('unitId'):
                raise HTTPException(409,'A reading already belongs to another open unit review. Finish that review first.')
            if child and child.get('publication',{}).get('status') in ('Pushing','Unconfirmed'):
                raise HTTPException(409,'Verify the pending ByteXL push before grouping this unit.')
            if child is None:
                child=reviews.build_draft(reviews.NewReview(title=page['title'],course=page['course'],kind='Reading',content=page['content'],criteria=payload.criteria),user)
                child['source']={'provider':'ByteXL','courseId':course_id,'pageId':page['id'],'sectionId':section_id,'section':title,
                    'updated':page['updated'],'publishStatus':page['publishStatus'],'sourceHash':page['sourceHash'],'importedAt':page['syncedAt']}
                db.execute('INSERT INTO reviews VALUES(?,?,?)',(child['id'],child['sequence'],json.dumps(child)))
            child['unitId']=unit['id'];reviews.unit_touch(db,child,'Added to unit '+title,user)
            unit['unitMembers'].append(child['id'])
            snapshots.append({'id':child['id'],'title':child['title'],'version':len(child['versions'])})
        unit['versions'][0]['readings']=snapshots
        db.execute('INSERT INTO reviews VALUES(?,?,?)',(unit['id'],unit['sequence'],json.dumps(unit)))
        return reviews.detail_view(db,unit,user)


class ManagerStart(BaseModel):
    authorId: str


@router.post('/courses/{course_id}/topics/{page_id}/start-review', status_code=201)
def start_manager_review(course_id: str, page_id: str, payload: ManagerStart, user=Depends(reviews.identity)):
    """Explicitly review an already-published version, never a private draft."""
    reviews.require(user,'reviewer')
    page=read_topic(course_id,page_id,user,refresh=True)
    if page['publishStatus']!='published':
        raise HTTPException(409,'The content lead must submit this unpublished reading before you can review it.')
    owners={author['_id'] for author in page['authors']}
    owner=next((person for person in reviews.team() if person['role']=='author' and person.get('bytexlId')==payload.authorId and payload.authorId in owners),None)
    if owner is None:
        raise HTTPException(400,'Choose a content lead listed as an author of this ByteXL collection.')
    if not page['content'].strip() or len(page['content'])>250000:
        raise HTTPException(400,'This topic cannot be opened as one review unit.')
    with reviews.database() as db:
        for row in db.execute('SELECT body FROM reviews'):
            existing=json.loads(row[0])
            if existing.get('source',{}).get('pageId')==page_id and existing['status']!='Approved':
                if not existing.get('submittedVersion'):
                    raise HTTPException(409,'The content lead has a private draft for this topic. Ask them to submit it first.')
                return reviews.view(existing,user)
        draft=reviews.build_draft(reviews.NewReview(title=page['title'],course=page['course'],kind='Reading',content=page['content'],criteria='Review the current published reading and complete the agreed change requests.'),owner)
        draft['source']={'provider':'ByteXL','courseId':course_id,'pageId':page_id,'sectionId':page['sectionId'],'section':page['section'],'updated':page['updated'],'publishStatus':page['publishStatus'],'sourceHash':page['sourceHash'],'importedAt':page['syncedAt']}
        draft['status']=draft['managerStatus']='In review'
        draft['submittedVersion']=1
        draft['managerUpdated']=draft['updated']
        draft['history'].append({'at':reviews.now(),'by':user['name'],'action':'Started review of published ByteXL version','visibleToManager':True})
        db.execute('INSERT INTO reviews VALUES(?,?,?)',(draft['id'],draft['sequence'],json.dumps(draft)))
    return reviews.view(draft,user)


_writer=None


def configure_writer(writer):
    global _writer
    _writer=writer


def content_hash(text):
    return hashlib.sha256(str(text or '').encode()).hexdigest()


def publication_record(review_id,user):
    reviews.require(user,'author')
    with reviews.database() as db:
        r=reviews.find(db,review_id)
        reviews.access(r,user)
        if r.get('unitId'):
            parent=reviews.find(db,r['unitId'])
            if parent['status']!='Approved' or parent.get('approvedVersion')!=len(parent['versions']):
                raise HTTPException(409,'The manager must approve the whole unit before its readings can be pushed to ByteXL.')
    if r['status']!='Approved' or r.get('approvedVersion')!=len(r['versions']):
        raise HTTPException(409,'Only the current manager-approved version can be pushed to ByteXL.')
    if any(t['required'] and t['state']!='Resolved' for t in r['threads']):
        raise HTTPException(409,'All required changes must be verified before pushing.')
    if not r.get('source',{}).get('pageId') or r['source'].get('provider')!='ByteXL':
        raise HTTPException(400,'This review is not linked to an existing ByteXL reading.')
    return r


def fresh_publication_source(r,user):
    source=r['source']
    page=read_topic(source['courseId'],source['pageId'],user,refresh=True)
    target=r['versions'][r['approvedVersion']-1]['content']
    actual=page['sourceHash']
    if actual not in (source['sourceHash'],content_hash(target)):
        raise HTTPException(409,'The live ByteXL reading changed after this review started. Import and review the latest version before overwriting it.')
    return page,target


@router.get('/reviews/{review_id}/publish-preview')
def publish_preview(review_id: str,user=Depends(reviews.identity)):
    import difflib
    r=publication_record(review_id,user)
    page,target=fresh_publication_source(r,user)
    changes=list(difflib.unified_diff(page['content'].splitlines(),target.splitlines(),fromfile='Live ByteXL version',tofile='Manager-approved version',lineterm=''))
    return {'reviewId':review_id,'sequence':r['sequence'],'version':r['approvedVersion'],'course':page['course'],'title':page['title'],
            'pageId':page['id'],'sourceHash':page['sourceHash'],'targetHash':content_hash(target),
            'alreadyPublished':page['sourceHash']==content_hash(target),'publishStatus':page['publishStatus'],
            'diff':'\n'.join(changes),'added':sum(line.startswith('+') and not line.startswith('+++') for line in changes),
            'removed':sum(line.startswith('-') and not line.startswith('---') for line in changes)}


class PublishApproved(BaseModel):
    sequence: int
    version: int
    sourceHash: str
    confirmed: bool = False


@router.post('/reviews/{review_id}/publish')
def publish_approved(review_id: str,payload: PublishApproved,user=Depends(reviews.identity)):
    if not payload.confirmed:
        raise HTTPException(400,'Preview and confirm the exact approved changes before pushing.')
    r=publication_record(review_id,user)
    if r['sequence']!=payload.sequence or r['approvedVersion']!=payload.version:
        raise HTTPException(409,'The review changed. Preview the approved version again.')
    if r.get('publication',{}).get('status')=='Pushing':
        raise HTTPException(409,'A push is already in progress. Refresh to check its result.')
    page,target=fresh_publication_source(r,user)
    target_hash=content_hash(target)
    if page['sourceHash']!=payload.sourceHash:
        raise HTTPException(409,'The live reading changed since the preview. Open a new preview.')
    if page['sourceHash']!=target_hash and _writer is None:
        raise HTTPException(503,'ByteXL publishing is not connected on this server.')
    # Hold a local publication lock across the external request so an approved
    # version cannot be edited while its push is being applied.
    with reviews.database() as db:
        latest=reviews.find(db,review_id)
        if latest.get('unitId'):
            parent=reviews.find(db,latest['unitId'])
            if parent['status']!='Approved' or parent.get('approvedVersion')!=len(parent['versions']):
                raise HTTPException(409,'The whole unit changed. It needs manager approval again before publishing.')
        if latest['sequence']!=r['sequence']:
            raise HTTPException(409,'The review changed. Preview it again.')
        if latest.get('publication',{}).get('status')=='Pushing':
            raise HTTPException(409,'A push is already in progress.')
        latest['publication']={'status':'Pushing','version':payload.version,'targetHash':target_hash,'by':user['name'],'at':reviews.now()}
        latest['sequence']+=1
        reviews.store(db,latest)
    error=None
    try:
        if page['sourceHash']!=target_hash:
            # Preserve all fields and existing publication status; only the
            # approved Markdown changes. Keep a durable pre-push backup.
            original,_=cached_read('topic:'+page['id'],'/api/content-page/'+quote(page['id'],safe=''),refresh=True,ttl=0)
            source_page=original.get('data') or {}
            if content_hash(source_page.get('markdown'))!=page['sourceHash']:
                raise HTTPException(409,'The live reading changed immediately before the push. No update was sent.')
            with reviews.database() as db:
                db.execute('CREATE TABLE IF NOT EXISTS review_publish_backups (review_id TEXT, version INTEGER, created TEXT, body TEXT)')
                db.execute('INSERT INTO review_publish_backups VALUES(?,?,?,?)',(review_id,payload.version,reviews.now(),json.dumps(source_page)))
            updated=dict(source_page,markdown=target)
            _writer(updated)
    except Exception as exc:
        error=exc
    # A timeout can occur after an upstream save. Always read the actual result,
    # so retries of a successful push do not blindly repeat the write.
    verified=False
    try:
        check=read_topic(r['source']['courseId'],r['source']['pageId'],user,refresh=True)
        verified=check['sourceHash']==target_hash
    except Exception:
        check=None
    with reviews.database() as db:
        saved=reviews.find(db,review_id)
        status='Published' if verified else ('Failed' if check is not None else 'Unconfirmed')
        saved['publication']={'status':status,'version':payload.version,'targetHash':target_hash,'by':user['name'],'at':reviews.now()}
        if verified:
            saved['source']['sourceHash']=target_hash
            saved['source']['updated']=check['updated']
            saved['source']['publishStatus']=check['publishStatus']
        saved['sequence']+=1
        saved['updated']=reviews.now()
        saved['history'].append({'by':user['name'],'at':saved['updated'],'action':'Pushed approved version to ByteXL' if verified else 'ByteXL push '+status.lower(),'visibleToManager':True})
        reviews.store(db,saved)
    if not verified:
        detail='The ByteXL update could not be verified. Refresh the reading and retry verification before making further edits.' if check is None else 'ByteXL did not return the approved content. Your review is preserved; refresh and retry the push.'
        if isinstance(error,HTTPException) and error.status_code==409:
            detail=error.detail
        raise HTTPException(502,detail)
    return reviews.view(saved,user)


@router.post('/reviews/{review_id}/verify-push')
def verify_push(review_id: str,user=Depends(reviews.identity)):
    """Recover a push interrupted by a server restart without resending a save."""
    r=publication_record(review_id,user)
    publication=r.get('publication') or {}
    if publication.get('status') not in ('Pushing','Unconfirmed'):
        return reviews.view(r,user)
    source=r['source']
    page=read_topic(source['courseId'],source['pageId'],user,refresh=True)
    target_hash=content_hash(r['versions'][r['approvedVersion']-1]['content'])
    if page['sourceHash']!=target_hash:
        try:
            started=datetime.fromisoformat(publication['at'])
            age=(datetime.now(timezone.utc)-started).total_seconds()
        except (KeyError,ValueError):
            age=0
        if publication['status']=='Pushing' and age<300:
            raise HTTPException(409,'The push may still be running. Wait before checking again.')
        status='Failed'
    else:
        status='Published'
    with reviews.database() as db:
        saved=reviews.find(db,review_id)
        if saved['sequence']!=r['sequence']:
            raise HTTPException(409,'The publication state changed. Refresh it again.')
        saved['publication']=dict(publication,status=status,verifiedAt=reviews.now())
        if status=='Published':
            saved['source']['sourceHash']=target_hash
            saved['source']['updated']=page['updated']
        saved['sequence']+=1
        saved['history'].append({'at':reviews.now(),'by':user['name'],'action':'Verified interrupted ByteXL push: '+status,'visibleToManager':True})
        reviews.store(db,saved)
    return reviews.view(saved,user)
