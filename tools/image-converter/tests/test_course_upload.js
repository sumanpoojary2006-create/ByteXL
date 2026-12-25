const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const source=fs.readFileSync(__dirname+'/../api/course-upload.js','utf8').replace(/^import .*\n/,'').replace('export default async function handler','async function handler');
const digest=text=>crypto.createHash('sha256').update(text).digest('hex');
const clone=value=>JSON.parse(JSON.stringify(value));
function setup(){
  const db={course:{_id:'course1',title:'Test course',description:'Keep',contentSections:[{_id:'unit1',title:'Unit 1',contentPages:[{_id:'page1',title:'Old',publishStatus:'published'},{_id:'unused',title:'Keep unless replacing'}]}]},pages:{page1:{_id:'page1',title:'Old',markdown:'Old body',custom:'preserve'},unused:{_id:'unused',markdown:'Unused'}},writes:0,structureWrites:0,nextId:0,loseNewPageResponse:false,loseFinishResponse:false};
  const context={Buffer,URL,AbortSignal,Date,Map,Set,Object,Number,JSON,Promise,...crypto,process:{env:{BYTEXL_UPLOAD_TOKEN:'test-only-key'}},console:{error(){}},
    async fetch(url,options){assert(url.startsWith('https://app.bytexl.ai/api/'));const path=new URL(url).pathname;let result;
      if(path==='/api/content/v2/list')result={items:[{_id:'course1'}]};
      else if(path==='/api/getId')result={id:'new'+(++db.nextId)};
      else if(path==='/api/content/course1')result={data:clone(db.course)};
      else if(path.startsWith('/api/content-page/'))result={data:clone(db.pages[path.split('/').pop()]||null)};
      else if(path==='/api/content-page'){
        const page=JSON.parse(options.body);assert(page._id);db.pages[page._id]=page;db.writes++;
        if(db.loseNewPageResponse&&page._id!=='page1'){db.loseNewPageResponse=false;throw Error('Lost response after saving');}result={data:clone(page)};
      }else if(path==='/api/content'){
        db.course=JSON.parse(options.body);db.structureWrites++;
        if(db.loseFinishResponse){db.loseFinishResponse=false;throw Error('Lost final response');}result={data:clone(db.course)};
      }else throw Error(path);
      return {ok:true,status:200,async json(){return result;}};
    }};
  vm.createContext(context);vm.runInContext(source,context);
  async function call(body,origin='https://uploader.example',method='POST'){
    const res={setHeader(){},status(code){this.code=code;return this;},json(body){this.body=body;return this;}};
    await context.handler({method,headers:{origin,host:'uploader.example'},body},res);return res;
  }
  return {db,call};
}
const manifest={operation:'begin',readingId:'course1',createMissing:true,replaceAll:true,items:[
  {path:'Unit1/Topic.md',topicTitle:'Updated',unitTitle:'Unit 1',sectionId:'unit1',sectionAction:'update',pageId:'page1',pageAction:'update',digest:digest('Updated body')},
  {path:'Unit2/New.md',topicTitle:'New topic',unitTitle:'Unit 2',sectionAction:'create',pageAction:'create',digest:digest('New body')}
]};
(async()=>{
  const {db,call}=setup();assert.equal((await call({},'', 'GET')).body.upstream,'connected');assert.equal((await call(manifest,'https://other.example')).code,403);
  const foreign=clone(manifest);foreign.items[0].pageId='outside';assert.equal((await call(foreign)).code,409);
  const session=await call(manifest);assert.equal(session.code,200);const ticket=session.body.ticket;
  assert.equal((await call({operation:'topic',ticket:ticket+'bad',index:0,markdown:'Updated body'})).code,403);
  assert.equal((await call({operation:'topic',ticket,index:0,markdown:'Wrong body'})).code,400);
  assert.equal((await call({operation:'finish',ticket,receipts:[]})).code,409);assert.equal(db.structureWrites,0);
  const first=await call({operation:'topic',ticket,index:0,markdown:'Updated body'});assert.equal(first.code,200);assert.equal(db.pages.page1.custom,'preserve');
  db.loseNewPageResponse=true;assert.equal((await call({operation:'topic',ticket,index:1,markdown:'New body'})).code,502);
  const second=await call({operation:'topic',ticket,index:1,markdown:'New body'});assert.equal(second.code,200);
  assert.equal(Object.keys(db.pages).length,3); // Retry updated the same new ID.
  assert.equal((await call({operation:'finish',ticket,receipts:[first.body.receipt,first.body.receipt]})).code,409);
  const finish={operation:'finish',ticket,receipts:[first.body.receipt,second.body.receipt]};
  db.loseFinishResponse=true;assert.equal((await call(finish)).code,502);
  const done=await call(finish);assert.equal(done.code,200);assert.equal(db.structureWrites,1);
  assert.equal(done.body.updatedTopics,1);assert.equal(done.body.createdTopics,1);assert.equal(done.body.createdUnits,1);
  assert.equal(db.course.description,'Keep');assert.equal(db.course.contentSections.length,2);assert.equal(db.course.contentSections[0].contentPages.length,1);
  assert.equal(db.course.contentSections[1].contentPages[0]._id,Object.keys(db.pages).find(id=>id.startsWith('new')));
  // Concurrent structural edits must not be overwritten.
  const conflict=setup();const cs=await conflict.call(manifest);const ct=cs.body.ticket;
  const r1=await conflict.call({operation:'topic',ticket:ct,index:0,markdown:'Updated body'}),r2=await conflict.call({operation:'topic',ticket:ct,index:1,markdown:'New body'});
  conflict.db.course.contentSections[0].title='Concurrent edit';
  assert.equal((await conflict.call({operation:'finish',ticket:ct,receipts:[r1.body.receipt,r2.body.receipt]})).code,409);assert.equal(conflict.db.structureWrites,0);
  console.log('Chunked publishing: verified bodies, signed receipts, fixed-ID retries, atomic structure switch, origin restrictions and concurrent edit protection passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
