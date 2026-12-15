const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.UPLOADER_HTML||__dirname+'/../index.html','utf8');
for(const m of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
const source=html.slice(html.indexOf('  async function courseUploadRequest('),html.indexOf('  async function commitProductUpload('));
(async()=>{
  const operations=[];let failing=true,beginCount=0;
  const context={crypto:require('node:crypto').webcrypto,TextEncoder,Uint8Array,AbortSignal,Map,JSON,setTimeout:r=>r(),setProgress(){},
    async fetchOrExplain(url,options){
      assert.equal(url,'/api/course-upload');assert(Buffer.byteLength(options.body)<10000);
      const b=JSON.parse(options.body);operations.push(b);
      if(b.operation==='begin'){beginCount++;assert.equal(b.items.length,2);assert.equal(b.items[0].digest.length,64);assert(!('markdown' in b.items[0]));return {ok:true,json:async()=>({ticket:'signed-session'})};}
      if(b.operation==='topic'){
        if(b.index===1&&failing)return {ok:false,status:502,json:async()=>({detail:'Temporary ByteXL save failure'})};
        return {ok:true,json:async()=>({receipt:'receipt-'+b.index})};
      }
      assert.deepEqual(b.receipts,['receipt-0','receipt-1']);return {ok:true,json:async()=>({updatedTopics:2})};
    }};
  vm.createContext(context);vm.runInContext('let courseUploadState=null;let preparedUploadPayload={readingId:"course1",createMissing:true,replaceAll:true,files:[{path:"A.md",markdown:"First"},{path:"B.md",markdown:"Second"}]};let lastPreviewPlan={items:[{path:"A.md",topicTitle:"A"},{path:"B.md",topicTitle:"B"}]};'+source,context);
  await assert.rejects(context.publishCourseInChunks(),/Temporary/);
  assert.equal(operations.filter(o=>o.operation==='topic'&&o.index===0).length,1);
  assert.equal(operations.filter(o=>o.operation==='topic'&&o.index===1).length,3);
  assert.equal(operations.some(o=>o.operation==='finish'),false);
  failing=false;const result=await context.publishCourseInChunks();assert.equal(result.updatedTopics,2);assert.equal(beginCount,1);
  assert.equal(operations.filter(o=>o.operation==='topic'&&o.index===0).length,1); // Successful topics were not sent again.
  assert.equal(vm.runInContext('courseUploadState',context),null);
  console.log('Browser topic requests stay small; interrupted upload resumes at the failed topic without rebuilding or resending completed topics.');
})().catch(error=>{console.error(error);process.exitCode=1;});
