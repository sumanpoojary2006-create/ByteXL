const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(__dirname + '/../index.html', 'utf8');
for (const match of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)) new vm.Script(match[1]);
const functions = html.slice(html.indexOf('  async function requestUploadPlan('), html.indexOf('  function rewriteMarkdownImages('));
async function scenario({canUpload = true, matchOk = true, uploadOk = true, creates = 0, readFailures = 0, writeFailure = false} = {}) {
  const calls = [], events = [];
  const elements = {
    readingSelect: {value: 'course-1'}, createMissingChoice: {checked: true},
    replaceAllChoice: {checked: false}, progress: {style: {}}
  };
  const context = {
    isLocalDev: true, $: id => elements[id], setTimeout: resolve => resolve(), previewProductUploadUrl: '/match', uploadToProductUrl: '/upload',
    setProgress() {}, setStep() {}, showUploadPreview() {events.push('blocked');},
    showProductUploadSuccess() {events.push('uploaded');}, showError(message) {events.push(message);},
    async postJson(url, payload) {
      calls.push({url, payload});
      const failRead = url === '/upload' && readFailures-- > 0;
      return {ok: url === '/match' ? matchOk : uploadOk && !failRead && !writeFailure,
        status: failRead || writeFailure ? 502 : 200,
        async json() {return url === '/match' ? {plan: {canUpload, creates,
          items: [{pageAction: creates ? 'create' : 'update', pageId: creates ? null : 'page-1'}]}}
          : failRead ? {detail: 'ByteXL read failed: 502 Server Error'}
          : writeFailure ? {detail: 'ByteXL update failed: 502 Server Error'} : {};}};
    }
  };
  vm.createContext(context);
  vm.runInContext('let preparedZipBlob, preparedZipName, preparedUploadPayload, lastPreviewPlan, courseUploadState=null;' + functions, context);
  await context.previewProductUpload({zipBlob: {}, outputName: 'course.zip', stats: {},
    uploadFiles: [{path: 'Unit/Topic.md', markdown: 'Converted content'}]});
  return {calls, events};
}
(async () => {
  let result = await scenario();
  assert.deepEqual(result.calls.map(c => c.url), ['/match', '/upload']);
  assert.equal(result.calls[1].payload.confirm, true);
  assert.equal(result.calls[1].payload.files[0].markdown, 'Converted content');
  assert.deepEqual(result.events, ['uploaded']);
  result = await scenario({canUpload: false});
  assert.deepEqual(result.calls.map(c => c.url), ['/match']);
  assert.deepEqual(result.events, ['blocked']);
  result = await scenario({uploadOk: false});
  assert.deepEqual(result.events, ['Upload failed.']);
  await assert.rejects(scenario({matchOk: false}), /Topic matching failed/);
  result = await scenario({readFailures: 1});
  assert.equal(result.calls.filter(c => c.url === '/upload').length, 2);
  assert.deepEqual(result.events, ['uploaded']);
  result = await scenario({readFailures: 10});
  assert.equal(result.calls.filter(c => c.url === '/upload').length, 3);
  assert.match(result.events[0], /ByteXL read failed/);
  result = await scenario({readFailures: 1, creates: 1});
  assert.equal(result.calls.filter(c => c.url === '/upload').length, 1);
  result = await scenario({writeFailure: true});
  assert.equal(result.calls.filter(c => c.url === '/upload').length, 1);
  console.log('ZIP automatic publishing, blocked mapping, and failure handling passed; inline JavaScript parses.');
})().catch(error => {console.error(error); process.exitCode = 1;});
