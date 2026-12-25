const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const {timingSafeEqual} = require('node:crypto');
const source = fs.readFileSync(__dirname + '/../api/bytexl-proxy.js', 'utf8')
  .replace('import { timingSafeEqual } from "node:crypto";', '')
  .replace('export default async function handler', 'async function handler');
async function run(method, replies, authorized = true) {
  let calls = 0, cancelled = 0;
  const context = {Buffer, URL, AbortSignal, Date, timingSafeEqual,
    process: {env: {BYTEXL_UPLOAD_TOKEN: 'test-only-token'}},
    setTimeout: resolve => resolve(),
    fetch: async (url, options) => {
      assert.equal(url.origin, 'https://app.bytexl.ai');
      assert.equal(options.method, method);
      const reply = replies[Math.min(calls++, replies.length - 1)];
      if (reply instanceof Error) throw reply;
      return {status: reply, body: {cancel: async () => {cancelled++;}},
        headers: {get: () => 'application/json'},
        arrayBuffer: async () => Buffer.from('{"data":{"_id":"page-1"}}')};
    }};
  vm.createContext(context);vm.runInContext(source, context);
  const response = {status(code) {this.code = code;return this;}, setHeader() {},
    json(body) {this.body = body;return this;}, send(body) {this.body = body;return this;}};
  await context.handler({method,headers:{authorization:authorized ? 'Bearer test-only-token' : ''},
    query:{path:'api/content-page/page-1'}, body:{}}, response);
  return {calls, cancelled, response};
}
(async () => {
  let r = await run('GET', [502, 200]);assert.equal(r.calls,2);assert.equal(r.cancelled,1);assert.equal(r.response.code,200);
  r = await run('GET', [new Error('connection reset'), 503, 200]);assert.equal(r.calls,3);assert.equal(r.response.code,200);
  r = await run('GET',[504]);assert.equal(r.calls,3);assert.equal(r.response.code,504);
  r = await run('GET',[401]);assert.equal(r.calls,1);assert.equal(r.response.code,401);
  r = await run('POST',[502,200]);assert.equal(r.calls,1);assert.equal(r.response.code,502);
  r = await run('POST',[new Error('connection reset'),200]);assert.equal(r.calls,1);assert.equal(r.response.code,502);
  r = await run('GET',[200],false);assert.equal(r.calls,0);assert.equal(r.response.code,401);
  const html=fs.readFileSync(__dirname+'/../index.html','utf8');
  const commit=html.slice(html.indexOf('async function commitProductUpload'),html.indexOf('function rewriteMarkdownImages'));
  assert.equal(commit.includes('downloadBlob('),false);
  console.log('Proxy retry recovery, bounded failures, auth, write non-retry, and no automatic ZIP download passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
