"""ByteXL is read-only; importing real material never fabricates submissions."""
import sys
from pathlib import Path
import pytest
from fastapi import FastAPI,Request,HTTPException
from fastapi.testclient import TestClient
sys.path.insert(0,str(Path(__file__).parents[1]))
import reviews,review_source

@pytest.fixture
def source_clients(tmp_path,monkeypatch):
    monkeypatch.setenv('REVIEW_DB_PATH',str(tmp_path/'reviews.sqlite3'))
    manager={'name':'Manager','email':'manager@example.test','role':'reviewer'}
    a={'name':'Lead A','email':'a@example.test','role':'author','bytexlId':'author-a'}
    b={'name':'Lead B','email':'b@example.test','role':'author','bytexlId':'author-b'}
    monkeypatch.setattr(reviews,'team',lambda:[manager,a,b])
    calls=[]
    def reader(path):
        calls.append(path)
        if path=='/api/content/v2/list?pageSize=10000':return {'total':2,'items':[
            {'_id':'course-a','title':'Actual course A','authors':[{'_id':'author-a','name':'Lead A'}],'topicCount':1,'chapterCount':1},
            {'_id':'course-b','title':'Actual course B','authors':[{'_id':'author-b','name':'Lead B'}],'topicCount':1,'chapterCount':1}]}
        if path=='/api/content/course-a':return {'data':{'title':'Actual course A','contentSections':[{'_id':'section-a','title':'Section A','contentPages':[{'_id':'page-a','title':'Actual reading','publishStatus':'published'}]}]}}
        if path=='/api/content-page/page-a':return {'data':{'_id':'page-a','title':'Actual reading','markdown':'# Real upstream content\nA complete reading.','publishStatus':'published','updated':'2026-11-02T00:00:00Z'}}
        raise AssertionError('Unexpected ByteXL operation: '+path)
    monkeypatch.setattr(review_source,'_reader',reader)
    people={'a':a,'b':b,'manager':manager}
    def identity(request:Request):
        person=people.get(request.headers.get('authorization',''))
        if not person:raise HTTPException(401,'Not signed in')
        return person
    app=FastAPI();app.include_router(review_source.router);app.include_router(reviews.router)
    app.dependency_overrides[reviews.identity]=identity
    return {key:TestClient(app,headers={'Authorization':key}) for key in people},calls

def test_library_scope_and_real_content(source_clients):
    clients,calls=source_clients
    assert len(clients['manager'].get('/reviews/api/library/courses').json()['courses'])==2
    assert len(clients['a'].get('/reviews/api/library/courses').json()['courses'])==1
    assert clients['b'].get('/reviews/api/library/courses/course-a').status_code==404
    page=clients['a'].get('/reviews/api/library/courses/course-a/topics/page-a')
    assert page.status_code==200 and page.json()['content']=='# Real upstream content\nA complete reading.'
    assert clients['a'].get('/reviews/api/library/courses/course-a/topics/unrelated').status_code==404
    assert clients['manager'].get('/reviews/api').json()==[]
    assert all(path.startswith('/api/content') for path in calls)

def test_import_is_private_and_records_source_provenance(source_clients):
    clients,calls=source_clients;url='/reviews/api/library/courses/course-a/topics/page-a/import'
    assert clients['manager'].post(url,json={'criteria':'Verify reading'}).status_code==403
    assert clients['b'].post(url,json={'criteria':'Verify reading'}).status_code==404
    assert clients['a'].post(url,json={'criteria':' '}).status_code==400
    response=clients['a'].post(url,json={'criteria':'Check examples and accuracy'})
    assert response.status_code==201,response.text
    r=response.json()
    assert r['status']=='Draft' and r['submittedVersion'] is None
    assert r['source']['pageId']=='page-a' and r['source']['publishStatus']=='published'
    assert r['authorBytexlId']=='author-a'
    assert clients['manager'].get('/reviews/api').json()==[]
    assert clients['manager'].get('/reviews/api/'+r['id']).status_code==404
    assert clients['a'].post(url,json={'criteria':'Again'}).status_code==409
    res=clients['a'].post('/reviews/api/'+r['id'],json={'sequence':r['sequence'],'action':'submit','checked':True,'due':'2099-01-01'})
    assert res.status_code==200
    assert len(clients['manager'].get('/reviews/api').json())==1
    assert clients['b'].get('/reviews/api/'+r['id']).status_code==404
    # The integration only has a read callback: no ByteXL writes are possible.
    assert set(calls)<= {'/api/content/v2/list?pageSize=10000','/api/content/course-a','/api/content-page/page-a'}


def test_manager_explicitly_opens_review_tools_for_published_material(source_clients):
    clients,calls=source_clients
    assert clients['manager'].get('/reviews/api').json()==[]
    endpoint='/reviews/api/library/courses/course-a/topics/page-a/start-review'
    assert clients['a'].post(endpoint,json={'authorId':'author-a'}).status_code==403
    assert clients['manager'].post(endpoint,json={'authorId':'author-b'}).status_code==400
    response=clients['manager'].post(endpoint,json={'authorId':'author-a'})
    assert response.status_code==201,response.text
    r=response.json()
    assert r['status']=='In review' and r['author']=='Lead A'
    assert r['source']['pageId']=='page-a'
    assert clients['a'].get('/reviews/api/'+r['id']).status_code==200
    assert clients['b'].get('/reviews/api/'+r['id']).status_code==404
    again=clients['manager'].post(endpoint,json={'authorId':'author-a'}).json()
    assert again['id']==r['id']


@pytest.fixture
def publication(source_clients,monkeypatch):
    clients,calls=source_clients
    original_reader=review_source._reader
    state={'content':'# Real upstream content\nA complete reading.','fail_readback':False}
    writes=[]
    def reader(path):
        if path=='/api/content-page/page-a' and state['fail_readback']:
            raise HTTPException(502,'Upstream read unavailable')
        result=original_reader(path)
        if path=='/api/content-page/page-a':
            result['data']['markdown']=state['content']
        return result
    def writer(page):
        writes.append(dict(page));state['content']=page['markdown']
        return page
    monkeypatch.setattr(review_source,'_reader',reader)
    monkeypatch.setattr(review_source,'_writer',writer)
    r=clients['a'].post('/reviews/api/library/courses/course-a/topics/page-a/import',json={'criteria':'Verify the improvement'}).json()
    r=clients['a'].post('/reviews/api/'+r['id'],json={'sequence':r['sequence'],'action':'revise','content':'# Real upstream content\nAn improved manager-reviewed reading.'}).json()
    r=clients['a'].post('/reviews/api/'+r['id'],json={'sequence':r['sequence'],'action':'submit','checked':True,'due':'2099-01-01'}).json()
    r=clients['manager'].post('/reviews/api/'+r['id'],json={'sequence':r['sequence'],'action':'approve'}).json()
    return clients,r,state,writes,writer


def preview_and_payload(client,r):
    endpoint='/reviews/api/library/reviews/'+r['id']
    response=client.get(endpoint+'/publish-preview')
    assert response.status_code==200,response.text
    p=response.json()
    return endpoint,{'sequence':p['sequence'],'version':p['version'],'sourceHash':p['sourceHash'],'confirmed':True},p


def test_approved_push_updates_only_markdown_and_verifies_readback(publication):
    clients,r,state,writes,_=publication
    endpoint,payload,p=preview_and_payload(clients['a'],r)
    assert p['added']==1 and p['removed']==1
    response=clients['a'].post(endpoint+'/publish',json=payload)
    assert response.status_code==200,response.text
    saved=response.json()
    assert saved['publication']['status']=='Published'
    assert len(writes)==1 and writes[0]['_id']=='page-a'
    assert writes[0]['publishStatus']=='published' and writes[0]['title']=='Actual reading'
    assert state['content']==r['versions'][-1]['content']
    with reviews.database() as db:
        assert db.execute('SELECT COUNT(*) FROM review_publish_backups').fetchone()[0]==1
    # Refreshing and confirming an identical version never duplicates the write.
    _,payload2,p2=preview_and_payload(clients['a'],saved)
    assert p2['alreadyPublished']
    assert clients['a'].post(endpoint+'/publish',json=payload2).status_code==200
    assert len(writes)==1


def test_push_requires_owner_approval_and_explicit_confirmation(publication):
    clients,r,state,writes,_=publication
    endpoint,payload,_=preview_and_payload(clients['a'],r)
    assert clients['manager'].post(endpoint+'/publish',json=payload).status_code==403
    assert clients['b'].post(endpoint+'/publish',json=payload).status_code==404
    assert clients['a'].post(endpoint+'/publish',json=dict(payload,confirmed=False)).status_code==400
    assert clients['a'].post(endpoint+'/publish',json=dict(payload,version=1)).status_code==409
    revised=clients['a'].post('/reviews/api/'+r['id'],json={'sequence':r['sequence'],'action':'revise','content':'A new unapproved draft'}).json()
    assert revised['status']=='Draft'
    assert clients['a'].get(endpoint+'/publish-preview').status_code==409
    assert not writes


def test_external_edits_are_not_overwritten(publication):
    clients,r,state,writes,_=publication
    endpoint,payload,_=preview_and_payload(clients['a'],r)
    state['content']='Another author edited ByteXL directly.'
    assert clients['a'].post(endpoint+'/publish',json=payload).status_code==409
    assert not writes


def test_response_timeout_after_committed_write_is_verified(publication,monkeypatch):
    clients,r,state,writes,writer=publication
    def timeout_after_save(page):
        writer(page);raise TimeoutError('Response timed out after commit')
    monkeypatch.setattr(review_source,'_writer',timeout_after_save)
    endpoint,payload,_=preview_and_payload(clients['a'],r)
    response=clients['a'].post(endpoint+'/publish',json=payload)
    assert response.status_code==200 and response.json()['publication']['status']=='Published'
    assert len(writes)==1


def test_failed_write_does_not_report_success(publication,monkeypatch):
    clients,r,state,writes,_=publication
    def fail(page):raise TimeoutError('Write failed')
    monkeypatch.setattr(review_source,'_writer',fail)
    endpoint,payload,_=preview_and_payload(clients['a'],r)
    assert clients['a'].post(endpoint+'/publish',json=payload).status_code==502
    saved=clients['a'].get('/reviews/api/'+r['id']).json()
    assert saved['publication']['status']=='Failed'
    assert state['content']=='# Real upstream content\nA complete reading.'


def test_unconfirmed_write_locks_edits_until_verified(publication,monkeypatch):
    clients,r,state,writes,writer=publication
    def commit_then_lose_readback(page):
        writer(page);state['fail_readback']=True
    monkeypatch.setattr(review_source,'_writer',commit_then_lose_readback)
    endpoint,payload,_=preview_and_payload(clients['a'],r)
    assert clients['a'].post(endpoint+'/publish',json=payload).status_code==502
    saved=clients['a'].get('/reviews/api/'+r['id']).json()
    assert saved['publication']['status']=='Unconfirmed'
    assert clients['a'].post('/reviews/api/'+r['id'],json={'sequence':saved['sequence'],'action':'revise','content':'Do not lose the approved version'}).status_code==409
    state['fail_readback']=False
    _,retry,_=preview_and_payload(clients['a'],saved)
    assert clients['a'].post(endpoint+'/publish',json=retry).status_code==200
    assert len(writes)==1


def test_interrupted_push_can_be_verified_without_resending(publication):
    clients,r,state,writes,_=publication
    state['content']=r['versions'][-1]['content']
    with reviews.database() as db:
        saved=reviews.find(db,r['id']);saved['publication']={'status':'Pushing','at':reviews.now(),'version':saved['approvedVersion']};reviews.store(db,saved)
    result=clients['a'].post('/reviews/api/library/reviews/'+r['id']+'/verify-push')
    assert result.status_code==200 and result.json()['publication']['status']=='Published'
    assert not writes


def test_recent_inflight_push_is_not_reset_or_retried(publication):
    clients,r,state,writes,_=publication
    with reviews.database() as db:
        saved=reviews.find(db,r['id']);saved['publication']={'status':'Pushing','at':reviews.now(),'version':saved['approvedVersion']};reviews.store(db,saved)
    endpoint='/reviews/api/library/reviews/'+r['id']
    assert clients['a'].post(endpoint+'/verify-push').status_code==409
    assert not writes


@pytest.fixture
def two_reading_unit(source_clients,monkeypatch):
    clients,calls=source_clients
    previous=review_source._reader
    def reader(path):
        if path=='/api/content/course-a':
            return {'data':{'title':'Actual course A','contentSections':[{'_id':'section-a','title':'Section A','contentPages':[
                {'_id':'page-a','title':'Actual reading','publishStatus':'published'},
                {'_id':'page-extra','title':'Second reading','publishStatus':'published'}]}]}}
        if path=='/api/content-page/page-extra':
            return {'data':{'_id':'page-extra','title':'Second reading','markdown':'# Second reading\nAnother source passage.','publishStatus':'published'}}
        return previous(path)
    monkeypatch.setattr(review_source,'_reader',reader)
    return clients


def unit_action(client,review_id,action,**payload):
    current=client.get('/reviews/api/'+review_id).json()
    return client.post('/reviews/api/'+review_id,json={'sequence':current['sequence'],'action':action,**payload})


def prepare_unit(clients):
    response=clients['a'].post('/reviews/api/library/courses/course-a/units/section-a/import',json={'criteria':'Check the complete unit'})
    assert response.status_code==201,response.text
    return response.json()


def submit_whole_unit(clients,unit):
    response=unit_action(clients['a'],unit['id'],'submit',checked=True,due='2099-01-01')
    assert response.status_code==200,response.text
    return response.json()


def test_unit_import_is_private_scoped_and_idempotent(two_reading_unit):
    clients=two_reading_unit
    endpoint='/reviews/api/library/courses/course-a/units/section-a/import'
    assert clients['manager'].post(endpoint,json={'criteria':'Check'}).status_code==403
    assert clients['b'].post(endpoint,json={'criteria':'Check'}).status_code==404
    unit=prepare_unit(clients)
    assert unit['kind']=='Unit' and len(unit['readings'])==2
    assert unit['status']=='Draft'
    assert len(clients['a'].get('/reviews/api').json())==1
    assert clients['manager'].get('/reviews/api').json()==[]
    assert clients['manager'].get('/reviews/api/'+unit['id']).status_code==404
    for reading in unit['readings']:
        assert clients['manager'].get('/reviews/api/'+reading['id']).status_code==404
        assert clients['b'].get('/reviews/api/'+reading['id']).status_code==404
        assert unit_action(clients['a'],reading['id'],'submit',checked=True,due='2099-01-01').status_code==409
    assert prepare_unit(clients)['id']==unit['id']
    # Editing the unit overview must preserve its member manifest.
    response=unit_action(clients['a'],unit['id'],'revise',content='# Unit overview\nCheck order and consistency.')
    assert response.status_code==200,response.text
    assert len(response.json()['versions'][-1]['readings'])==2
    unit=submit_whole_unit(clients,unit)
    visible=clients['manager'].get('/reviews/api/'+unit['id']).json()
    assert len(visible['readings'])==2
    assert len(clients['manager'].get('/reviews/api').json())==1
    for member in visible['readings']:
        assert clients['manager'].get('/reviews/api/'+member['id']).json()['submittedVersion']==1


def test_unit_and_passage_feedback_gate_whole_unit_approval(two_reading_unit):
    clients=two_reading_unit;unit=submit_whole_unit(clients,prepare_unit(clients));unit_id=unit['id']
    reading_id=unit['readings'][0]['id']
    passage=unit_action(clients['manager'],reading_id,'comment',version=1,start=2,end=6,text='Clarify this passage').json()['threads'][-1]
    general=unit_action(clients['manager'],unit_id,'comment',version=1,start=0,end=0,text='Check the unit sequence').json()['threads'][-1]
    assert unit_action(clients['manager'],unit_id,'approve').status_code==409
    assert unit_action(clients['manager'],unit_id,'request_changes',text='Complete unit and passage requests').status_code==200
    assert clients['a'].get('/reviews/api/'+reading_id).json()['status']=='Changes requested'
    response=unit_action(clients['a'],reading_id,'revise',content='# Revised reading\nClarified passage.')
    assert response.status_code==200,response.text
    visible=clients['manager'].get('/reviews/api/'+reading_id).json()
    assert visible['versions'][-1]['content'].startswith('# Real upstream')
    assert clients['a'].get('/reviews/api/'+unit_id).json()['status']=='Draft'
    # Required work in any child blocks the whole batch; there is no partial submit.
    assert unit_action(clients['a'],unit_id,'submit',checked=True,due='2099-01-01').status_code==409
    for target,thread in ((unit_id,general),(reading_id,passage)):
        assert unit_action(clients['a'],target,'accept_change',thread=thread['id']).status_code==200
        assert unit_action(clients['a'],target,'address',thread=thread['id']).status_code==200
    submitted=submit_whole_unit(clients,unit)
    assert submitted['submittedVersion']==2
    assert submitted['versions'][-1]['readings'][0]['version']==2
    response=unit_action(clients['manager'],unit_id,'approve')
    assert response.status_code==200,response.text
    for member in response.json()['readings']:
        reviewed=clients['a'].get('/reviews/api/'+member['id']).json()
        assert reviewed['approvedVersion']==len(reviewed['versions']) and reviewed['status']=='Approved'


def test_new_child_edit_revokes_unit_publish_permission(two_reading_unit):
    clients=two_reading_unit;unit=submit_whole_unit(clients,prepare_unit(clients));first,second=unit['readings']
    assert unit_action(clients['manager'],first['id'],'approve').status_code==200
    preview=f"/reviews/api/library/reviews/{first['id']}/publish-preview"
    assert clients['a'].get(preview).status_code==409
    assert unit_action(clients['manager'],unit['id'],'approve').status_code==200
    assert clients['a'].get(preview).status_code==200
    assert unit_action(clients['a'],second['id'],'revise',content='New private unit revision').status_code==200
    assert clients['a'].get(preview).status_code==409
    assert clients['manager'].get('/reviews/api/'+unit['id']).json()['status']=='Changes requested'
    assert 'New private unit revision' not in str(clients['manager'].get('/reviews/api/'+second['id']).json())


def test_unit_cannot_change_while_member_push_is_unverified(two_reading_unit):
    clients=two_reading_unit;unit=submit_whole_unit(clients,prepare_unit(clients))
    assert unit_action(clients['manager'],unit['id'],'approve').status_code==200
    with reviews.database() as db:
        child=reviews.find(db,unit['readings'][0]['id']);child['publication']={'status':'Pushing'};reviews.store(db,child)
    assert unit_action(clients['a'],unit['id'],'revise',content='New unit notes').status_code==409
    assert unit_action(clients['a'],unit['readings'][1]['id'],'revise',content='New sibling content').status_code==409
    assert clients['a'].get('/reviews/api/'+unit['id']).json()['status']=='Approved'


def test_publish_rechecks_unit_approval_after_fetching_live_source(two_reading_unit,monkeypatch):
    clients=two_reading_unit;unit=submit_whole_unit(clients,prepare_unit(clients));first,second=unit['readings']
    assert unit_action(clients['manager'],unit['id'],'approve').status_code==200
    endpoint=f"/reviews/api/library/reviews/{first['id']}"
    preview=clients['a'].get(endpoint+'/publish-preview').json()
    original=review_source.fresh_publication_source;writes=[]
    def during_read(r,user):
        result=original(r,user)
        assert unit_action(clients['a'],second['id'],'revise',content='A concurrent unit revision').status_code==200
        return result
    monkeypatch.setattr(review_source,'fresh_publication_source',during_read)
    monkeypatch.setattr(review_source,'_writer',lambda page:writes.append(page))
    response=clients['a'].post(endpoint+'/publish',json={'sequence':preview['sequence'],'version':preview['version'],'sourceHash':preview['sourceHash'],'confirmed':True})
    assert response.status_code==409,response.text
    assert writes==[]


def test_done_on_reused_active_reading_unblocks_first_unit_submission(two_reading_unit):
    clients=two_reading_unit
    imported=clients['a'].post('/reviews/api/library/courses/course-a/topics/page-a/import',json={'criteria':'Check reading'}).json()
    reading_id=imported['id']
    r=unit_action(clients['a'],reading_id,'submit',checked=True,due='2099-01-01').json()
    r=unit_action(clients['manager'],reading_id,'comment',version=1,text='Check the introduction').json()
    first=r['threads'][0]['id']
    r=unit_action(clients['manager'],reading_id,'comment',version=1,text='Check the example').json()
    second=r['threads'][1]['id']
    unit=prepare_unit(clients)
    assert unit['status']=='Draft' and unit['submittedVersion'] is None
    assert unit['readings'][0]['requiredOpen']==2
    assert unit_action(clients['a'],unit['id'],'submit',checked=True,due='2099-01-01').status_code==409
    for thread in (first,second):
        assert unit_action(clients['a'],reading_id,'accept_change',thread=thread).status_code==200
        response=unit_action(clients['a'],reading_id,'address',thread=thread)
        assert response.status_code==200,response.text
    parent=clients['a'].get('/reviews/api/'+unit['id']).json()
    assert parent['readings'][0]['requiredOpen']==0 and parent['readings'][0]['open']==0
    assert clients['manager'].get('/reviews/api/'+unit['id']).status_code==404
    assert unit_action(clients['a'],unit['id'],'approve').status_code==403
    unit=submit_whole_unit(clients,parent)
    assert unit['status']=='Awaiting review'
    assert clients['a'].get('/reviews/api/'+reading_id).json()['approvedVersion'] is None
    response=unit_action(clients['manager'],unit['id'],'approve')
    assert response.status_code==200,response.text
    reading=clients['a'].get('/reviews/api/'+reading_id).json()
    assert reading['approvedVersion']==1 and all(t['state']=='Resolved' for t in reading['threads'])
    assert clients['a'].get(f'/reviews/api/library/reviews/{reading_id}/publish-preview').status_code==200
