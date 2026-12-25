const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(process.env.UPLOADER_HTML || __dirname + '/../index.html', 'utf8');
for (const match of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)) new vm.Script(match[1]);
const source = html.slice(html.indexOf('  async function handleZipFile('), html.indexOf('  async function convertSelectedZip('));
function setup(upload = false) {
  const elements = new Map(), uploads = [], errors = [];
  const $ = id => {
    if (!elements.has(id)) elements.set(id, {style:{},classList:{add(){},remove(){}},value:'',textContent:''});
    return elements.get(id);
  };
  $('uploadChoice').checked = upload; $('readingSelect').value = 'course-1';
  const context = {$,Uint8Array,looksLikeZip:f=>f.name.endsWith('.zip'),
    stripExtension:name=>name.replace(/\.zip$/i,''),resetPreparedUpload(){},
    showError:message=>errors.push(message),setProgress(){},updateControls(){},
    convertSelectedZip:()=>uploads.push(vm.runInContext('zipBlob', context))};
  vm.createContext(context);
  vm.runInContext('let processing=false,zipBlob=null,sourceName="";'+source,context);
  return {context, $, uploads, errors, state:()=>vm.runInContext('({processing,zipBlob,sourceName})',context)};
}
(async()=>{
  let app=setup(); let available=true,reads=0;
  const file={name:'FastAPI.zip',async arrayBuffer(){reads++;if(!available)throw Object.assign(Error('Permission lost'),{name:'NotReadableError'});return Uint8Array.from([80,75,3,4]).buffer;}};
  await app.context.handleZipFile(file);available=false;
  assert.equal(reads,1);assert.deepEqual(Array.from(app.state().zipBlob),[80,75,3,4]);
  assert.equal(app.$('fileInput').value,'');
  app.$('uploadChoice').checked=true;await app.context.convertSelectedZip();
  assert.deepEqual(Array.from(app.uploads[0]),[80,75,3,4]);assert.equal(reads,1);
  // A failed replacement must not keep the previous good file or upload it.
  await app.context.handleZipFile(file);
  assert.equal(app.state().zipBlob,null);assert.equal(app.uploads.length,1);
  assert.match(app.errors[0],/Select it again/);assert.equal(app.state().processing,false);
  assert.equal(app.$('fileInput').value,'');
  available=true;await app.context.handleZipFile(file);assert.equal(app.uploads.length,2);
  // Multi-gigabyte input must use the range reader, never File.arrayBuffer.
  app=setup(true);
  const ranged={files:{'Topic.md':{}}};let opened=0;
  app.context.openLargeZip=async input=>{opened++;assert.equal(input.size,2234812304);return ranged;};
  await app.context.handleZipFile({name:'Large.zip',size:2234812304,arrayBuffer:()=>{throw Error('Whole-file read');}});
  assert.equal(opened,1);assert.equal(app.state().zipBlob,ranged);assert.equal(app.uploads.length,1);
  // Ignore a second drop while the first file is being captured.
  app=setup(true);let release;
  const waiting={name:'First.zip',arrayBuffer:()=>new Promise(resolve=>{release=resolve;})};
  const pending=app.context.handleZipFile(waiting);
  await app.context.handleZipFile({name:'Second.zip',arrayBuffer:async()=>{throw Error('Should not read');}});
  release(Uint8Array.from([80,75]).buffer);await pending;
  assert.equal(app.state().sourceName,'First');assert.equal(app.uploads.length,1);
  await app.context.handleZipFile({name:'Empty.zip',arrayBuffer:async()=>new ArrayBuffer(0)});
  assert.equal(app.state().zipBlob,null);assert.equal(app.uploads.length,1);
  console.log('ZIP capture, lost file access, same-name reselection, concurrent drop, empty file and script syntax checks passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
