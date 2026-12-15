const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.UPLOADER_HTML||__dirname+'/../index.html','utf8');
const source=html.slice(html.indexOf('  async function postJson('),html.indexOf('  async function previewProductUpload('));
function setup(responses=[200]) {
  const calls=[];
  const context={Blob,Response,CompressionStream,JSON,setTimeout:r=>r(),setProgress(){},previewProductUploadUrl:'/match',
    async fetchOrExplain(url,options){
      calls.push({url,options});const next=responses.shift()??200;if(next instanceof Error)throw next;
      return new Response(JSON.stringify(next===400?{detail:'There was an error parsing the body'}:{plan:{canUpload:true}}),{status:next});
    }};
  vm.createContext(context);vm.runInContext('const JSON_GZIP_THRESHOLD=256*1024,JSON_GZIP_MAX_BYTES=25*1024*1024;'+source,context);
  return {context,calls};
}
(async()=>{
  let app=setup();await app.context.postJson('/upload',{text:'x'.repeat(26*1024*1024)});
  assert.equal(app.calls.length,1);assert.equal(app.calls[0].options.headers['Content-Encoding'],undefined);
  assert.equal(typeof app.calls[0].options.body,'string');
  app=setup();await app.context.postJson('/upload',{text:'x'.repeat(1024*1024)});
  assert.equal(app.calls[0].options.headers['Content-Encoding'],'gzip');
  app=setup([Error('Failed to fetch')]);await assert.rejects(app.context.postJson('/upload',{text:'x'.repeat(1024*1024)}),/Failed/);
  assert.equal(app.calls.length,1); // Never replay a write after an ambiguous connection loss.
  app=setup([400,200]);await app.context.postJson('/upload',{text:'x'.repeat(1024*1024)});
  assert.equal(app.calls.length,2);assert.equal(app.calls[1].options.headers['Content-Encoding'],undefined);
  app=setup([502,503,200]);await app.context.requestUploadPlan({files:[{path:'Course/README.md',markdown:'| 1 | [Topic](01.md) | Exact title |'}, {path:'Course/01.md',markdown:'x'.repeat(27*1024*1024)}]});
  assert.equal(app.calls.length,3);
  const metadata=JSON.parse(app.calls[0].options.body);
  assert.equal(metadata.files[1].markdown,'');assert.match(metadata.files[0].markdown,/Exact title/);
  assert(app.calls[0].options.body.length<1024);
  app=setup([401]);await assert.rejects(app.context.requestUploadPlan({files:[]}),/401/);assert.equal(app.calls.length,1);
  console.log('Thin matching payload, README titles, large plain JSON, safe read retries and no ambiguous write replay passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
