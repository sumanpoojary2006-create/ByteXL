const fs=require('node:fs');const fsp=require('node:fs/promises');
const vm=require('node:vm');const assert=require('node:assert/strict');const crypto=require('node:crypto');
const JSZip=require('jszip');
const context={JSZip,Blob,TextDecoder,TextEncoder,Uint8Array,DataView,Map,Set};
vm.createContext(context);vm.runInContext(fs.readFileSync(__dirname+'/../large-zip.js','utf8'),context);
(async()=>{
  // Check round-trip rewriting separately on a small archive.
  const source=new JSZip();source.file('Unit/Topic.md','Before');source.file('Unit/images/test.bin',Uint8Array.from([0,1,2,255]));
  const original=await source.generateAsync({type:'blob',compression:'DEFLATE'});
  const zip=await context.openLargeZip(original);
  assert.equal(await zip.files['Unit/Topic.md'].async('string'),'Before');
  zip.file('Unit/Topic.md','After');zip.file('report.md','Report');
  const output=await zip.generateAsync({});
  const decoded=await JSZip.loadAsync(await output.arrayBuffer());
  assert.equal(await decoded.file('Unit/Topic.md').async('string'),'After');
  assert.equal(await decoded.file('report.md').async('string'),'Report');
  assert.deepEqual(Array.from(await decoded.file('Unit/images/test.bin').async('uint8array')),[0,1,2,255]);
  await assert.rejects(context.openLargeZip(new Blob(['not a zip'])),/directory/);
  if(process.env.LARGE_ZIP_PATH){
    const file=await fs.openAsBlob(process.env.LARGE_ZIP_PATH);
    file.arrayBuffer=()=>{throw Error('Whole-file reads are forbidden');};
    let largestRange=0;const slice=file.slice.bind(file);
    file.slice=(start,end)=>{const chunk=slice(start,end);largestRange=Math.max(largestRange,chunk.size);return chunk;};
    const large=await context.openLargeZip(file);
    const expected=JSON.parse(await fsp.readFile('/tmp/bytexl-large-zip-expectations.json','utf8'));
    for(const entry of expected){
      const bytes=await large.files[entry.name].async('uint8array');
      assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),entry.sha);
    }
    large.file(expected[0].name,'Large archive replacement');
    const rebuilt=await large.generateAsync({});
    const roundtrip=await context.openLargeZip(rebuilt);
    assert.equal(await roundtrip.files[expected[0].name].async('string'),'Large archive replacement');
    assert(largestRange<16*1024*1024);
    console.log(JSON.stringify({archiveBytes:file.size,entries:Object.keys(large.files).length,largestReadBytes:largestRange,verifiedHighOffset:expected.some(e=>e.offset>2**31),roundtrip:true}));
  }
  console.log('Large ZIP range reads, unchanged assets and replacement text round-trip passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
