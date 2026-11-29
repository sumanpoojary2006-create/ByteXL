'use strict';
const $ = id => document.getElementById(id);
const base = (window.IMAGE_CONVERTER_CONFIG?.apiBase || '').replace(/\/$/, '');
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const activeStates = ['Awaiting review', 'In review'];
let user, clerk, previewToken = '', items = [], members = [], current, version = 1;
let selectedText = null, highlighted = null, statusFilter = 'all', leadFilter = '', busy = false, workQueue = Promise.resolve(), sourceMode = false;
let pendingImages = [], blobURLs = [], readingObserver;
let panelMode='none', publishingPreview=null, anchorNote=null;
const threadPalette=[['#e5ece8','#869b8d'],['#e7eaf0','#8995aa'],['#eee5e3','#b09791'],['#eeeadd','#ab9e7c'],['#eae5ef','#a092af'],['#e3edee','#839fa3'],['#eee7dc','#ad997d'],['#e8ebdf','#96a17f'],['#e8e5e1','#a0998e'],['#e3e8ee','#8799aa'],['#eee3e9','#ad8e9e'],['#e4ece3','#8da287']];
function threadStyle(thread){const index=Number.isInteger(thread.colorSlot)?thread.colorSlot:Math.max(0,current.threads.findIndex(t=>t.id===thread.id));const [fill,line]=threadPalette[index%threadPalette.length];return `--thread-fill:${fill};--thread-line:${line}`;}
function commentClosed(thread){return ['Addressed','Resolved'].includes(thread.state);}
function threadNumber(thread){return current.threads.findIndex(t=>t.id===thread.id)+1;}
let libraryData=null, libraryMode=false, sourceCourse=null, sourcePage=null, sourceAuthorFilter='', liveData=false;
const statusText = status => ({'Draft':'Draft','Awaiting review':'Ready for review','In review':'In review','Changes requested':'Needs changes','Approved':'Approved'}[status] || status);
const overdue = item => item.due && item.due < new Date().toLocaleDateString('en-CA') && activeStates.includes(item.status);
const initials = name => name.split(/\s+/).map(s => s[0]).slice(0,2).join('').toUpperCase();
const manager = () => user?.role === 'reviewer';
const latest = () => version === current?.versions.length;
const mayEdit = () => !manager() && latest() && ['Draft','Changes requested','Approved',...activeStates].includes(current.status);
const mayReview = () => manager() && latest() && activeStates.includes(current.status);
function notify(message = '') {
  $('notice').textContent = message;
  const local=$('actionNotice');if(local){local.textContent=message;local.hidden=!message;}
  const anchored=$('anchorNoteStatus');if(anchored){anchored.textContent=message.startsWith('Comment added.')?'Comment added.':message;anchored.hidden=!message;}
}
function hasEdits() { return current && $('readingSource') && !$('readingSource').readOnly && $('readingSource').value !== current.versions[version-1].content; }
function draftGuard() { if (hasEdits()) throw Error('Save your reading changes before leaving this version or updating feedback.'); }
function clearImages() { pendingImages.forEach(image => URL.revokeObjectURL(image.url)); pendingImages = []; }
function revokeBlobs() { blobURLs.forEach(url => URL.revokeObjectURL(url)); blobURLs = []; }
async function authorization() {
  if (previewToken) return previewToken;
  const token = await clerk?.session?.getToken();
  if (!token) throw Error('Sign in again using your team email.');
  return token;
}
async function request(path, options = {}) {
  const response = await fetch(`${base}/reviews/api${path}`, {...options, headers: {Authorization:`Bearer ${await authorization()}`, ...(options.headers || {})}});
  if (!response.ok) {
    let data; try { data = await response.json(); } catch { /* Handle non-JSON host errors below. */ }
    throw Error(response.status===401 ? 'Your workspace session ended. Copy any unsaved text, reload this page and choose your workspace again.' : typeof data?.detail === 'string' ? data.detail : 'The review service could not complete that request. Try again.');
  }
  return response;
}
async function api(path = '', body) {
  return (await request(path, body ? {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)} : {})).json();
}
async function run(fn) {
  // A click during a refresh must wait, rather than disappear.
  const work=workQueue.then(async()=>{
    busy=true;notify();
    try { await fn(); } catch(error) { notify(error.message); }
    finally { busy=false; }
  });
  workQueue=work;return work;
}
async function loadScript(src, attributes = {}) {
  await new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = src; script.crossOrigin = 'anonymous'; Object.entries(attributes).forEach(([key,value])=>script.setAttribute(key,value));
    script.onload = resolve; script.onerror = () => reject(Error('Email sign-in could not load. Check your connection and try again.'));
    document.head.appendChild(script);
  });
}
async function boot() {
  sessionStorage.removeItem('bytexl-review-key');
  const portal=location.pathname.endsWith('/manager')?'manager':location.pathname.endsWith('/content-lead')?'content lead':'';
  if(portal)$('signinTitle').textContent=portal==='manager'?'Manager workspace':'Content lead workspace';
  const configResponse = await fetch(`${base}/reviews/api/auth/config`);
  if (!configResponse.ok) throw Error('The sign-in service is unavailable.');
  const config = await configResponse.json();
  liveData=Boolean(config.liveData);
  if (config.preview) {
    $('authMount').innerHTML = `<p class="preview-banner">${liveData?'Local preview · Email sign-in is not enabled.':'LOCAL PREVIEW · sample identities only. No email is sent.'}</p>`;
    $('previewUsers').hidden = false;
    const choices=config.users.map((person,index)=>({...person,index})).filter(person=>!portal||(portal==='manager'?person.role==='reviewer':person.role==='author'));
    $('previewUsers').innerHTML=`${choices.length>1?`<label>Your name<select id="previewIdentity">${choices.map(person=>`<option value="${person.index}">${esc(person.name)}</option>`).join('')}</select></label>`:`<p>${esc(choices[0]?.name||'No workspace configured')}</p>`}<button id="openWorkspace">Open workspace</button>`;
    $('openWorkspace').onclick=()=>run(async()=>{
      const index=$('previewIdentity')?Number($('previewIdentity').value):choices[0]?.index;
      const response=await fetch(`${base}/preview/login`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({index})});
      if(!response.ok)throw Error('Workspace access is unavailable.');previewToken=(await response.json()).token;await start();
    });
    if(portal)document.querySelector('.portal-grid').hidden=true;
    return;
  }
  if (!config.ready) {
    $('authMount').innerHTML = '<div class="auth-error">Email sign-in is not connected yet. The platform owner needs to connect authentication and add the team email list.</div>';
    return;
  }
  const issuer = new URL(config.issuer);
  if (issuer.protocol !== 'https:' || issuer.pathname !== '/' || !/^pk_(test|live)_/.test(config.publishableKey)) throw Error('Email sign-in configuration is invalid.');
  await loadScript(`${issuer.origin}/npm/@clerk/ui@1/dist/ui.browser.js`);
  await loadScript(`${issuer.origin}/npm/@clerk/clerk-js@6/dist/clerk.browser.js`, {'data-clerk-publishable-key':config.publishableKey});
  clerk = window.Clerk;
  await clerk.load({ui:{ClerkUI:window.__internal_ClerkUICtor}});
  if (clerk.user) {
    try { await start(); } catch(error) {
      $('authMount').innerHTML='<div><p class="auth-error">'+esc(error.message)+'</p><button id="authSignout" class="secondary">Use a different email</button></div>';
      $('authSignout').onclick=()=>run(async()=>{await clerk.signOut();location.reload();});
    }
  }
  else {
    $('authMount').textContent = '';
    clerk.mountSignIn($('authMount'), {routing:'hash', fallbackRedirectUrl:location.origin+'/reviews'});
    clerk.addListener(state => { if (state.user && !user) run(start); });
  }
}
async function start() {
  user = await api('/me');
  if(manager())statusFilter='review';
  members = manager() ? await api('/team') : [];
  history.replaceState(null, '', manager()?'/reviews/manager':'/reviews/content-lead');
  $('login').hidden = true; $('workspace').hidden = false; $('newButton').hidden = manager();
  $('identity').innerHTML = `<span class="small">${esc(user.name)} · ${manager()?'Manager':'Content lead'}</span> <button class="textbutton" id="signout">Sign out</button>`;
  $('signout').onclick = () => run(async () => { draftGuard(); if(clerk) await clerk.signOut(); previewToken=''; location.assign('/reviews'); });
  $('workspaceLabel').textContent = manager() ? 'MANAGER WORKSPACE' : 'CONTENT LEAD WORKSPACE';
  $('workspaceTitle').textContent = manager() ? 'Content ready for your review' : 'My readings';
  $('workspaceDescription').textContent = manager() ? 'Open a submission to review it.' : 'Prepare your content, submit it to your manager and track every requested change.';
  await refresh();
  setScreen('home');
  if(liveData&&!manager()&&!items.length)await openLibrary();
  const imported = sessionStorage.getItem('bytexl-review-import');
  if(imported && !manager()) {
    try { const data=JSON.parse(imported); $('createForm').elements.title.value=String(data.title||'').slice(0,180); $('newContent').value=String(data.content||''); $('createDialog').showModal(); sessionStorage.removeItem('bytexl-review-import'); }
    catch { notify('The imported reading could not be opened. Upload its Markdown file instead.'); }
  }
}
async function refresh() { items = await api(); renderDashboard(); }
function setScreen(screen){
  $('workspace').dataset.screen=screen;
  $('detail').hidden=screen!=='detail';$('sourceDetail').hidden=screen!=='collection';
}
async function showHome(){
  draftGuard();closeAnchorNote();clearImages();revokeBlobs();current=null;libraryMode=false;
  $('library').hidden=true;$('queue').hidden=false;setScreen('home');renderDashboard();window.scrollTo({top:0,behavior:'instant'});
}
function renderDashboard() {
  $('workspaceTitle').textContent=libraryMode?'Choose a course':manager()?'Review queue':'My work';
  $('workspaceDescription').textContent=libraryMode?'Choose a course, then select a unit.':manager()?'Open a submission, review it, then approve or request changes.':'Open a unit to edit readings, make changes or submit for review.';
  $('newButton').textContent='Choose a unit';$('newButton').hidden=manager()||libraryMode;
  const filters=manager()?[['review','To review'],['Changes requested','With leads'],['Approved','Approved'],['all','All']]:[['all','My work'],['Changes requested','Needs changes'],['Approved','Approved']];
  $('statusNav').innerHTML=filters.map(([value,label])=>`<button class="nav-item ${!libraryMode&&statusFilter===value?'active':''}" data-status="${value}">${label}<span>${items.filter(r=>matchesStatus(r,value)).length}</span></button>`).join('')+`<button class="nav-item ${libraryMode?'active':''}" id="openLibrary">Browse courses</button>`;
  $('openLibrary').onclick=()=>run(openLibrary);
  const groups=new Map(members.map(person=>[person.email,person]));items.forEach(item=>groups.set(item.authorEmail,{name:item.author,email:item.authorEmail}));
  $('leadNav').innerHTML=manager()?`<select id="leadFilter" aria-label="Content lead"><option value="">All content leads</option>${[...groups.values()].map(person=>`<option value="${esc(person.email)}" ${leadFilter===person.email?'selected':''}>${esc(person.name)}</option>`).join('')}</select>`:'';
  if($('leadFilter'))$('leadFilter').onchange=event=>{leadFilter=event.target.value;renderDashboard();};
  document.querySelectorAll('[data-status]').forEach(button=>button.onclick=()=>run(async()=>{draftGuard();libraryMode=false;$('library').hidden=true;$('queue').hidden=false;statusFilter=button.dataset.status;setScreen('home');renderDashboard();}));
  if(libraryMode){renderLibrary();return;}
  const query=$('search').value.toLowerCase();
  const visible=items.filter(r=>matchesStatus(r,statusFilter)&&(!leadFilter||r.authorEmail===leadFilter)&&`${r.title} ${r.course} ${r.author}`.toLowerCase().includes(query));
  $('queue').innerHTML=manager()?[...groups.values()].map(person=>{
    const readings=visible.filter(r=>r.authorEmail===person.email);if(!readings.length)return '';
    return `<section class="lead-group"><h3 class="simple-group-title">${esc(person.name)}</h3>${readingList(readings,'')}</section>`;
  }).join('')||`<div class="card empty">${statusFilter==='review'?'No units waiting for review. Units appear here after a content lead submits them.':'No submissions in this view.'}</div>`:readingList(visible,'No units here yet. Choose a unit from your courses to get started.');
  document.querySelectorAll('[data-open]').forEach(button=>button.onclick=()=>run(()=>openReading(button.dataset.open)));
}
function matchesStatus(r,filter) { return filter==='all'||(filter==='review'?activeStates.includes(r.status):r.status===filter); }
function readingList(readings,empty) {
  return `<div class="queue">${readings.length?readings.map(r=>`<button class="queuerow simple-row" data-open="${r.id}"><span><b>${esc(r.title)}</b><small>${esc(r.course)}${r.open?' · '+r.open+' comments':''}</small></span><span class="pill ${r.status==='Approved'?'approved':''}">${esc(statusText(r.status))}</span><span class="muted">Open →</span></button>`).join(''):`<div class="empty">${esc(empty)}</div>`}</div>`;
}
async function openReading(id, requestedVersion) {
  draftGuard();current=await api('/'+id);panelMode='none';
  version=requestedVersion&&current.versions.some(v=>v.number===requestedVersion)?requestedVersion:current.versions.length;
  selectedText=null;highlighted=null;clearImages();sourceMode=false;setScreen('detail');renderDetail();window.scrollTo({top:0,behavior:'instant'});
}
function setPanel(mode){
  if(mode!=='comments')closeAnchorNote();panelMode=mode;
  ['comments','chat','review','history'].forEach(name=>{if($(name+'Panel'))$(name+'Panel').hidden=name!==mode;if($(name+'Tab'))$(name+'Tab').classList.toggle('active',name===mode);});
  const open=mode!=='none';const rail=document.querySelector('.sheets-sidebar');if(rail)rail.hidden=!open;
  document.querySelector('.sheets-workbench')?.classList.toggle('drawer-open',open);
  if($('drawerTitle'))$('drawerTitle').textContent=({comments:'Comments',chat:'Chat',review:manager()?'Finish review':'Submit for review',history:'History'})[mode]||'';
  document.querySelectorAll('[data-panel]').forEach(button=>{button.classList.toggle('active',button.dataset.panel===mode);button.setAttribute('aria-expanded',String(button.dataset.panel===mode));});
}
function nextAction(r){
  if(manager())return activeStates.includes(r.status)?{label:'Finish review',mode:'review'}:null;
  if(r.status==='Approved'&&r.source?.pageId&&(!r.unitId||r.unitStatus==='Approved'))return ['Pushing','Unconfirmed'].includes(r.publication?.status)?{label:'Verify ByteXL push',verify:true}:{label:'Push to ByteXL',publish:true};
  if(r.unitId&&(r.threads||[]).some(thread=>thread.required&&!commentClosed(thread)))return {label:'View changes',mode:'comments'};
  if(r.unitId&&['Draft','Changes requested'].includes(r.unitStatus))return {label:'Back to unit',unit:true};
  if(r.unitId)return null;
  if(['Draft','Changes requested'].includes(r.status))return {label:r.kind==='Unit'?'Submit unit':'Submit for review',mode:'review'};
  return null;
}
function nextHint(r){
  if(!manager()&&r.unitId&&r.unitStatus==='Draft')return 'Save your edits, then return to the unit to submit all readings together.';
  if(r.status==='Approved'&&r.unitId&&r.unitStatus!=='Approved')return manager()?'This reading is approved. Return to the unit to finish its review.':'This reading is approved. The whole unit still needs Smaran’s approval.';
  if(r.status==='Approved')return manager()?'Approved. The content lead can now publish these changes.':r.kind==='Unit'?'Approved. Open a reading to push its changes to ByteXL.':'Approved. Preview your changes and push them to ByteXL.';
  if(manager())return activeStates.includes(r.status)?r.kind==='Unit'?'Open a reading to review it. Finish review when you are done.':'Select text to leave a comment. Finish review when you are done.':'Waiting for the content lead to send an update.';
  if(activeStates.includes(r.status))return 'Waiting for Smaran’s review. Any changes you save will need to be resubmitted.';
  return r.kind==='Unit'?'Edit the readings below, then submit the whole unit.':r.unitId?'Save your edits, then return to the unit to submit all readings together.':'Edit the reading, save your changes, then submit for review.';
}
function submissionBlockers(r){
  const pending=r.threads.filter(thread=>thread.required&&!commentClosed(thread));
  const blockers=pending.length?[{id:r.id,title:r.kind==='Unit'?'Unit comments':r.title,count:pending.length}]:[];
  if(r.kind==='Unit')for(const reading of r.readings||[])if(reading.requiredOpen)blockers.push({id:reading.id,title:reading.title,count:reading.requiredOpen});
  return blockers;
}
function submissionBlockersHTML(r){
  const blockers=submissionBlockers(r);if(!blockers.length)return '';
  return `<div class="submission-blockers"><p>Approve these requests and click Done before submitting:</p>${blockers.map(item=>`<button class="secondary" data-blocked-review="${esc(item.id)}">${esc(item.title)} · ${item.count} open request${item.count===1?'':'s'} →</button>`).join('')}</div>`;
}
function renderDetail() {
  closeAnchorNote();readingObserver?.disconnect();revokeBlobs();
  const r=current,editing=mayEdit(),reviewing=mayReview(),submitted=Boolean(r.submittedVersion),next=nextAction(r);
  $('detail').hidden=false;$('detail').className=`simple-detail ${r.kind==='Unit'?'unit-detail':'reading-detail'} ${manager()?'manager-detail':'lead-detail'}`;
  $('detail').innerHTML=`<div class="detailtop simple-detailtop"><div class="detail-heading"><button class="textbutton back-link" id="closeDetail">← ${esc(r.unitTitle|| (manager()?'Review queue':'My work'))}</button><div class="title-line"><h2>${esc(r.title)}</h2><span class="pill ${r.status==='Approved'?'approved':''}">${esc(statusText(r.status))}</span></div><p class="small muted">${esc(nextHint(r))}</p></div><div class="detail-actions"><button class="secondary" id="goComments" data-panel="comments">Comments ${r.threads.filter(thread=>!commentClosed(thread)).length||''}</button><button class="secondary" id="goChat" data-panel="chat">Chat</button><button class="secondary" id="goHistory" data-panel="history">History</button>${next?`<button id="primaryNext">${next.label}</button>`:''}</div></div>
  <div class="workbench sheets-workbench"><div class="detail-content">${r.kind==='Unit'?unitReadingsHTML(r):''}<section class="card paper"><div class="paperbar"><div class="reading-tools"><button class="secondary ${!sourceMode?'active':''}" id="renderedTab">Read</button><button class="secondary ${sourceMode?'active':''}" id="sourceTab">${editing?'Edit reading':'Source'}</button></div><details class="reading-options"><summary>Versions</summary><select id="versionSelect" aria-label="Reading version">${r.versions.map(v=>`<option value="${v.number}" ${v.number===version?'selected':''}>Version ${v.number}${v.number===r.approvedVersion?' · Approved':''}</option>`).join('')}</select>${r.approvedVersion?'<button class="textbutton" id="downloadApproved">Download approved</button>':''}</details></div>
  <article id="readingView" class="reading-render" tabindex="0" aria-label="Reading material" ${sourceMode?'hidden':''}></article><textarea id="readingSource" class="reading" aria-label="Reading source" ${editing?'':'readonly'} ${!sourceMode?'hidden':''} spellcheck="false"></textarea>
  ${editing?'<div class="editor-save" hidden><button id="saveRevision">Save changes</button></div>':''}</section></div>
  <aside class="reviewaside sheets-sidebar" hidden><div class="drawer-heading"><h3 id="drawerTitle">Comments</h3><button class="textbutton" id="closeDrawer" aria-label="Close panel">×</button></div><div id="actionNotice" class="action-notice" role="status" aria-live="polite" hidden></div>
  <div id="commentsPanel" hidden>${reviewing?`<details class="whole-comment-options"><summary>Add ${r.kind==='Unit'?'unit':'reading'} comment</summary><section id="commentComposer" class="card comment-composer"><h3>New comment</h3><div id="selection" class="selection">Whole ${r.kind==='Unit'?'unit':'reading'}</div><button id="clearSelection" class="textbutton">Clear highlight</button><label>Comment<textarea id="feedback" rows="3" maxlength="5000" placeholder="What needs to change?"></textarea></label><label class="check"><input id="required" type="checkbox" checked>Required change</label>${attachmentTools('comment')}<div id="attachmentTray" class="attachment-tray"></div><button id="addComment">Add comment</button></section></details>`:''}<section class="card feedbacklist">${r.threads.some(thread=>!commentClosed(thread))?r.threads.filter(thread=>!commentClosed(thread)).map(threadHTML).join(''):`<p class="comment-empty">${r.threads.length?'All comments are closed. You can find them in History.':manager()?'Select text to add a comment, or leave a comment on the whole '+(r.kind==='Unit'?'unit':'reading')+'.':'No comments yet.'}</p>`}</section></div>
  <section id="chatPanel" class="card chat-panel" hidden><div id="chatMessages" class="chat-messages">${(r.chat||[]).length?(r.chat||[]).map(message=>`<div class="chat-message ${message.by===user.name?'mine':''}"><div class="meta">${esc(message.by)} · ${esc(new Date(message.at).toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'}))}</div><p>${esc(message.text)}</p>${message.attachments?.length?`<div class="image-row">${message.attachments.map(id=>`<button data-attachment="${id}" aria-label="Open chat screenshot"><span class="attachment-loading">Loading…</span></button>`).join('')}</div>`:''}</div>`).join(''):'<p class="small muted">Discuss this review here.</p>'}</div><label>Message<textarea id="chatText" rows="3" maxlength="5000" placeholder="Write a message…"></textarea></label>${r.status!=='Approved'&&submitted?attachmentTools('chat')+'<div class="attachment-tray" id="tray-chat"></div>':''}<button id="sendChat">Send message</button></section>
  <div id="historyPanel" class="card" hidden>${r.threads.some(commentClosed)?`<details class="closed-comments" open><summary>Closed comments (${r.threads.filter(commentClosed).length})</summary><section class="feedbacklist">${r.threads.filter(commentClosed).map(threadHTML).join('')}</section></details>`:''}${activityHistoryHTML(r)}</div>
  <div id="reviewPanel" hidden><section class="card"><p class="small muted">${manager()?'Approve this submission or send it back with a clear note.':'Check the readings before sending this submission to Smaran.'}</p>${!manager()?submissionBlockersHTML(r):''}<details class="completion-criteria"><summary>Completion checklist</summary><div class="criteria">${esc(r.criteria)}</div></details>
  ${!manager()&&!r.unitId&&['Draft','Changes requested'].includes(r.status)?`<label class="check"><input id="checked" type="checkbox">${r.kind==='Unit'?'All readings and agreed changes are complete.':'The reading and agreed changes are complete.'}</label><label>Review due date<input id="due" type="date"></label><button id="submit" ${submissionBlockers(r).length?'disabled':''}>${r.kind==='Unit'?'Submit whole unit':'Submit for review'}</button>`:''}
  ${reviewing?`<label>Review note<textarea id="summary" rows="3" maxlength="5000" placeholder="Summarise any changes needed…"></textarea></label><button id="approve">${r.kind==='Unit'?'Approve whole unit':'Approve reading'}</button><button id="requestChanges" class="secondary">Request changes</button><p class="small muted">Required comments must be marked Done or closed first.</p>`:''}
  ${!manager()&&r.status==='Approved'&&r.source?.pageId&&(!r.unitId||r.unitStatus==='Approved')?`<div class="push-card">${['Pushing','Unconfirmed'].includes(r.publication?.status)?'<button id="verifyPush">Verify ByteXL push</button>':'<button id="previewPush">Preview changes and publish</button>'}</div>`:''}
  <details class="extra-review-options"><summary>More options</summary><h4>Work while waiting</h4>${manager()?`<textarea id="nextWork" aria-label="Independent tasks" rows="2" maxlength="5000">${esc(r.nextWork)}</textarea><button id="saveNext" class="secondary">Save tasks</button>`:`<p class="small">${esc(r.nextWork||'No tasks added yet.')}</p>`}</details></section></div></aside></div>
  <div id="anchorNote" class="anchor-note" hidden><div class="anchor-note-bar"><span id="anchorNoteTitle">Comment</span><button id="anchorDone" hidden>Done</button><button id="closeAnchorNote" class="textbutton" aria-label="Close passage comment">×</button></div><div id="anchorNoteStatus" class="action-notice" role="status" hidden></div><div id="anchorNoteBody"></div></div><button id="selectionAction" class="selection-action" hidden>＋ Add comment</button>`;
  $('readingSource').value=r.versions[version-1].content;
  if(document.querySelector('.editor-save'))document.querySelector('.editor-save').hidden=!sourceMode;
  if(['Pushing','Unconfirmed'].includes(r.publication?.status)){$('readingSource').readOnly=true;if($('saveRevision'))$('saveRevision').disabled=true;}
  drawReading();wireDetail();loadAttachedImages();renderImageTray();setPanel(panelMode);
}
function attachmentTools(context) {
  return `<div class="attachment-tools"><label class="file-label">＋ Screenshot<input type="file" accept="image/png,image/jpeg,image/webp" data-image-file="${context}" multiple></label>${context==='comment'?'<details class="capture-options"><summary>More</summary><button class="secondary" id="captureSelection">Snapshot highlight</button><button class="secondary" id="captureScreen">Capture screen</button></details>':''}</div>`;
}
function wireDetail() {
  document.querySelectorAll('[data-blocked-review]').forEach(button=>button.onclick=()=>run(async()=>{if(button.dataset.blockedReview!==current.id)await openReading(button.dataset.blockedReview);setPanel('comments');}));
  bind('backToUnit',()=>openReading(current.unitId));
  bind('closeAnchorNote',async()=>closeAnchorNote());
  document.querySelectorAll('[data-unit-reading]').forEach(button=>button.onclick=()=>run(()=>openReading(button.dataset.unitReading,Number(button.dataset.unitVersion))));
  ['comments','chat','review'].forEach(name=>bind(name+'Tab',async()=>setPanel(name)));
  bind('goComments',async()=>setPanel(panelMode==='comments'?'none':'comments'));bind('goChat',async()=>setPanel(panelMode==='chat'?'none':'chat'));bind('openDecision',async()=>setPanel('review'));
  bind('selectionAction',async()=>{setPanel('comments');openAnchorNote('composer');$('feedback')?.focus();$('selectionAction').hidden=true;});
  bind('sendChat',async()=>{draftGuard();if(!$('chatText').value.trim()&&!pendingImages.some(i=>i.context==='chat'))throw Error('Write a message or add a screenshot.');notify('Sending message…');const attachments=await uploadPending('chat');panelMode='chat';await act('chat',{text:$('chatText').value,attachments});});
  if($('chatText'))$('chatText').addEventListener('paste',event=>pasteImages(event,'chat'));
  bind('previewPush',previewPush);
  bind('verifyPush',async()=>{await api(`/library/reviews/${current.id}/verify-push`,{});current=await api('/'+current.id);renderDetail();await refresh();notify('ByteXL push status verified.');});
  bind('closeDetail',async()=>{if(current.unitId)await openReading(current.unitId);else await showHome();});
  bind('closeDrawer',async()=>setPanel('none'));
  bind('goHistory',async()=>setPanel(panelMode==='history'?'none':'history'));
  bind('primaryNext',async()=>{const next=nextAction(current);if(next?.unit)await openReading(current.unitId);else if(next?.publish)await previewPush();else if(next?.verify){await api(`/library/reviews/${current.id}/verify-push`,{});current=await api('/'+current.id);renderDetail();await refresh();notify('ByteXL push status verified.');}else if(next)setPanel(next.mode);});
  $('versionSelect').onchange=event=>run(async()=>{try{draftGuard();version=Number(event.target.value);selectedText=null;highlighted=null;clearImages();renderDetail();}catch(error){event.target.value=String(version);throw error;}});
  bind('renderedTab',async()=>{sourceMode=false;$('readingView').hidden=false;$('readingSource').hidden=true;if(document.querySelector('.editor-save'))document.querySelector('.editor-save').hidden=true;drawReading();});
  bind('sourceTab',async()=>{sourceMode=true;$('readingView').hidden=true;$('readingSource').hidden=false;if(document.querySelector('.editor-save'))document.querySelector('.editor-save').hidden=false;});
  if($('due')) { let date=new Date();date.setDate(date.getDate()+2);while([0,6].includes(date.getDay()))date.setDate(date.getDate()+1);$('due').value=date.toLocaleDateString('en-CA'); }
  bind('saveRevision',()=>act('revise',{content:$('readingSource').value}));
  bind('submit',async()=>{draftGuard();await act('submit',{checked:$('checked').checked,due:$('due').value});});
  bind('requestChanges',()=>act('request_changes',{text:$('summary').value}));
  bind('approve',()=>act('approve',{text:$('summary').value}));
  bind('saveNext',()=>act('next_work',{text:$('nextWork').value}));
  bind('clearSelection',async()=>{closeAnchorNote();selectedText=null;highlighted=null;$('selection').textContent='Whole reading';drawReading();});
  if(mayReview()) {
    $('readingView').addEventListener('mouseup',captureTextSelection);
    $('readingView').addEventListener('keyup',captureTextSelection);
    const sourceSelect=()=>{const element=$('readingSource');if(element.selectionEnd>element.selectionStart) setSelected(Array.from(element.value.slice(0,element.selectionStart)).length,Array.from(element.value.slice(0,element.selectionEnd)).length);};
    $('readingSource').addEventListener('select',sourceSelect);
    bind('addComment',async()=>{const text=$('feedback').value;if(!text.trim())throw Error('Write your requested change before adding the comment.');notify('Uploading screenshots and saving comment…');const attachments=await uploadPending();await act('comment',{...(selectedText||{start:0,end:0}),version,text,required:$('required').checked,attachments});});
    $('feedback').addEventListener('paste',event=>pasteImages(event,'comment'));
    bind('captureSelection',captureExcerpt);
    // Start screen capture directly from the click to preserve user activation.
    if($('captureScreen')) $('captureScreen').onclick=()=>run(captureScreen);
  }
  document.querySelectorAll('[data-image-file]').forEach(input=>input.onchange=()=>run(async()=>{await addFiles([...input.files],input.dataset.imageFile);input.value='';}));
  document.querySelectorAll('[data-reply-text]').forEach(textarea=>textarea.addEventListener('paste',event=>pasteImages(event,textarea.dataset.replyText)));
  document.querySelectorAll('[data-thread-action]').forEach(button=>button.onclick=()=>run(async()=>{
    const id=button.dataset.thread, action=button.dataset.threadAction;
    const data={thread:id};
    if(action==='reply') {data.text=$('reply-'+id).value;data.attachments=await uploadPending(id);}
    if(action==='reject_change'){data.text=$('decision-'+id).value;if(!data.text.trim()){const field=$('decision-'+id);field.closest('details').open=true;field.focus();throw Error('Add a reason for rejecting this request.');}}
    await act(action,data);
  }));
  document.querySelectorAll('[data-anchor]').forEach(button=>button.onclick=()=>run(async()=>{
    draftGuard();const thread=current.threads.find(t=>t.id===button.dataset.anchor);version=thread.version;highlighted={start:thread.start,end:thread.end,id:thread.id};selectedText=null;sourceMode=false;renderDetail();
    const mark=[...$('readingView').querySelectorAll('[data-mark-thread]')].find(node=>node.dataset.markThread===thread.id);mark?.scrollIntoView({behavior:'instant',block:'center'});openAnchorNote(thread.id,mark);
  }));
  bind('downloadApproved',async()=>{
    const approved=current.versions.find(v=>v.number===current.approvedVersion);
    if(!approved)throw Error('The approved version is not available in this view.');
    const url=URL.createObjectURL(new Blob([approved.content],{type:'text/markdown'}));const link=document.createElement('a');link.href=url;link.download=current.title.replace(/[^\w -]/g,'_')+`-approved-v${approved.number}.md`;link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  });
}
function activityHistoryHTML(r){
  let commentIndex=0;
  return '<div class="history-events">'+r.history.map(entry=>{
    const legacy=entry.action==='comment'?r.threads[commentIndex++]:null;
    const thread=r.threads.find(t=>t.id===entry.thread)||legacy;
    return `<div class="history-event ${thread?'thread-colour':''}" ${thread?`style="${threadStyle(thread)}"`:''}><span class="meta">${esc(entry.by)} · ${esc(new Date(entry.at).toLocaleString())}</span><p>${esc(entry.action)}</p>${thread?`<button class="textbutton" data-anchor="${thread.id}"><span class="thread-swatch"></span> Comment ${threadNumber(thread)} ↗</button>`:''}${entry.note?`<p class="small">${esc(entry.note)}</p>`:''}</div>`;
  }).reverse().join('')+'</div>';
}
function unitReadingsHTML(r){
  const readings=r.versions[version-1].readings||[];
  return `<section class="unit-overview simple-unit-list"><div class="unit-list-label">${readings.length} readings</div>${readings.map((reading,index)=>{const live=(r.readings||[]).find(item=>item.id===reading.id)||reading;return `<button class="unit-reading" data-unit-reading="${esc(reading.id)}" data-unit-version="${manager()?reading.version:live.version}"><span class="unit-reading-number">${index+1}</span><span><b>${esc(reading.title)}</b>${live.open?`<small>${live.open} comments</small>`:''}</span>${manager()&&r.status!=='Approved'&&live.status==='Approved'?'<span class="pill approved">Reviewed</span>':''}<span>Open →</span></button>`;}).join('')}</section>`;
}
function drawReading() {
  const source=$('readingSource').value;
  const ranges=current.threads.filter(thread=>thread.version===version&&(!commentClosed(thread)||highlighted?.id===thread.id)&&thread.end>thread.start).map(thread=>({start:thread.start,end:thread.end,id:thread.id,style:threadStyle(thread),number:threadNumber(thread)}));
  if(selectedText)ranges.unshift({...selectedText,draft:true,style:'--thread-fill:#e5e9ed;--thread-line:#8c99a5'});
  $('readingView').innerHTML=renderReading(source,ranges);
  if(typeof ResizeObserver!=='undefined'){readingObserver?.disconnect();readingObserver=new ResizeObserver(syncAnchorLayout);readingObserver.observe($('readingView'));}
  $('readingView').querySelectorAll('img').forEach(img=>img.addEventListener('load',syncAnchorLayout,{once:true}));
  $('readingView').querySelectorAll('[data-mark-thread]').forEach(mark=>{
    const open=()=>{const ids=mark.dataset.threadIds.split(' ');openAnchorNote(ids[0],mark,ids);};
    mark.onclick=open;mark.onkeydown=event=>{if(event.key==='Enter'||event.key===' '){event.preventDefault();open();}};
  });
}
function closeAnchorNote(){
  if(anchorNote){const {node,parent,next}=anchorNote;if(parent?.isConnected)parent.insertBefore(node,next?.parentNode===parent?next:null);anchorNote=null;}
  if($('anchorNote'))$('anchorNote').hidden=true;
}
function openAnchorNote(id,mark,overlapping=[]){
  closeAnchorNote();setPanel('comments');
  const node=id==='composer'?$('commentComposer'):$('thread-'+id);if(!node)return;
  const thread=current.threads.find(t=>t.id===id);
  const anchor=mark||$('readingView').querySelector('[data-draft-mark]')||[...$('readingView').querySelectorAll('[data-mark-thread]')].find(item=>item.dataset.threadIds.split(' ').includes(id));
  const rect=anchor?.getBoundingClientRect();if(rect&&(rect.bottom<0||rect.top>innerHeight-40))anchor.scrollIntoView({block:'center',behavior:'instant'});
  anchorNote={node,parent:node.parentNode,next:node.nextSibling,anchor,id};
  $('anchorNoteTitle').textContent=id==='composer'?'New passage comment':`Comment ${threadNumber(thread)} · ${commentClosed(thread)?'Closed':thread.state}`;
  $('anchorNote').setAttribute('style',thread?threadStyle(thread):'--thread-fill:#e5e9ed;--thread-line:#8c99a5');
  $('anchorNoteBody').querySelector('.overlapping-comments')?.remove();$('anchorNoteBody').appendChild(node);
  const canDone=thread&&!manager()&&current.status!=='Approved'&&thread.state==='Open'&&thread.leadDecision==='Accepted';
  $('anchorDone').hidden=!canDone;
  $('anchorDone').onclick=()=>run(()=>act('address',{thread:id}));
  if(overlapping.length>1){const choices=document.createElement('div');choices.className='overlapping-comments';choices.textContent='This passage has '+overlapping.length+' comments. ';overlapping.forEach(threadId=>{const button=document.createElement('button');button.className='secondary';button.textContent='Comment '+threadNumber(current.threads.find(t=>t.id===threadId));button.onclick=()=>openAnchorNote(threadId,mark,overlapping);choices.appendChild(button);});$('anchorNoteBody').prepend(choices);}
  else $('anchorNoteBody').querySelector('.overlapping-comments')?.remove();
  if($('selectionAction'))$('selectionAction').hidden=true;
  $('anchorNote').hidden=false;positionAnchorNote();
}
function syncAnchorLayout(){
  if(!anchorNote)return;
  const anchor=anchorNote.anchor,rect=anchor?.getBoundingClientRect();
  if(rect&&(rect.bottom<0||rect.top>innerHeight-100))anchor.scrollIntoView({block:'center',behavior:'instant'});
  positionAnchorNote();
}
function positionAnchorNote(){
  if(!anchorNote||!$('anchorNote')||$('anchorNote').hidden)return;
  const box=anchorNote.anchor?.getBoundingClientRect(),rail=document.querySelector('.sheets-sidebar')?.getBoundingClientRect();
  if(box&&(box.bottom<0||box.top>innerHeight-40)){closeAnchorNote();return;}
  const panel=$('anchorNote'),width=Math.min(360,innerWidth-24),left=innerWidth>=760?Math.min(innerWidth-width-16,rail?.left||innerWidth-width-16):12;
  const top=Math.max(16,Math.min(box?.top||90,innerHeight-180));panel.style.maxHeight=(innerHeight-top-16)+'px';
  panel.style.width=width+'px';panel.style.left=left+'px';panel.style.top=top+'px';
}
window.addEventListener('scroll',positionAnchorNote,{passive:true});window.addEventListener('resize',syncAnchorLayout);
function renderReading(source, ranges=[]) {
  let position=0, inCode=false, code=[], codeStart=0, html='', inTable=false, frame=null;
  const lines=source.split('\n');
  function highlightText(value,start) {
    const chars=Array.from(value),end=start+chars.length;
    const marks=ranges.filter(range=>range.end>start&&range.start<end);
    const boundaries=[...new Set([0,chars.length,...marks.flatMap(range=>[Math.max(0,range.start-start),Math.min(chars.length,range.end-start)])])].sort((a,b)=>a-b);
    let result='';
    for(let i=0;i<boundaries.length-1;i++){
      const a=boundaries[i],b=boundaries[i+1],active=marks.filter(range=>range.start<start+b&&range.end>start+a),range=active[0];
      const value=esc(chars.slice(a,b).join(''));
      if(!range){result+=value;continue;}
      const ids=active.filter(item=>item.id).map(item=>item.id);
      result+=`<mark style="${esc(range.style||'--thread-fill:#e5e9ed;--thread-line:#8c99a5')}" ${range.draft?'data-draft-mark="true"':ids.length?`data-mark-thread="${esc(ids[0])}" data-thread-ids="${esc(ids.join(' '))}" role="button" tabindex="0" aria-label="Open comment ${range.number||''}${ids.length>1?', '+ids.length+' comments on this passage':''}"`:''}>${value}</mark>`;
    }
    return result;
  }

  function safeURL(raw,kind){
    try{
      const url=new URL(raw.trim());
      if(url.protocol!=='https:'||url.username||url.password)return null;
      if(kind==='image'&&!['static.bytexl.app','app.bytexl.ai','static.onecompiler.com'].includes(url.hostname)&&!url.hostname.endsWith('.amazonaws.com'))return null;
      if(kind==='frame'&&(url.hostname!=='onecompiler.com'||!url.pathname.startsWith('/embed/')))return null;
      return url.href;
    }catch{return null;}
  }
  function text(value,start){
    const pattern=/!\[([^\]]*)\]\(([^)]+)\)|\[([^\]]+)\]\(([^)]+)\)|`([^`]+)`|\*\*([^*]+)\*\*|__([^_]+)__/g;
    let result='',cursor=0;
    const span=(part,offset)=>`<span data-source-start="${offset}">${highlightText(part,offset)}</span>`;
    for(const match of value.matchAll(pattern)){
      const index=match.index,offset=start+Array.from(value.slice(0,index)).length;
      if(index>cursor)result+=span(value.slice(cursor,index),start+Array.from(value.slice(0,cursor)).length);
      if(match[1]!==undefined){
        const url=safeURL(match[2],'image');
        result+=url?`<img class="reading-image" src="${esc(url)}" alt="${esc(match[1])}" loading="lazy" referrerpolicy="no-referrer">`:span(match[0],offset);
      }else if(match[3]!==undefined){
        const url=safeURL(match[4],'link');
        result+=url?`<a href="${esc(url)}" target="_blank" rel="noopener noreferrer">${span(match[3],offset+1)}</a>`:span(match[0],offset);
      }else if(match[5]!==undefined)result+=`<code>${span(match[5],offset+1)}</code>`;
      else result+=`<strong>${span(match[6]??match[7],offset+2)}</strong>`;
      cursor=index+match[0].length;
    }
    if(cursor<value.length)result+=span(value.slice(cursor),start+Array.from(value.slice(0,cursor)).length);
    return result;
  }
  const codeHTML=()=>`<pre data-source-start="${codeStart}"><code>${highlightText(code.join('\n'),codeStart)}</code></pre>`;
  const closeTable=()=>{if(inTable){html+='</tbody></table>';inTable=false;}};
  function frameHTML(value){
    const match=value.match(/\bsrc\s*=\s*["']([^"']+)["']/i),url=match&&safeURL(match[1],'frame');
    return url?`<iframe class="reading-embed" src="${esc(url)}" title="ByteXL interactive code example" loading="lazy" referrerpolicy="no-referrer" sandbox="allow-scripts allow-same-origin allow-forms allow-popups"></iframe>`:`<pre>${esc(value)}</pre>`;
  }
  for(let lineIndex=0;lineIndex<lines.length;lineIndex++){
    const line=lines[lineIndex],start=position;position+=Array.from(line).length+1;
    if(frame!==null){frame+='\n'+line;if(/<\/iframe>/i.test(line)){html+=frameHTML(frame);frame=null;}continue;}
    if(!inCode&&/^\s*<iframe\b/i.test(line)){closeTable();frame=line;if(/<\/iframe>/i.test(line)){html+=frameHTML(frame);frame=null;}continue;}
    if(/^\s*```/.test(line)){closeTable();if(inCode){html+=codeHTML();code=[];inCode=false;}else{inCode=true;codeStart=position;}continue;}
    if(inCode){code.push(line);continue;}
    if(/^\s*\|(?:\s*:?-+:?\s*\|)+\s*$/.test(line))continue;
    if(/^\s*\|.*\|\s*$/.test(line)){
      if(!inTable){html+='<table><tbody>';inTable=true;}
      const isHead=/^\s*\|(?:\s*:?-+:?\s*\|)+\s*$/.test(lines[lineIndex+1]||''),tag=isHead?'th':'td';
      let partStart=0;const cells=line.split('|');html+='<tr>';
      cells.forEach((cell,index)=>{
        if((index!==0||cell.trim())&&(index!==cells.length-1||cell.trim())){
          const leading=(cell.match(/^\s*/)||[''])[0].length,offset=start+Array.from(line.slice(0,partStart+leading)).length;
          html+=`<${tag} data-source-start="${offset}">${text(cell.trim(),offset)}</${tag}>`;
        }
        partStart+=cell.length+1;
      });
      html+='</tr>';continue;
    }
    closeTable();
    if(!line.trim())continue;
    if(/^\s*(?:---+|\*\*\*+)\s*$/.test(line)){html+='<hr>';continue;}
    const heading=line.match(/^(#{1,6})\s+/),bullet=line.match(/^(?:\s*[-*+]\s+|\s*\d+\.\s+)/),quote=line.match(/^>\s?/);
    if(heading){const prefix=heading[0].length,n=heading[1].length;html+=`<h${n} data-source-start="${start+prefix}">${text(line.slice(prefix),start+prefix)}</h${n}>`;}
    else if(bullet){const prefix=bullet[0].length;html+=`<ul><li data-source-start="${start+prefix}">${text(line.slice(prefix),start+prefix)}</li></ul>`;}
    else if(quote){const prefix=quote[0].length;html+=`<blockquote data-source-start="${start+prefix}">${text(line.slice(prefix),start+prefix)}</blockquote>`;}
    else html+=`<p data-source-start="${start}">${text(line,start)}</p>`;
  }
  closeTable();if(inCode)html+=codeHTML();if(frame!==null)html+=frameHTML(frame);
  return html||'<p class="muted">No reading content.</p>';
}
function captureTextSelection() {
  const selection=window.getSelection();
  if(!selection||selection.isCollapsed||!selection.rangeCount)return;
  const range=selection.getRangeAt(0), root=$('readingView');
  if(!root.contains(range.startContainer)||!root.contains(range.endContainer))return;
  const point=(node,offset)=>{
    const element=(node.nodeType===Node.ELEMENT_NODE?node:node.parentElement).closest('[data-source-start]');
    if(!element||!root.contains(element))return null;
    const before=document.createRange();before.selectNodeContents(element);before.setEnd(node,offset);
    return Number(element.dataset.sourceStart)+Array.from(before.toString()).length;
  };
  const start=point(range.startContainer,range.startOffset),end=point(range.endContainer,range.endOffset);
  if(start!==null&&end!==null&&end>start)setSelected(start,end);
}
function setSelected(start,end) {
  closeAnchorNote();selectedText={start,end};highlighted={start,end};
  $('selection').textContent=Array.from(current.versions[version-1].content).slice(start,end).join('');
  const native=window.getSelection();
  if($('selectionAction')&&native?.rangeCount){const box=native.getRangeAt(0).getBoundingClientRect();$('selectionAction').style.left=Math.max(8,Math.min(innerWidth-220,box.left))+'px';$('selectionAction').style.top=Math.max(65,box.top-42)+'px';$('selectionAction').hidden=false;}
  drawReading();openAnchorNote('composer');
}
function threadHTML(thread) {
  const leadCanDecide=!manager()&&current.status!=='Approved'&&thread.state==='Open';
  const canComplete=leadCanDecide&&thread.leadDecision==='Accepted';
  const canVerify=manager()&&activeStates.includes(current.status);
  return `<div class="comment thread-colour" style="${threadStyle(thread)}" id="thread-${thread.id}"><div class="thread-reference"><span class="thread-swatch"></span>Comment ${threadNumber(thread)}</div><div class="meta"><span>${thread.required?'REQUIRED':'SUGGESTION'} · v${thread.version}</span><span class="${commentClosed(thread)?'state-completed':''}">${commentClosed(thread)?'Closed':esc(thread.state)}</span></div><button class="thread-open" data-anchor="${thread.id}">${esc(thread.messages[0]?.text||'Open comment')}<span>Open →</span></button><blockquote>${esc(thread.quote)}</blockquote><button class="textbutton" data-anchor="${thread.id}">Show highlight ↗</button>
    ${thread.leadDecision&&thread.leadDecision!=='Pending'?`<p class="lead-decision ${thread.leadDecision==='Rejected'?'rejected':''}">${thread.leadDecision==='Accepted'?'✓ Request approved by content lead':'✕ Request rejected by content lead'}</p>`:''}
    ${thread.messages.map(message=>`<div class="message"><p><b>${esc(message.by)}</b> <span class="small muted">${esc(new Date(message.at).toLocaleDateString())}</span><br>${esc(message.text)}</p>${message.attachments?.length?`<div class="image-row">${message.attachments.map(id=>`<button data-attachment="${id}" aria-label="Open feedback screenshot"><span class="attachment-loading">Loading screenshot…</span></button>`).join('')}</div>`:''}</div>`).join('')}
    ${leadCanDecide&&thread.leadDecision!=='Accepted'?`<div class="lead-request-actions"><details class="rejection-reason"><summary>Reason for rejection</summary><label>Reason<textarea id="decision-${thread.id}" rows="2" maxlength="5000" placeholder="Explain why this change should not be made."></textarea></label></details><div class="actions">${thread.leadDecision!=='Accepted'?`<button class="accept-request" data-thread-action="accept_change" data-thread="${thread.id}">Approve request</button>`:''}<button class="reject-request" data-thread-action="reject_change" data-thread="${thread.id}">Reject request</button></div></div>`:''}
    <label>Reply<textarea id="reply-${thread.id}" data-reply-text="${thread.id}" rows="2" maxlength="5000" placeholder="Ask a question or explain the change."></textarea></label>
    ${current.status!=='Approved'?attachmentTools(thread.id)+`<div class="attachment-tray" id="tray-${thread.id}"></div>`:''}
    <div class="actions"><button class="secondary" data-thread-action="reply" data-thread="${thread.id}">Reply</button>${canComplete?`<button class="done-request" data-thread-action="address" data-thread="${thread.id}">Done</button>`:''}${canVerify?`<button class="secondary" data-thread-action="${commentClosed(thread)?'reopen':'resolve'}" data-thread="${thread.id}">${commentClosed(thread)?'Reopen':'Close comment'}</button>`:''}</div></div>`;
}
async function addFiles(files,context) {
  if(pendingImages.length+files.length>4)throw Error('Attach at most four images at a time.');
  for(const file of files) {
    if(!['image/png','image/jpeg','image/webp'].includes(file.type)||file.size>5*1024*1024)throw Error('Choose PNG, JPEG or WebP images smaller than 5 MB.');
    pendingImages.push({file,context,url:URL.createObjectURL(file),id:crypto.randomUUID()});
  }
  renderImageTray();
}
function renderImageTray() {
  document.querySelectorAll('.attachment-tray').forEach(tray=>{
    const context=tray.id==='attachmentTray'?'comment':tray.id.replace('tray-','');
    tray.innerHTML=pendingImages.filter(image=>image.context===context).map(image=>`<div class="attachment-tile"><img src="${image.url}" alt="Screenshot to attach"><button data-remove-image="${image.id}" aria-label="Remove screenshot">×</button></div>`).join('');
  });
  document.querySelectorAll('[data-remove-image]').forEach(button=>button.onclick=()=>{const image=pendingImages.find(item=>item.id===button.dataset.removeImage);URL.revokeObjectURL(image.url);pendingImages=pendingImages.filter(item=>item!==image);renderImageTray();});
}
function pasteImages(event,context) {
  if(current?.status==='Approved')return;
  const images=[...(event.clipboardData?.items||[])].filter(item=>item.kind==='file'&&item.type.startsWith('image/')).map(item=>item.getAsFile());
  if(images.length){event.preventDefault();run(()=>addFiles(images,context));}
}
async function uploadPending(context='comment') {
  const result=[];
  for(const image of pendingImages.filter(item=>item.context===context)) {
    if(image.uploaded){result.push(image.uploaded);continue;}
    const form=new FormData();form.append('file',image.file);
    const uploaded=await (await request(`/${current.id}/images?version=${current.submittedVersion}`,{method:'POST',body:form})).json();
    image.uploaded=uploaded.id;result.push(uploaded.id);
  }
  return result;
}
async function captureExcerpt() {
  if(!selectedText)throw Error('Highlight a passage first to create a snapshot of it.');
  const quote=Array.from(current.versions[version-1].content).slice(selectedText.start,selectedText.end).join('');
  if(quote.length>5000)throw Error('Select a shorter passage for a snapshot.');
  const canvas=document.createElement('canvas'),context=canvas.getContext('2d');canvas.width=1100;
  context.font='22px sans-serif';const lines=[];
  for(const paragraph of quote.split('\n')){let line='';for(const char of paragraph){if(context.measureText(line+char).width>990){lines.push(line);line=char;}else line+=char;}lines.push(line);}
  canvas.height=Math.max(220,150+lines.length*34);context.fillStyle='#fcfaff';context.fillRect(0,0,canvas.width,canvas.height);context.fillStyle='#7050b4';context.font='bold 20px sans-serif';context.fillText('byteXL · Highlight snapshot · v'+version,45,45);context.fillStyle='#282138';context.font='bold 24px sans-serif';context.fillText(current.title.slice(0,65),45,86);context.font='22px sans-serif';lines.forEach((line,index)=>context.fillText(line,45,137+index*34));
  const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/png'));
  if(!blob)throw Error('The highlight snapshot could not be created.');
  await addFiles([new File([blob],'highlight-snapshot.png',{type:'image/png'})],'comment');
}
async function captureScreen() {
  if(!navigator.mediaDevices?.getDisplayMedia)throw Error('Screen capture is not supported here. Upload or paste your screenshot instead.');
  let stream;
  try {
    stream=await navigator.mediaDevices.getDisplayMedia({video:true,audio:false});
    const video=document.createElement('video');video.srcObject=stream;video.muted=true;await video.play();
    const canvas=document.createElement('canvas');canvas.width=video.videoWidth;canvas.height=video.videoHeight;
    if(!canvas.width||!canvas.height)throw Error('The selected screen could not be captured.');
    canvas.getContext('2d').drawImage(video,0,0);
    const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/png'));
    if(!blob)throw Error('The screenshot could not be created.');
    await addFiles([new File([blob],'review-screenshot.png',{type:'image/png'})],'comment');
  } catch(error) { if(error.name==='NotAllowedError')throw Error('Capture cancelled. You can still upload or paste a screenshot.');throw error; }
  finally { stream?.getTracks().forEach(track=>track.stop()); }
}
async function loadAttachedImages() {
  const readingId=current.id;
  await Promise.all([...document.querySelectorAll('[data-attachment]')].map(async button=>{
    try {
      const response=await request(`/${readingId}/images/${button.dataset.attachment}`),blob=await response.blob();
      if(!button.isConnected)return;
      const url=URL.createObjectURL(blob);blobURLs.push(url);button.innerHTML=`<img src="${url}" alt="Review screenshot">`;
      button.onclick=()=>{$('largeImage').src=url;$('imageDialog').showModal();};
    }catch{if(button.isConnected)button.textContent='Screenshot unavailable';}
  }));
}
function bind(id,fn) { if($(id))$(id).onclick=()=>run(fn); }
async function act(action,data={}) {
  if(action!=='revise')draftGuard();
  if(pendingImages.length&&!['comment','reply','chat'].includes(action))throw Error('Send the feedback with its attached screenshots, or remove the pending screenshots first.');
  const activeAnchorId=anchorNote?.id;const drafts={};document.querySelectorAll('#detail textarea').forEach(field=>{if(field.id!=='readingSource')drafts[field.id]=field.value;});
  current=await api('/'+current.id,{sequence:current.sequence,action,...data});
  const context=action==='comment'?'comment':action==='chat'?'chat':action==='reply'?data.thread:null;
  if(context){pendingImages=pendingImages.filter(image=>{if(image.context!==context)return true;URL.revokeObjectURL(image.url);return false;});delete drafts[action==='comment'?'feedback':action==='chat'?'chatText':'reply-'+data.thread];}
  version=current.versions.length;selectedText=null;highlighted=null;renderDetail();
  Object.entries(drafts).forEach(([id,value])=>{if($(id))$(id).value=value;});
  if(action==='comment'&&data.end>data.start)openAnchorNote(current.threads[current.threads.length-1].id);
  else if(activeAnchorId&&activeAnchorId!=='composer'&&['reply','accept_change','reject_change','reopen'].includes(action))openAnchorNote(activeAnchorId);
  await refresh();
  if(['approve','submit','request_changes'].includes(action))setPanel('none');
  notify(action==='approve'?'Approved.':action==='submit'?'Sent to Smaran for review.':action==='request_changes'?'Sent back for changes.':action==='comment'?'Comment added.':action==='chat'?'Message sent.':action==='address'?'Comment closed.':action==='revise'?(current.unitId?'Saved. Return to the unit to submit your changes.':'Saved. Submit when ready.'):'Saved.');
}
$('newButton').onclick=()=>run(openLibrary);
$('closeDialog').onclick=()=>$('createDialog').close();
$('closeImage').onclick=()=>$('imageDialog').close();
$('createForm').onsubmit=event=>{
  event.preventDefault();run(async()=>{draftGuard();const created=await api('',Object.fromEntries(new FormData(event.target)));$('createDialog').close();event.target.reset();await refresh();await openReading(created.id);});
};
$('fileInput').onchange=()=>run(async()=>{const file=$('fileInput').files[0];if(file){if(file.size>250000)throw Error('Choose a file smaller than 250 KB.');$('newContent').value=await file.text();}});
$('search').oninput=()=>{if(user)renderDashboard();};
$('refresh').onclick=()=>run(async()=>{draftGuard();if(libraryMode){libraryData=await api('/library/courses?refresh=true');renderDashboard();notify('ByteXL catalogue refreshed.');}else{await refresh();if(current)await openReading(current.id);}});
window.addEventListener('beforeunload',event=>{if(hasEdits()){event.preventDefault();event.returnValue='';}});
setInterval(()=>{if(user&&!busy&&!document.hidden)run(async()=>{await refresh();if(current&&items.some(item=>item.id===current.id&&item.sequence>current.sequence))notify('This reading has new activity. Save or copy any unsaved work, then Refresh to see the update.');});},45000);
async function openLibrary(){
  draftGuard();current=null;$('detail').hidden=true;$('sourceDetail').hidden=true;
  libraryMode=true;setScreen('library');$('queue').hidden=true;$('library').hidden=false;
  if(!libraryData){$('library').innerHTML='<div class="card empty">Loading the ByteXL catalogue…</div>';libraryData=await api('/library/courses');}
  renderDashboard();
}
function renderLibrary(){
  if(!libraryData)return;const query=$('search').value.toLowerCase();
  const visible=libraryData.courses.filter(course=>(!sourceAuthorFilter||course.authors.some(author=>author._id===sourceAuthorFilter))&&`${course.title} ${course.authors.map(author=>author.name).join(' ')}`.toLowerCase().includes(query));
  $('library').innerHTML=`${manager()?`<label class="library-author-filter">Content author<select id="sourceAuthor"><option value="">All authors</option>${libraryData.authors.slice().sort((a,b)=>a.name.localeCompare(b.name)).map(author=>`<option value="${esc(author._id)}" ${sourceAuthorFilter===author._id?'selected':''}>${esc(author.name)}</option>`).join('')}</select></label>`:''}<div class="course-grid">${visible.map(course=>`<button class="course-card" data-source-course="${esc(course.id)}"><h3>${esc(course.title)}</h3><span class="small muted">${course.chapterCount} units</span><span class="course-open">Choose a unit →</span></button>`).join('')||'<div class="card empty">No courses match this search.</div>'}</div>`;
  if($('sourceAuthor'))$('sourceAuthor').onchange=event=>{sourceAuthorFilter=event.target.value;renderLibrary();};
  document.querySelectorAll('[data-source-course]').forEach(button=>button.onclick=()=>run(()=>openSourceCourse(button.dataset.sourceCourse)));
}
async function openSourceCourse(id){
  draftGuard();sourceCourse=await api('/library/courses/'+encodeURIComponent(id));sourcePage=null;current=null;setScreen('collection');
  $('sourceDetail').innerHTML=`<div class="detailtop"><div><button class="textbutton back-link" id="closeSource">← Courses</button><h2>${esc(sourceCourse.title)}</h2><p class="small muted">${manager()?'Browse a unit to see its readings.':'Choose the unit you want to work on.'}</p></div></div><div id="unitPicker" class="unit-picker">${sourceCourse.sections.map(section=>`<section class="unit-choice"><div class="unit-choice-heading"><div><h3>${esc(section.title)}</h3><span class="small muted">${section.topics.length} readings</span></div>${!manager()?`<button data-source-unit="${esc(section.id)}">Prepare unit</button>`:''}</div><details class="unit-topic-preview"><summary>View readings</summary>${section.topics.map(topic=>`<button class="source-topic" data-source-page="${esc(topic.id)}">${esc(topic.title)} <span>Read →</span></button>`).join('')}</details></section>`).join('')}</div><div id="sourceReading" hidden></div>`;
  $('closeSource').onclick=()=>run(openLibrary);
  document.querySelectorAll('[data-source-unit]').forEach(button=>button.onclick=()=>run(()=>prepareUnit(button.dataset.sourceUnit)));
  document.querySelectorAll('[data-source-page]').forEach(button=>button.onclick=()=>run(()=>openSourcePage(button.dataset.sourcePage)));
  window.scrollTo({top:0,behavior:'instant'});
}
async function openSourcePage(id){
  $('unitPicker').hidden=true;$('sourceReading').hidden=false;
  $('sourceReading').innerHTML='<p class="muted">Loading reading…</p>';
  sourcePage=await api(`/library/courses/${encodeURIComponent(sourceCourse.id)}/topics/${encodeURIComponent(id)}`);
  document.querySelectorAll('[data-source-page]').forEach(button=>button.classList.toggle('active',button.dataset.sourcePage===id));
  $('sourceReading').className='source-reading card';
  $('sourceReading').innerHTML=`<div class="source-reading-head"><button id="backToUnits" class="textbutton back-link">← Units</button><h2>${esc(sourcePage.title)}</h2>${manager()?`<details class="source-review-start"><summary>Review this published reading</summary><label>Assign requests to<select id="managerReviewOwner">${sourcePage.authors.filter(author=>members.some(member=>member.bytexlId===author._id)).map(author=>`<option value="${esc(author._id)}">${esc(author.name)}</option>`).join('')}</select></label><button id="startManagerReview">Open review tools →</button><p class="small muted">This opens a separate review of the published reading.</p></details>`:''}<p class="small muted">${esc(sourcePage.section)} · Updated ${esc(sourcePage.updated?new Date(sourcePage.updated).toLocaleString():'not supplied')}</p></div><article class="reading-render">${renderReading(sourcePage.content)}</article><details class="source-raw"><summary>View original Markdown</summary><pre>${esc(sourcePage.content)}</pre></details>
    ${manager()?'':`<section class="import-review"><button id="preparePageUnit">Prepare this unit</button><details><summary>Review this reading separately</summary><p class="small muted">Import the current ByteXL version as your private draft. Nothing is submitted or published automatically.</p><label>Completion checklist<textarea id="sourceCriteria" rows="3" maxlength="3000" placeholder="What should the manager verify in this reading?"></textarea></label><button id="importSource">Create review draft →</button></details></section>`}`;
  $('backToUnits').onclick=()=>{$('sourceReading').hidden=true;$('unitPicker').hidden=false;window.scrollTo({top:0,behavior:'instant'});};
  bind('preparePageUnit',()=>prepareUnit(sourcePage.sectionId));
  if($('startManagerReview'))$('startManagerReview').onclick=()=>run(async()=>{const r=await api(`/library/courses/${encodeURIComponent(sourceCourse.id)}/topics/${encodeURIComponent(id)}/start-review`,{authorId:$('managerReviewOwner').value});libraryMode=false;$('library').hidden=true;$('queue').hidden=false;await refresh();await openReading(r.id);setPanel('comments');});
  if($('importSource'))$('importSource').onclick=()=>run(async()=>{
    const draft=await api(`/library/courses/${encodeURIComponent(sourceCourse.id)}/topics/${encodeURIComponent(id)}/import`,{criteria:$('sourceCriteria').value});
    libraryMode=false;$('library').hidden=true;$('queue').hidden=false;await refresh();await openReading(draft.id);notify('Imported the actual ByteXL reading as a private draft. Submit it when it is ready for your manager.');
  });
}
async function previewPush(){
  draftGuard();publishingPreview=await api(`/library/reviews/${current.id}/publish-preview`);
  const p=publishingPreview;
  $('pushPreview').innerHTML=`<p><strong>${esc(p.title)}</strong><br>${esc(p.course)} · Approved version ${p.version}</p><p class="small">${p.alreadyPublished?'ByteXL already contains this approved content. This action will verify it without writing again.':`This updates the original ByteXL reading. ${p.added} lines added, ${p.removed} lines removed.`}</p><pre class="push-diff">${esc(p.diff||'No content differences.')}</pre>`;
  $('confirmPush').textContent=p.alreadyPublished?'Verify approved content':'Push approved version to ByteXL';$('pushDialog').showModal();
}
$('cancelPush').onclick=()=>$('pushDialog').close();
$('confirmPush').onclick=()=>run(async()=>{
  if(!publishingPreview)return;
  $('confirmPush').disabled=true;
  try{
    const p=publishingPreview;
    current=await api(`/library/reviews/${current.id}/publish`,{sequence:p.sequence,version:p.version,sourceHash:p.sourceHash,confirmed:true});
    $('pushDialog').close();current=await api('/'+current.id);version=current.versions.length;panelMode='none';renderDetail();await refresh();notify('Approved changes pushed to ByteXL and verified against the live reading.');
  }finally{$('confirmPush').disabled=false;}
});
run(boot);

setInterval(()=>{if(user&&current&&panelMode==='chat'&&!busy&&!document.hidden&&!hasEdits()&&!pendingImages.length&&!$('chatText')?.value&&!$('feedback')?.value)run(async()=>{const remote=await api('/'+current.id);if(remote.sequence!==current.sequence){current=remote;version=Math.min(version,current.versions.length);renderDetail();}});},6000);

async function prepareUnit(sectionId){
  draftGuard();const section=sourceCourse.sections.find(item=>item.id===sectionId);
  const buttons=[...document.querySelectorAll('[data-source-unit]')].filter(button=>button.dataset.sourceUnit===sectionId);
  buttons.forEach(button=>{button.disabled=true;button.textContent='Opening…';});notify('Loading the unit’s readings…');
  try{
    const unit=await api(`/library/courses/${encodeURIComponent(sourceCourse.id)}/units/${encodeURIComponent(sectionId)}/import`,{criteria:'Check accuracy, examples, reading order and consistency across the whole unit.'});
    libraryMode=false;$('library').hidden=true;$('queue').hidden=false;await refresh();await openReading(unit.id);notify();
  }finally{buttons.forEach(button=>{button.disabled=false;button.textContent='Prepare unit';});}
}
