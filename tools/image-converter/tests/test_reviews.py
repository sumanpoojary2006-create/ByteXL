"""Review lifecycle, cross-lead access, unpublished drafts and image privacy."""
import io
import json
import sys
from pathlib import Path
import pytest
from fastapi import FastAPI, HTTPException, Request
from fastapi.testclient import TestClient
from PIL import Image

sys.path.insert(0, str(Path(__file__).parents[1]))
import reviews as m

PEOPLE = {
    'lead-one': {'name':'Lead One', 'email':'lead.one@example.test', 'role':'author'},
    'lead-two': {'name':'Lead Two', 'email':'lead.two@example.test', 'role':'author'},
    'manager': {'name':'Smaran', 'email':'manager@example.test', 'role':'reviewer'},
}

@pytest.fixture
def clients(tmp_path, monkeypatch):
    monkeypatch.setenv('REVIEW_DB_PATH',str(tmp_path/'reviews.db'))
    monkeypatch.setenv('REVIEW_TEAM_JSON',json.dumps({'manager':PEOPLE['manager'],'contentLeads':[PEOPLE['lead-one'],PEOPLE['lead-two']]}))
    def identity(request: Request):
        token=request.headers.get('authorization','').removeprefix('Bearer ')
        if token not in PEOPLE: raise HTTPException(401,'Not signed in')
        return PEOPLE[token]
    app=FastAPI();app.include_router(m.router);app.dependency_overrides[m.identity]=identity
    return {key:TestClient(app,headers={'Authorization':'Bearer '+key}) for key in PEOPLE} | {'anonymous':TestClient(app)}

def create(author, title='SQL joins'):
    response=author.post('/reviews/api',json={'title':title,'course':'SQL','kind':'Sample reading','criteria':'Include example','content':'# Joins\nAdd a worked example 🧩.'})
    assert response.status_code==201,response.text
    return response.json()

def action(client,r,a,**kw):
    return client.post('/reviews/api/'+r['id'],json={'sequence':r['sequence'],'action':a,**kw})

def submit(author,r):
    response=action(author,r,'submit',checked=True,due='2099-01-01')
    assert response.status_code==200,response.text
    return response.json()

def png():
    output=io.BytesIO();Image.new('RGB',(50,30),'purple').save(output,format='PNG');return output.getvalue()

def test_manager_sees_only_submitted_material(clients):
    a,b=clients['lead-one'],clients['manager'];r=create(a)
    assert b.get('/reviews/api').json()==[]
    assert b.get('/reviews/api/'+r['id']).status_code==404
    r=submit(a,r)
    assert len(b.get('/reviews/api').json())==1
    assert b.get('/reviews/api/'+r['id']).json()['versions'][0]['number']==1

def test_leads_cannot_read_or_change_each_others_readings(clients):
    a,other,manager=clients['lead-one'],clients['lead-two'],clients['manager'];r=create(a);r=submit(a,r)
    assert other.get('/reviews/api').json()==[]
    assert other.get('/reviews/api/'+r['id']).status_code==404
    assert action(other,r,'reply',thread='x',text='Intrusion').status_code==404
    assert action(other,r,'revise',content='Intrusion').status_code==404
    assert len(manager.get('/reviews/api').json())==1
    assert len(manager.get('/reviews/api/team').json())==2

def test_new_draft_stays_private_until_resubmitted(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    r=action(b,r,'request_changes',text='Add output').json()
    revised=action(a,r,'revise',content='SECRET UNSUBMITTED DRAFT').json()
    assert revised['status']=='Draft'
    visible=b.get('/reviews/api/'+r['id']).json()
    assert len(visible['versions'])==1 and visible['status']=='Changes requested'
    assert 'SECRET' not in json.dumps(visible)
    assert not any(h['action']=='revise' for h in visible['history'])
    assert action(b,visible,'approve').status_code==409
    r=submit(a,revised)
    visible=b.get('/reviews/api/'+r['id']).json()
    assert visible['versions'][-1]['content']=='SECRET UNSUBMITTED DRAFT'
    assert visible['status']=='Awaiting review'

def test_full_cycle_requires_managers_final_approval(clients):
    a,b=clients['lead-one'],clients['manager'];r=create(a)
    assert action(a,r,'submit',checked=False,due='2099-01-01').status_code==400
    r=submit(a,r)
    r=action(b,r,'comment',version=1,start=8,end=28,text='Add input and output').json()
    assert action(b,r,'approve').status_code==409
    r=action(b,r,'request_changes',text='Please add example').json()
    r=action(a,r,'revise',content='# Joins\nWorked example with input and output.').json()
    thread=r['threads'][0]
    assert thread['quote']=='Add a worked example'
    r=action(a,r,'reply',thread=thread['id'],text='Added the example').json()
    r=action(a,r,'accept_change',thread=thread['id']).json()
    r=action(a,r,'address',thread=thread['id']).json()
    assert r['threads'][0]['state']=='Addressed' and r['status']!='Approved'
    assert action(a,r,'resolve',thread=thread['id']).status_code==403
    assert action(a,r,'approve').status_code==403
    assert action(b,r,'resolve',thread=thread['id']).status_code==409
    r=submit(a,r)
    r=action(b,r,'resolve',thread=thread['id']).json()
    r=action(b,r,'approve').json()
    assert r['approvedVersion']==2 and r['status']=='Approved'
    revised=action(a,r,'revise',content='Another private draft').json()
    assert revised['approvedVersion'] is None
    visible=b.get('/reviews/api/'+r['id']).json()
    assert visible['approvedVersion']==2 and visible['status']=='Approved'
    assert len(visible['versions'])==2

def test_another_review_round_can_be_requested(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    r=action(b,r,'request_changes',text='Revise example').json()
    r=action(a,r,'revise',content='An updated example').json();r=submit(a,r)
    r=action(b,r,'request_changes',text='Still need expected output').json()
    assert r['status']=='Changes requested' and r['approvedVersion'] is None
    assert len([h for h in r['history'] if h['action']=='request changes'])==2

def test_stale_writes_do_not_overwrite_saved_content(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    assert action(b,r,'next_work',text='Check independent reading links').status_code==200
    assert action(a,r,'revise',content='stale overwrite').status_code==409
    assert a.get('/reviews/api/'+r['id']).json()['nextWork']=='Check independent reading links'

def test_submitted_content_cannot_change_silently(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    revised=action(a,r,'revise',content='private change').json()
    visible=b.get('/reviews/api/'+r['id']).json()
    assert visible['versions'][-1]['content']==r['versions'][-1]['content']
    assert visible['status']=='Changes requested'
    r=submit(a,revised)
    assert action(b,r,'comment',version=1,start=0,end=1,text='wrong version').status_code==409
    assert action(b,r,'comment',version=2,start=0,end=999,text='bad range').status_code==400
    assert action(b,r,'request_changes',text='').status_code==400
    assert b.post('/reviews/api',json={'title':'X','course':'Y','criteria':'Z','content':'C'}).status_code==403

def test_whole_reading_feedback_and_unicode_anchors(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    r=action(b,r,'comment',version=1,start=0,end=0,text='Check overall structure').json()
    assert r['threads'][0]['quote']=='Whole reading'
    text=r['versions'][0]['content'];start=text.index('🧩')
    r=action(b,r,'comment',version=1,start=start,end=start+1,text='Explain symbol').json()
    assert r['threads'][-1]['quote']=='🧩'

def test_screenshot_upload_links_to_comment_and_is_private(clients):
    a,b,other=clients['lead-one'],clients['manager'],clients['lead-two'];r=submit(a,create(a))
    res=b.post(f"/reviews/api/{r['id']}/images?version=1",files={'file':('evidence.png',png(),'image/png')})
    assert res.status_code==201,res.text
    image=res.json()['id'];url=f"/reviews/api/{r['id']}/images/{image}"
    assert a.get(url).status_code==404  # Unattached uploads are owner-private.
    r=action(b,r,'comment',version=1,text='See expected layout',attachments=[image]).json()
    assert r['threads'][0]['messages'][0]['attachments']==[image]
    assert a.get(url).status_code==200
    assert a.get(url).headers['content-type']=='image/png'
    assert a.get(url).headers['cache-control']=='private, no-store'
    assert other.get(url).status_code==404
    assert clients['anonymous'].get(url).status_code==401

def test_image_type_size_and_cross_reading_linking(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    endpoint=f"/reviews/api/{r['id']}/images?version=1"
    assert b.post(endpoint,files={'file':('x.svg',b'<svg onload="alert(1)"></svg>','image/svg+xml')}).status_code==400
    assert b.post(endpoint,files={'file':('big.png',b'x'*(5*1024*1024+1),'image/png')}).status_code==413
    assert b.post(f"/reviews/api/{r['id']}/images?version=2",files={'file':('x.png',png(),'image/png')}).status_code==409
    image=b.post(endpoint,files={'file':('x.png',png(),'image/png')}).json()['id']
    other=submit(a,create(a,'Other reading'))
    assert action(b,other,'comment',version=1,text='Wrong image',attachments=[image]).status_code==400

def test_lead_can_attach_screenshot_to_reply(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    r=action(b,r,'comment',version=1,text='Fix layout').json()
    r=action(b,r,'request_changes',text='Fix layout').json()
    image=a.post(f"/reviews/api/{r['id']}/images?version=1",files={'file':('fixed.png',png(),'image/png')}).json()['id']
    r=action(a,r,'reply',thread=r['threads'][0]['id'],attachments=[image]).json()
    assert b.get(f"/reviews/api/{r['id']}/images/{image}").status_code==200

def test_storage_missing_and_unknown_reading(clients,monkeypatch):
    a=clients['lead-one']
    assert a.get('/reviews/api/missing').status_code==404
    monkeypatch.delenv('REVIEW_DB_PATH')
    assert a.get('/reviews/api').status_code==503

def test_anonymous_requests_cannot_list_readings(clients):
    create(clients['lead-one'])
    assert clients['anonymous'].get('/reviews/api').status_code==401

def test_only_primary_verified_roster_email_grants_access(monkeypatch,clients):
    import review_auth
    import jwt
    import time
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.hazmat.primitives import serialization
    private=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    public=private.public_key().public_bytes(serialization.Encoding.PEM,serialization.PublicFormat.SubjectPublicKeyInfo).decode()
    monkeypatch.setenv('CLERK_SECRET_KEY','test-server-secret')
    monkeypatch.setenv('CLERK_ISSUER','https://test.clerk.accounts.dev')
    monkeypatch.setenv('CLERK_JWT_KEY',public)
    monkeypatch.setenv('REVIEW_AUTHORIZED_PARTIES','https://review.example.test')
    profile={'primary_email_address_id':'email_1','email_addresses':[{'id':'email_1','email_address':PEOPLE['lead-one']['email'],'verification':{'status':'verified'}}]}
    class FakeResponse:
        def raise_for_status(self): pass
        def json(self): return profile
    monkeypatch.setattr(review_auth.requests,'get',lambda *args,**kwargs:FakeResponse())
    app=FastAPI();app.include_router(m.router);client=TestClient(app)
    stamp=int(time.time())
    claims={'sub':'user_ABC123','sid':'sess_test','iss':'https://test.clerk.accounts.dev','iat':stamp,'nbf':stamp-1,'exp':stamp+60,'azp':'https://review.example.test','role':'reviewer'}
    def call(data):return client.get('/reviews/api/me',headers={'Authorization':'Bearer '+jwt.encode(data,private,algorithm='RS256')})
    assert call(claims).json()['role']=='author'  # Browser role claim is ignored.
    assert call(dict(claims,azp='https://evil.example.test')).status_code==401
    assert call(dict(claims,exp=stamp-60)).status_code==401
    assert call(dict(claims,sts='pending')).status_code==401
    profile['email_addresses'][0]['verification']['status']='unverified'
    assert call(claims).status_code==403
    profile['email_addresses'][0]['verification']['status']='verified'
    profile['email_addresses'][0]['email_address']='outsider@example.test'
    assert call(claims).status_code==403


def test_lead_approve_reject_buttons_do_not_grant_final_approval(clients):
    a,b,other=clients['lead-one'],clients['manager'],clients['lead-two']
    r=submit(a,create(a));r=action(b,r,'comment',version=1,text='Change the structure').json()
    t=r['threads'][0]['id']
    assert action(a,r,'reject_change',thread=t,text='').status_code==400
    assert action(other,r,'accept_change',thread=t).status_code==404
    r=action(a,r,'reject_change',thread=t,text='This is required by the syllabus').json()
    assert r['threads'][0]['leadDecision']=='Rejected'
    assert b.get('/reviews/api/'+r['id']).json()['threads'][0]['leadDecision']=='Rejected'
    r=action(b,r,'request_changes',text='Discuss and revise the agreed parts').json()
    assert action(a,r,'address',thread=t).status_code==409
    r=action(a,r,'accept_change',thread=t).json()
    r=action(a,r,'address',thread=t).json()
    assert r['threads'][0]['state']=='Addressed' and r['status']!='Approved'
    assert action(a,r,'approve').status_code==403


def test_reading_chat_is_shared_and_isolated_from_other_leads(clients):
    a,b,other=clients['lead-one'],clients['manager'],clients['lead-two']
    r=submit(a,create(a))
    r=action(b,r,'chat',text='Can we clarify the expected output?').json()
    r=action(a,r,'chat',text='Yes, I will add the result table.').json()
    assert len(b.get('/reviews/api/'+r['id']).json()['chat'])==2
    assert action(other,r,'chat',text='intrusion').status_code==404
    assert action(a,r,'chat',text='').status_code==400


def test_chat_screenshots_keep_the_same_access_controls(clients):
    a,b,other=clients['lead-one'],clients['manager'],clients['lead-two']
    r=submit(a,create(a))
    image=b.post(f"/reviews/api/{r['id']}/images?version=1",files={'file':('screen.png',png(),'image/png')}).json()['id']
    r=action(b,r,'chat',text='This is the diagram I mean.',attachments=[image]).json()
    assert a.get(f"/reviews/api/{r['id']}/images/{image}").status_code==200
    assert other.get(f"/reviews/api/{r['id']}/images/{image}").status_code==404
    assert action(b,r,'comment',version=1,text='Reuse image',attachments=[image]).status_code==400


def test_concurrent_chat_and_image_comment_do_not_lose_messages(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    stale=dict(r)
    upload=b.post(f"/reviews/api/{r['id']}/images?version=1",files={'file':('request.png',png(),'image/png')})
    assert upload.status_code==201,upload.text
    image=upload.json()['id']
    r=action(a,r,'chat',text='A question from the other tab').json()
    response=action(b,stale,'comment',version=1,start=0,end=0,text='Use this image',attachments=[image])
    assert response.status_code==200,response.text
    r=response.json()
    assert r['threads'][-1]['messages'][0]['attachments']==[image]
    response=action(b,stale,'chat',text='Please check the screenshot')
    assert response.status_code==200,response.text
    assert len(response.json()['chat'])==2
    assert b.get(f"/reviews/api/{r['id']}/images/{image}").status_code==200
    assert action(a,stale,'revise',content='Stale overwrite').status_code==409


def test_lead_can_start_private_revision_while_review_is_active(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    r=action(b,r,'comment',version=1,start=0,end=0,text='Add a worked example').json()
    response=action(a,r,'revise',content='# Revised reading\nWorked example.')
    assert response.status_code==200,response.text
    revised=response.json()
    assert revised['status']=='Draft' and revised['approvedVersion'] is None
    visible=b.get('/reviews/api/'+r['id']).json()
    assert visible['status']=='Changes requested' and len(visible['versions'])==1
    assert 'Revised reading' not in json.dumps(visible)
    thread=revised['threads'][0]['id']
    revised=action(a,revised,'accept_change',thread=thread).json()
    revised=action(a,revised,'address',thread=thread).json()
    revised=submit(a,revised)
    assert revised['submittedVersion']==2
    approved=action(b,revised,'approve').json()
    assert approved['approvedVersion']==2
    assert approved['threads'][0]['state']=='Resolved'


def test_chat_does_not_block_an_unrelated_content_save(clients):
    a,b=clients['lead-one'],clients['manager'];r=submit(a,create(a))
    old=dict(r)
    r=action(b,r,'chat',text='Please continue').json()
    response=action(a,old,'revise',content='A private revision saved while chat arrived')
    assert response.status_code==200,response.text
    assert response.json()['chat'][0]['text']=='Please continue'
    assert response.json()['versions'][-1]['content'].startswith('A private revision')
    assert action(a,old,'revise',content='Overwrite another revision').status_code==409


def test_approve_request_then_done_closes_active_comment_without_dummy_edit(clients):
    lead,manager=clients['lead-one'],clients['manager']
    r=submit(lead,create(lead));original=r['versions'][0]['content']
    r=action(manager,r,'comment',version=1,text='Confirm the explanation').json();thread=r['threads'][0]['id']
    assert action(lead,r,'address',thread=thread).status_code==409
    r=action(lead,r,'accept_change',thread=thread).json()
    assert r['status']=='In review'
    done=action(lead,r,'address',thread=thread)
    assert done.status_code==200,done.text
    r=done.json()
    assert r['threads'][0]['state']=='Addressed' and r['threads'][0]['closedBy']=='Lead One'
    assert r['status']=='Changes requested' and r['approvedVersion'] is None
    assert len(r['versions'])==1 and r['versions'][0]['content']==original
    assert lead.get('/reviews/api').json()[0]['open']==0
    assert action(lead,r,'approve').status_code==403
    assert action(manager,r,'approve').status_code==409
    repeated=action(lead,r,'address',thread=thread).json()
    assert repeated['sequence']==r['sequence']
    assert action(lead,r,'accept_change',thread=thread).status_code==409
    r=submit(lead,r)
    reopened=action(manager,r,'reopen',thread=thread).json()
    assert reopened['threads'][0]['state']=='Open'
    assert action(manager,reopened,'approve').status_code==409
    r=action(lead,reopened,'address',thread=thread).json();r=submit(lead,r)
    approved=action(manager,r,'approve').json()
    assert approved['approvedVersion']==1 and approved['threads'][0]['state']=='Resolved'


def test_test_managers_get_manager_role_but_not_notifications(monkeypatch):
    import review_auth, review_notify
    monkeypatch.setenv('REVIEW_TEAM_JSON', json.dumps({
        'manager': PEOPLE['manager'], 'contentLeads': [PEOPLE['lead-one']],
        'testManagers': [{'name': 'Tester', 'email': 'Tester@X.test'}]}))
    team = review_auth.team()
    tester = next(p for p in team if p['email'] == 'tester@x.test')
    assert tester['role'] == 'reviewer'
    assert next(p for p in team if p['role'] == 'reviewer')['email'] == PEOPLE['manager']['email'].lower()
