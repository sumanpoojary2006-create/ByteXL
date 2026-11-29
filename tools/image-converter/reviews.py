"""Versioned content reviews with owner isolation and private image evidence."""
import io
import json
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, File, HTTPException, Response, UploadFile
from PIL import Image, UnidentifiedImageError
from pydantic import BaseModel, Field

from review_auth import identity, public_config, team

router = APIRouter(prefix='/reviews/api')
ACTIVE = ('Awaiting review', 'In review')
CLOSED = ('Addressed', 'Resolved')
MAX_IMAGE_BYTES = 5 * 1024 * 1024
MAX_ATTACHMENTS = 4


def now():
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def database():
    path = os.getenv('REVIEW_DB_PATH')
    if not path:
        raise HTTPException(503, 'Shared review storage is not configured. Set REVIEW_DB_PATH to a persistent disk location.')
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=10)
    try:
        db.execute('CREATE TABLE IF NOT EXISTS reviews (id TEXT PRIMARY KEY, sequence INTEGER NOT NULL, body TEXT NOT NULL)')
        db.execute('''CREATE TABLE IF NOT EXISTS review_images
                      (id TEXT PRIMARY KEY, review_id TEXT NOT NULL, version INTEGER NOT NULL,
                       owner TEXT NOT NULL, mime TEXT NOT NULL, data BLOB NOT NULL, created TEXT NOT NULL)''')
        db.execute('BEGIN IMMEDIATE')
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


class NewReview(BaseModel):
    title: str = Field(min_length=1, max_length=180)
    course: str = Field(min_length=1, max_length=180)
    kind: str = Field(default='Reading', pattern='^(Reading|README|Outline|Sample reading|Task|Unit)$')
    content: str = Field(min_length=1, max_length=250000)
    criteria: str = Field(min_length=1, max_length=3000)


class Action(BaseModel):
    sequence: int = Field(ge=1)
    action: str
    content: Optional[str] = Field(default=None, max_length=250000)
    text: str = Field(default='', max_length=5000)
    thread: str = Field(default='', max_length=64)
    version: Optional[int] = None
    start: int = Field(default=0, ge=0)
    end: int = Field(default=0, ge=0)
    required: bool = True
    checked: bool = False
    due: str = Field(default='', max_length=40)
    attachments: list[str] = Field(default_factory=list, max_length=MAX_ATTACHMENTS)


def require(user, role):
    if user['role'] != role:
        raise HTTPException(403, 'Only the manager can do this.' if role == 'reviewer' else 'Only the content lead can do this.')


def find(db, review_id):
    row = db.execute('SELECT body FROM reviews WHERE id=?', (review_id,)).fetchone()
    if not row:
        raise HTTPException(404, 'Reading not found.')
    return json.loads(row[0])


def user_key(user):
    return user.get('email') or ('bytexl:' + user['bytexlId'] if user.get('bytexlId') else user.get('id', ''))


def own(r, user):
    # Legacy single-author records have no trustworthy email attribution. They
    # stay inaccessible until explicitly migrated by the platform owner.
    if user.get('bytexlId') and r.get('authorBytexlId'):
        return user['bytexlId'] == r['authorBytexlId']
    return bool(r.get('authorEmail')) and r['authorEmail'] == user.get('email')


def access(r, user):
    if user['role'] == 'author':
        allowed = own(r, user)
    else:
        allowed = bool(r.get('submittedVersion'))
    if not allowed:
        raise HTTPException(404, 'Reading not found.')


def view(r, user):
    """A manager never receives unsubmitted content, even in the API response."""
    result = json.loads(json.dumps(r))
    if user['role'] == 'reviewer':
        upto = r['submittedVersion']
        result['versions'] = [v for v in r['versions'] if v['number'] <= upto]
        result['status'] = r.get('managerStatus', 'Awaiting review')
        if result['status'] == 'Approved':
            result['approvedVersion'] = upto
        result['updated'] = r.get('managerUpdated', r['versions'][upto-1]['at'])
        result['history'] = [h for h in r['history'] if h.get('visibleToManager', True)]
        result['threads'] = [t for t in r['threads'] if t['version'] <= upto]
        result['hasUnsubmittedDraft'] = False
    return result


def store(db, r):
    db.execute('UPDATE reviews SET sequence=?, body=? WHERE id=?', (r['sequence'], json.dumps(r), r['id']))


def attached_message(db, r, payload, user):
    ids = list(dict.fromkeys(payload.attachments))
    linked = {image for t in r['threads'] for m in t['messages'] for image in m.get('attachments', [])}
    linked.update(image for message in r.get('chat',[]) for image in message.get('attachments',[]))
    for image_id in ids:
        row = db.execute('SELECT review_id, owner, version FROM review_images WHERE id=?', (image_id,)).fetchone()
        if not row or row[0] != r['id'] or row[1] != user_key(user) or image_id in linked:
            raise HTTPException(400, 'The screenshot is unavailable for this comment. Upload it again.')
        if row[2] != r['submittedVersion']:
            raise HTTPException(409, 'The reading version changed. Upload the screenshot again.')
    return {'by': user['name'], 'email': user.get('email',''), 'text': payload.text.strip(), 'at': now(), 'attachments': ids}


@router.get('/auth/config')
def auth_config():
    return public_config()


@router.get('/me')
def me(user=Depends(identity)):
    return user


@router.get('/team')
def visible_team(user=Depends(identity)):
    return [p for p in team() if p['role'] == 'author'] if user['role'] == 'reviewer' else []


@router.get('')
def listing(user=Depends(identity)):
    with database() as db:
        records = [json.loads(row[0]) for row in db.execute('SELECT body FROM reviews ORDER BY rowid DESC')]
    result = []
    for record in records:
        if record.get('unitId'):
            continue
        if not (own(record, user) if user['role'] == 'author' else record.get('submittedVersion')):
            continue
        r = view(record, user)
        threads=list(r['threads'])
        if r['kind']=='Unit':
            for member in records:
                if member.get('unitId')==r['id']:
                    threads.extend(view(member,user)['threads'] if user['role']=='reviewer' else member['threads'])
        result.append({k: r[k] for k in ('id', 'title', 'course', 'kind', 'status', 'due', 'updated', 'sequence', 'author', 'authorEmail')}
                      | {'version': len(r['versions']), 'submittedVersion': r.get('submittedVersion'),
                         'open': sum(t['state'] not in CLOSED for t in threads),
                         'requiredOpen': sum(t['required'] and t['state'] not in CLOSED for t in threads), 'unitId':r.get('unitId')})
    return sorted(result, key=lambda r: r['updated'], reverse=True)


def build_draft(payload: NewReview, user):
    require(user, 'author')
    if not all(s.strip() for s in (payload.title, payload.course, payload.content, payload.criteria)):
        raise HTTPException(400, 'Title, course, content and completion criteria are required.')
    manager = next(p for p in team() if p['role'] == 'reviewer')
    stamp = now()
    review = {'id': uuid.uuid4().hex, 'title': payload.title.strip(), 'course': payload.course.strip(), 'kind': payload.kind,
              'criteria': payload.criteria, 'author': user['name'], 'authorEmail': user_key(user), 'authorBytexlId': user.get('bytexlId'),
              'reviewer': manager['name'], 'reviewerEmail': manager.get('email',''), 'status': 'Draft',
              'managerStatus': None, 'submittedVersion': None, 'due': '', 'sequence': 1,
              'updated': stamp, 'approvedVersion': None, 'nextWork': '', 'threads': [], 'chat': [],
              'versions': [{'number': 1, 'content': payload.content, 'at': stamp, 'by': user['name']}],
              'history': [{'at': stamp, 'by': user['name'], 'action': 'Created draft', 'visibleToManager': False}]}
    return review


@router.post('', status_code=201)
def create(payload: NewReview, user=Depends(identity)):
    if payload.kind=='Unit':
        raise HTTPException(400,'Choose a unit from the ByteXL library to include all of its readings.')
    review=build_draft(payload,user)
    with database() as db:
        db.execute('INSERT INTO reviews VALUES(?,?,?)', (review['id'], 1, json.dumps(review)))
    return review


@router.get('/{review_id}')
def get(review_id: str, user=Depends(identity)):
    with database() as db:
        r = find(db, review_id)
        access(r, user)
        return detail_view(db,r,user)


@router.post('/{review_id}/images', status_code=201)
async def upload_image(review_id: str, version: int, file: UploadFile = File(...), user=Depends(identity)):
    raw = await file.read(MAX_IMAGE_BYTES + 1)
    if len(raw) > MAX_IMAGE_BYTES:
        raise HTTPException(413, 'Each screenshot must be smaller than 5 MB.')
    try:
        # Re-encode raster images to strip metadata, reject SVG/HTML and avoid
        # serving attacker-controlled content with a trusted browser origin.
        with Image.open(io.BytesIO(raw)) as image:
            if image.format not in ('PNG', 'JPEG', 'WEBP') or image.width * image.height > 16000000:
                raise ValueError('Invalid image size or type')
            image.load()
            output = io.BytesIO()
            image.convert('RGB').save(output, format='PNG')
        normalized = output.getvalue()
        if len(normalized) > 10 * 1024 * 1024:
            raise ValueError('Image too large after conversion')
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        raise HTTPException(400, 'Choose a PNG, JPEG or WebP image of at most 16 megapixels.')
    with database() as db:
        r = find(db, review_id)
        access(r, user)
        if version != r.get('submittedVersion'):
            raise HTTPException(409, 'Select the submitted version before attaching a screenshot.')
        if r['status'] not in (*ACTIVE, 'Changes requested', 'Draft') or (r['status'] == 'Draft' and user['role'] == 'reviewer'):
            raise HTTPException(409, 'Screenshots can only be added during an active review cycle.')
        total = db.execute('SELECT COALESCE(SUM(length(data)),0) FROM review_images WHERE review_id=?', (review_id,)).fetchone()[0]
        if total + len(normalized) > 50 * 1024 * 1024:
            raise HTTPException(413, 'This reading has reached its 50 MB screenshot limit.')
        image_id = uuid.uuid4().hex
        db.execute('INSERT INTO review_images VALUES(?,?,?,?,?,?,?)',
                   (image_id, review_id, version, user_key(user), 'image/png', normalized, now()))
    return {'id': image_id, 'name': 'Screenshot', 'mime': 'image/png'}


@router.get('/{review_id}/images/{image_id}')
def image_content(review_id: str, image_id: str, user=Depends(identity)):
    with database() as db:
        r = find(db, review_id)
        access(r, user)
        image = db.execute('SELECT mime, data, owner FROM review_images WHERE id=? AND review_id=?', (image_id, review_id)).fetchone()
        visible=view(r,user)
        linked = any(image_id in message.get('attachments', []) for thread in visible['threads'] for message in thread['messages'])
        linked = linked or any(image_id in message.get('attachments',[]) for message in visible.get('chat',[]))
        if image is None or (not linked and image[2] != user_key(user)):
            raise HTTPException(404, 'Screenshot not found.')
    return Response(image[1], media_type=image[0], headers={'Cache-Control': 'private, no-store', 'X-Content-Type-Options': 'nosniff'})


def unit_members(db, r):
    members=[find(db, member_id) for member_id in r.get('unitMembers', [])]
    if not members or any(member.get('unitId') != r['id'] or member['authorEmail'] != r['authorEmail'] for member in members):
        raise HTTPException(409, 'The unit membership changed. Reopen the unit before continuing.')
    return members


def detail_view(db,r,user):
    result=view(r,user)
    if r.get('unitId'):
        parent=find(db,r['unitId'])
        result['unitTitle']=parent['title']
        result['unitStatus']=parent.get('managerStatus') if user['role']=='reviewer' else parent['status']
    if r['kind']=='Unit':
        snapshots=result['versions'][-1].get('readings',[])
        members={member['id']:member for member in unit_members(db,r)}
        result['readings']=[]
        for snapshot in snapshots:
            member=members[snapshot['id']]
            visible=view(member,user) if user['role']=='reviewer' else member
            result['readings'].append(dict(snapshot,status=visible['status'],sequence=member['sequence'],
                version=snapshot['version'] if user['role']=='reviewer' else len(member['versions']),
                open=sum(t['state'] not in CLOSED for t in visible['threads']),
                requiredOpen=sum(t['required'] and t['state'] not in CLOSED for t in visible['threads'])))
    return result


def unit_touch(db,r,action,user):
    r['sequence']+=1;r['lastChangeSequence']=r['sequence'];r['updated']=now();r['managerUpdated']=r['updated']
    r['history'].append({'at':r['updated'],'by':user['name'],'action':action,'visibleToManager':True})
    store(db,r)


def submit_unit(db,r,payload,user):
    members=unit_members(db,r)
    for member in members:
        if member.get('publication',{}).get('status') in ('Pushing','Unconfirmed'):
            raise HTTPException(409,'Verify the ByteXL push for '+member['title']+' before submitting this unit.')
        if any(t['required'] and t['state']=='Open' for t in member['threads']):
            raise HTTPException(409,'Open '+member['title']+', approve each required request and click Done before submitting the unit.')
    snapshots=[{'id':member['id'],'title':member['title'],'version':len(member['versions'])} for member in members]
    if r.get('submittedVersion')==len(r['versions']):
        r['versions'].append(dict(r['versions'][-1],number=len(r['versions'])+1,at=now(),by=user['name']))
    r['versions'][-1]['readings']=snapshots
    for member in members:
        # A unit is submitted as one snapshot, including all constituent readings.
        member['status']=member['managerStatus']='Awaiting review'
        member['approvedVersion']=None
        member['submittedVersion']=len(member['versions']);member['due']=r['due']
        unit_touch(db,member,'Submitted with unit '+r['title'],user)
    r['submittedVersion']=len(r['versions']);r['approvedVersion']=None


def verify_completed_threads(r,user):
    # Done closes the discussion for the lead. Final manager approval records
    # verification of all completed requests in the submitted content snapshot.
    for thread in r['threads']:
        if thread['state']=='Addressed':
            thread['state']='Resolved'
            thread['verifiedBy']=user['name'];thread['verifiedAt']=now()
            thread['messages'].append({'by':user['name'],'at':now(),'text':'Verified in final content approval','attachments':[]})


def approve_unit(db,r,user):
    members=unit_members(db,r)
    snapshots={member['id']:member['version'] for member in r['versions'][-1].get('readings',[])}
    for member in members:
        number=len(member['versions'])
        if member.get('publication',{}).get('status') in ('Pushing','Unconfirmed'):
            raise HTTPException(409,'Verify the active ByteXL push before approving the unit.')
        if snapshots.get(member['id'])!=number or member.get('submittedVersion')!=number or member['status'] not in (*ACTIVE,'Approved'):
            raise HTTPException(409,'The unit contains an unsubmitted change. Ask the content lead to resubmit the whole unit.')
        if any(t['required'] and t['state'] not in CLOSED for t in member['threads']):
            raise HTTPException(409,'Complete or close required comments in '+member['title']+' before approving the unit.')
    for member in members:
        verify_completed_threads(member,user)
        member['approvedVersion']=len(member['versions']);member['status']=member['managerStatus']='Approved'
        unit_touch(db,member,'Approved with unit '+r['title'],user)


@router.post('/{review_id}')
def change(review_id: str, payload: Action, user=Depends(identity)):
    with database() as db:
        r = find(db, review_id)
        access(r, user)
        # Appending a message does not overwrite concurrent edits. Its version and
        # permissions are still checked below; decisions and edits remain strict.
        append_only = payload.action in ('comment', 'chat', 'reply')
        if payload.sequence > r['sequence'] or (payload.sequence < r.get('lastChangeSequence', r['sequence']) and not append_only):
            raise HTTPException(409, 'This reading changed. Refresh before trying again. Your unsaved changes are still in this window.')
        a = payload.action
        if r['kind']=='Unit' and a not in ('chat','reply') and any(member.get('publication',{}).get('status') in ('Pushing','Unconfirmed') for member in unit_members(db,r)):
            raise HTTPException(409,'Verify the active ByteXL push before changing this unit.')
        if r.get('publication',{}).get('status') in ('Pushing','Unconfirmed') and a not in ('chat','reply'):
            raise HTTPException(409,'The ByteXL push must be verified before changing this version. Refresh or retry push verification.')
        latest = r['versions'][-1]
        if a == 'revise':
            require(user, 'author')
            if r['status'] not in ('Draft', 'Changes requested', 'Approved', *ACTIVE):
                raise HTTPException(409, 'This reading cannot be revised yet.')
            if r['status'] in ACTIVE:
                r['managerStatus'] = 'Changes requested'
            if not payload.content or not payload.content.strip() or payload.content == latest['content']:
                raise HTTPException(400, 'Save some content changes first.')
            r['versions'].append(dict(latest,number=len(r['versions'])+1,content=payload.content,at=now(),by=user['name']))
            r['status'] = 'Draft'
            # The previous approval stays in history, but this draft is not approved.
            r['approvedVersion'] = None
        elif a == 'submit':
            require(user, 'author')
            if r.get('unitId'):
                raise HTTPException(409, 'Open the unit and submit all readings together.')
            if r['status'] not in ('Draft', 'Changes requested'):
                raise HTTPException(409, 'This version is already submitted or approved.')
            if not payload.checked:
                raise HTTPException(400, 'Confirm that the reading meets the agreed completion criteria.')
            if any(t['required'] and t['state'] == 'Open' for t in r['threads']):
                raise HTTPException(409, 'Approve each required request and click Done before resubmitting.')
            try:
                due = datetime.fromisoformat(payload.due).date()
            except ValueError:
                raise HTTPException(400, 'Choose a review due date.')
            if due < datetime.now(timezone.utc).date():
                raise HTTPException(400, 'The review due date cannot be in the past.')
            r['status'] = r['managerStatus'] = 'Awaiting review'
            r['due'] = due.isoformat()
            if r['kind']=='Unit':
                submit_unit(db,r,payload,user)
                latest=r['versions'][-1]
            else:
                r['submittedVersion'] = latest['number']
        elif a == 'comment':
            require(user, 'reviewer')
            if r['status'] not in ACTIVE or payload.version != r.get('submittedVersion'):
                raise HTTPException(409, 'Comment on the latest submitted reading, before returning it for changes.')
            if not payload.text.strip() or not (0 <= payload.start <= payload.end <= len(latest['content'])):
                raise HTTPException(400, 'Write feedback and select valid text, or comment on the whole reading.')
            if payload.start == payload.end and payload.end != 0:
                raise HTTPException(400, 'Select text or add feedback to the whole reading.')
            r['threads'].append({'id': uuid.uuid4().hex, 'version': latest['number'], 'start': payload.start, 'end': payload.end,
                                 'quote': latest['content'][payload.start:payload.end] if payload.end else 'Whole reading',
                                 'colorSlot':len(r['threads'])%12, 'required': payload.required, 'state': 'Open', 'leadDecision':'Pending', 'messages': [attached_message(db, r, payload, user)]})
            r['status'] = r['managerStatus'] = 'In review'
        elif a == 'chat':
            if not payload.text.strip() and not payload.attachments:
                raise HTTPException(400,'Write a message or add a screenshot.')
            r.setdefault('chat',[]).append(attached_message(db,r,payload,user))
        elif a in ('accept_change','reject_change'):
            require(user,'author')
            if r['status']=='Approved':
                raise HTTPException(409,'This reading is already approved.')
            thread=next((t for t in r['threads'] if t['id']==payload.thread),None)
            if thread is None:
                raise HTTPException(404,'Change request not found.')
            if thread['state'] in CLOSED:
                raise HTTPException(409,'This comment is closed. The manager can reopen it during review.')
            if a=='reject_change' and not payload.text.strip():
                raise HTTPException(400,'Explain why you reject this change so the manager can respond.')
            thread['leadDecision']='Accepted' if a=='accept_change' else 'Rejected'
            thread['state']='Open'
            thread['messages'].append({'by':user['name'],'text':('Change request approved by content lead' if a=='accept_change' else 'Change request rejected: '+payload.text.strip()),'at':now(),'attachments':[]})
        elif a in ('reply', 'address', 'resolve', 'reopen'):
            thread = next((t for t in r['threads'] if t['id'] == payload.thread), None)
            if thread is None:
                raise HTTPException(404, 'Comment not found.')
            if a == 'reply':
                if not payload.text.strip() and not payload.attachments:
                    raise HTTPException(400, 'Write a reply or attach a screenshot.')
                thread['messages'].append(attached_message(db, r, payload, user))
            else:
                require(user, 'author' if a == 'address' else 'reviewer')
                if a == 'address':
                    if thread.get('leadDecision')!='Accepted':
                        raise HTTPException(409,'Approve this change request before marking it completed.')
                    if thread['state']=='Addressed':
                        return detail_view(db,r,user)
                    if r['status'] not in ('Draft','Changes requested',*ACTIVE) or thread['state']!='Open':
                        raise HTTPException(409,'Only an open request can be marked Done before final approval.')
                    thread['closedBy']=user['name'];thread['closedAt']=now();thread['completedVersion']=len(r['versions'])
                    if r['status'] in ACTIVE:
                        r['status']=r['managerStatus']='Changes requested'
                elif r['status'] not in ACTIVE:
                    raise HTTPException(409, 'Verify feedback after the content lead resubmits the reading.')
                thread['state'] = {'address': 'Addressed', 'resolve': 'Resolved', 'reopen': 'Open'}[a]
                thread['messages'].append({'by': user['name'], 'text': {'address': 'Marked Done by content lead — comment closed',
                                            'resolve': 'Verified and resolved', 'reopen': 'Reopened'}[a], 'at': now(), 'attachments': []})
        elif a in ('request_changes', 'approve'):
            require(user, 'reviewer')
            if r['status'] not in ACTIVE or r.get('submittedVersion') != latest['number']:
                raise HTTPException(409, 'A submitted version is required for a review decision.')
            if a == 'approve':
                if any(t['required'] and t['state'] not in CLOSED for t in r['threads']):
                    raise HTTPException(409, 'Required comments must be marked Done or closed before final approval.')
                if r['kind']=='Unit':
                    approve_unit(db,r,user)
                verify_completed_threads(r,user)
                r['approvedVersion'] = latest['number']
                r['status'] = r['managerStatus'] = 'Approved'
            else:
                if not payload.text.strip():
                    raise HTTPException(400, 'Summarise the changes needed before returning the reading.')
                r['status'] = r['managerStatus'] = 'Changes requested'
                if r['kind']=='Unit':
                    for member in unit_members(db,r):
                        if member['status'] in ACTIVE:
                            member['status']=member['managerStatus']='Changes requested'
                            unit_touch(db,member,'Changes requested on unit '+r['title'],user)
        elif a == 'next_work':
            require(user, 'reviewer')
            r['nextWork'] = payload.text.strip()
        else:
            raise HTTPException(400, 'Unknown review action.')
        r.setdefault('lastChangeSequence',r['sequence'])
        r['sequence'] += 1
        if a not in ('chat','reply'):
            r['lastChangeSequence'] = r['sequence']
        r['updated'] = now()
        if a != 'revise':
            r['managerUpdated'] = r['updated']
        r['history'].append({'at': r['updated'], 'by': user['name'], 'action': 'Comment closed' if a=='address' else a.replace('_', ' '),
                             'visibleToManager': a != 'revise',
                             'thread':r['threads'][-1]['id'] if a=='comment' else payload.thread,
                             'note': payload.text if a in ('request_changes', 'approve', 'revise') else ''})
        store(db, r)
        if a=='comment' and r.get('unitId'):
            parent=find(db,r['unitId'])
            if parent['status'] in ACTIVE:
                parent['status']=parent['managerStatus']='In review'
                unit_touch(db,parent,'Commented on '+r['title'],user)
        if a in ('revise','address') and r.get('unitId'):
            parent=find(db,r['unitId'])
            if any(member.get('publication',{}).get('status') in ('Pushing','Unconfirmed') for member in unit_members(db,parent)):
                raise HTTPException(409,'Verify the active ByteXL push before changing this unit.')
            parent['status']='Draft';parent['managerStatus']='Changes requested' if parent.get('submittedVersion') else None
            parent['approvedVersion']=None
            unit_touch(db,parent,('Comment marked Done in '+r['title']) if a=='address' else ('Unit revision started' if parent.get('submittedVersion') else 'Unit draft updated'),user)
        return detail_view(db,r,user)
