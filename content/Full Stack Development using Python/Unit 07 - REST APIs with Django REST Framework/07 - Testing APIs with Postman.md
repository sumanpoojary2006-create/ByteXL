## Trying an API without writing a front end

A browser can only easily send `GET` requests by typing an address. An API also needs `POST`, `PATCH` and `DELETE` requests with JSON bodies and custom headers, and the React front end that will eventually send them may not exist yet. Developers need a way to send any request to an API, see exactly what comes back, save those requests for later, and check automatically that the responses are still correct after every change.

To check an API while you build it, you need a way to send any kind of request, with any body and any header, without first writing a front end. Postman lets you do exactly that and keep your requests for reuse. It is the tool most developers reach for when they need to see what an API really returns.

![A client such as Postman lets you call and check an API before any front end exists](images/u07-07-postman-as-test-client.png)

> A client such as Postman lets you call and check an API before any front end exists

Postman is the most widely used tool for this. It is a free desktop application (also available in a browser) in which you build HTTP requests through a form, send them, and inspect the response's status, headers and body. Requests can be saved into collections, shared with teammates, parameterised with variables, and given small test scripts that check the responses. A collection can also be run from the command line with Newman, Postman's command-line runner, which is how the outputs on this page were produced.

The examples test the library's books API, served by Django's development server at `http://127.0.0.1:8000/api/books/` with the usual list, create, retrieve, update and delete operations.

## Sending a first request

In Postman, a new request tab has four parts that map directly onto HTTP:

| Postman area | HTTP part | Example |
|---|---|---|
| Method drop-down | Request method | `GET`, `POST`, `PATCH`, `DELETE` |
| URL bar | URL, with query parameters | `http://127.0.0.1:8000/api/books/?genre=FIC` |
| Headers tab | Request headers | `Accept: application/json` |
| Body tab, "raw" and "JSON" | Request body | `{"title": "Mr. Sampath", ...}` |

Choose `GET`, enter `http://127.0.0.1:8000/api/books/` and press Send. The lower half of the window shows the response: the status (`200 OK`), the time taken, the size, and tabs for the body (pretty-printed JSON), the cookies and the headers. For a `POST`, choose the Body tab, select "raw" and "JSON", and type the JSON; Postman adds the `Content-Type: application/json` header automatically. Forgetting to choose JSON is the most common mistake: the body is then sent as plain text, and DRF replies with `415 Unsupported Media Type`.

Make sure the Django development server is running before sending anything, or Postman reports that it could not connect.

## Collections and variables

Saved requests are grouped into a collection, for example "Library API", with folders inside it if needed. A collection documents the API for the team and can be exported as a JSON file, committed to the project's repository and imported by anyone else.

Typing `http://127.0.0.1:8000` into every request makes them hard to move to a deployed server. Variables solve this. Define a variable `base_url` on the collection (or in an environment, a named set of variables such as "Local" and "Production") and write URLs as `{{base_url}}/api/books/`. Switching the environment points every request at a different server.

Variables can also be set by scripts while the collection runs. The pattern below is the heart of testing a CRUD API: the `POST` request saves the ID of the book it created into a variable, and the following requests use `{{book_id}}` to read, update and delete that same book.

## Tests: checking responses automatically

Each request in Postman has a Scripts tab with a "Post-response" section (labelled "Tests" in older versions) where you write short JavaScript checks that run after the response arrives. Postman provides the `pm` object for this: `pm.response` is the response, `pm.test(name, function)` defines a named check, and `pm.expect(...)` makes assertions. You do not need to know much JavaScript; the snippets panel beside the editor inserts the common checks.

![A Postman test compares the response with what you expect](images/u07-07-postman-test-check.png)

> A Postman test compares the response with what you expect

```text
pm.test("status is 201", function () {
    pm.response.to.have.status(201);
});
pm.test("title is saved", function () {
    pm.expect(pm.response.json().title).to.eql("Mr. Sampath");
});
pm.collectionVariables.set("book_id", pm.response.json().id);
```

These three statements check the status code, check a field in the JSON body, and store the new book's ID for later requests. Every time the request is sent, the Test Results tab shows each check as passed or failed.

## A complete collection for the books API

Here is a collection that walks through the whole life of one book and also checks the error cases, exported from Postman as `library-api.postman_collection.json` (Postman's format version 2.1). It is long because it is complete; in Postman you see it as eight neatly named requests.

```json
{
  "info": {
    "name": "Library API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "variable": [
    {"key": "base_url", "value": "http://127.0.0.1:8000"},
    {"key": "book_id", "value": ""}
  ],
  "item": [
    {
      "name": "List books",
      "request": {"method": "GET", "url": "{{base_url}}/api/books/"},
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('status is 200', () => pm.response.to.have.status(200));",
        "pm.test('returns a list of 5 books', () => pm.expect(pm.response.json()).to.have.lengthOf(5));"
      ]}}]
    },
    {
      "name": "Create book",
      "request": {
        "method": "POST",
        "url": "{{base_url}}/api/books/",
        "header": [{"key": "Content-Type", "value": "application/json"}],
        "body": {"mode": "raw", "raw": "{\"title\": \"Mr. Sampath\", \"author\": 1, \"genre\": \"FIC\", \"published_year\": 1949, \"copies\": 2}"}
      },
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('status is 201', () => pm.response.to.have.status(201));",
        "pm.test('title is saved', () => pm.expect(pm.response.json().title).to.eql('Mr. Sampath'));",
        "pm.collectionVariables.set('book_id', pm.response.json().id);"
      ]}}]
    },
    {
      "name": "Get created book",
      "request": {"method": "GET", "url": "{{base_url}}/api/books/{{book_id}}/"},
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('status is 200', () => pm.response.to.have.status(200));",
        "pm.test('same id', () => pm.expect(pm.response.json().id).to.eql(Number(pm.collectionVariables.get('book_id'))));"
      ]}}]
    },
    {
      "name": "Update copies",
      "request": {
        "method": "PATCH",
        "url": "{{base_url}}/api/books/{{book_id}}/",
        "header": [{"key": "Content-Type", "value": "application/json"}],
        "body": {"mode": "raw", "raw": "{\"copies\": 4}"}
      },
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('status is 200', () => pm.response.to.have.status(200));",
        "pm.test('copies updated', () => pm.expect(pm.response.json().copies).to.eql(4));"
      ]}}]
    },
    {
      "name": "Create invalid book",
      "request": {
        "method": "POST",
        "url": "{{base_url}}/api/books/",
        "header": [{"key": "Content-Type", "value": "application/json"}],
        "body": {"mode": "raw", "raw": "{\"title\": \"\", \"author\": 1, \"published_year\": 1949}"}
      },
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('status is 400', () => pm.response.to.have.status(400));",
        "pm.test('error names the title field', () => pm.expect(pm.response.json()).to.have.property('title'));"
      ]}}]
    },
    {
      "name": "Delete book",
      "request": {"method": "DELETE", "url": "{{base_url}}/api/books/{{book_id}}/"},
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('status is 204', () => pm.response.to.have.status(204));"
      ]}}]
    },
    {
      "name": "Deleted book is gone",
      "request": {"method": "GET", "url": "{{base_url}}/api/books/{{book_id}}/"},
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('status is 404', () => pm.response.to.have.status(404));"
      ]}}]
    },
    {
      "name": "Response time is acceptable",
      "request": {"method": "GET", "url": "{{base_url}}/api/books/"},
      "event": [{"listen": "test", "script": {"exec": [
        "pm.test('under 1000 ms', () => pm.expect(pm.response.responseTime).to.be.below(1000));",
        "pm.test('JSON content type', () => pm.response.to.have.header('Content-Type', 'application/json'));"
      ]}}]
    }
  ]
}
```

## Running the whole collection

In Postman, the collection's Run button opens the Collection Runner, which sends every request in order and shows a summary of passed and failed tests. The same collection runs from a terminal with Newman, installed through Node.js's package manager with `npm install -g newman`. Running from the terminal is what allows API tests to be part of an automated pipeline that runs on every change to the code.

```bash norun
python manage.py runserver 8000 > /dev/null 2>&1 &
sleep 3
newman run library-api.postman_collection.json --reporters cli --color off > run.txt 2>&1
grep -E '^(→|  (GET|POST|PATCH|DELETE) |  ✓|  ✗|  [0-9]+\. )' run.txt | sed -E 's/ \[[^]]*\]$//'
grep -E '│ +(requests|test-scripts|assertions) ' run.txt
kill %1
```

```text
→ List books
  GET http://127.0.0.1:8000/api/books/
  ✓  status is 200
  ✓  returns a list of 5 books
→ Create book
  POST http://127.0.0.1:8000/api/books/
  ✓  status is 201
  ✓  title is saved
→ Get created book
  GET http://127.0.0.1:8000/api/books/6/
  ✓  status is 200
  ✓  same id
→ Update copies
  PATCH http://127.0.0.1:8000/api/books/6/
  ✓  status is 200
  ✓  copies updated
→ Create invalid book
  POST http://127.0.0.1:8000/api/books/
  ✓  status is 400
  ✓  error names the title field
→ Delete book
  DELETE http://127.0.0.1:8000/api/books/6/
  ✓  status is 204
→ Deleted book is gone
  GET http://127.0.0.1:8000/api/books/6/
  ✓  status is 404
→ Response time is acceptable
  GET http://127.0.0.1:8000/api/books/
  ✓  under 1000 ms
  ✓  JSON content type
│                requests │                8 │                0 │
│            test-scripts │                8 │                0 │
│              assertions │               14 │                0 │
```

All eight requests ran in order, every assertion passed, and the summary table counts the requests and assertions. The timing of each request is left out above because it differs on every run.

The collection tests behaviour, not just success. It confirms that invalid data is refused with 400, that the error names the right field, and that a deleted book really returns 404 afterwards. A collection like this, rerun after every change, catches the day someone accidentally makes `title` optional or breaks the delete endpoint.

## When a test fails

Failures are reported against the request and the check that failed. Suppose a librarian has added a sixth book to the database before the collection is run again:

```bash norun
python manage.py runserver 8000 > /dev/null 2>&1 &
sleep 3
newman run library-api.postman_collection.json --reporters cli --color off > run.txt 2>&1
grep -E -A2 '^ +[0-9]+\. +AssertionError' run.txt | sed -E 's/ +$//'
kill %1
```

```text
 1.  AssertionError  returns a list of 5 books
                     expected [ { id: 1, …(5) }, …(5) ] to have a length of 5 but got 6
                     at assertion:1 in test-script
```

The message names the test and shows the expected and actual values, which points directly at what changed. In this case the test itself was too rigid: counting exactly 5 books only works on a fixed test database. Good API tests check rules that should always hold, such as "returns a list" or "every book has a title", or they create the exact data they then check, as the create-read-update-delete sequence does.

## Postman, curl and automated tests

| Tool | Best for |
|---|---|
| Postman | Exploring an API by hand, sharing requests with a team, quick regression checks with collections |
| `curl` | One-off requests from a terminal and copy-paste examples in documentation |
| Django and DRF test cases (`APITestCase`) | Tests that live in the code, run with `python manage.py test`, on a fresh test database every time |

Postman can export any request as a `curl` command (the code icon beside the Send button), and can import a `curl` command as a request, which makes moving between the two easy. All three tools send the same HTTP requests; what differs is where the requests are kept and how they are run.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-07-07-revise -->
<iframe title="Practice: Testing APIs with Postman" width="100%" height="743" style="border:0;width:100%;height:743px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:8px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
html.fx .card{height:100%}
.top{padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3;display:flex;gap:10px;align-items:center}
.top b{font-size:15px}.top .sp{flex:1}.top small{color:#2a5d94}
.pills{display:flex;gap:6px;flex-wrap:wrap;padding:8px 12px;border-bottom:1px solid #e3eefa}
.pill{border:1px solid #b9d3f0;background:#fff;border-radius:999px;padding:2px 10px;font-size:13px;cursor:pointer;color:#2a5d94}
.pill.on{background:#2a78d6;color:#fff;border-color:#2a78d6}.pill.ok{border-color:#2d9a58;background:#e0f5e9;color:#1c6b3a}.pill.ok.on{background:#2d9a58;color:#fff}
.body{padding:10px 14px;display:flex;flex-direction:column}
html.fx .body{flex:1;min-height:0;overflow:auto}
h3{margin:0 0 4px;font-size:18px}
.story{color:#3d5a78;margin:0 0 6px}
.ask{background:#eaf3ff;border-left:4px solid #2a78d6;padding:6px 10px;border-radius:0 8px 8px 0;margin:4px 0 6px;font-weight:600}
code{background:#eef5fd;border-radius:4px;padding:0 4px;font:13px Consolas,Menlo,monospace}
.ex{font:12.5px/1.5 Consolas,Menlo,monospace;background:#f7fafd;border:1px solid #dbe8f6;border-radius:8px;padding:5px 9px;margin:0 0 6px;white-space:pre-wrap}
.ex b{font:700 11px Calibri,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#2a5d94;display:block}
textarea{display:block;width:100%;flex:none;overflow:auto;font:13px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:6px 8px;resize:none;background:#fff;tab-size:4}
.fx textarea{flex:1 1 auto;min-height:90px}
.go{display:flex;gap:8px;align-items:center;margin-top:6px;flex:none;flex-wrap:wrap}
.go button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:4px 14px;cursor:pointer}
.go button.sec{background:#fff;color:#2a78d6}.go button:disabled{opacity:.5}
.res{flex:none;margin-top:6px;font-size:14px}
html.fx .res{max-height:34%;overflow:auto}
.res .sum{font-weight:700}.res .sum.ok{color:#1c6b3a}.res .sum.no{color:#8a2d2d}
.res table{border-collapse:collapse;width:100%;font:12.5px Consolas,Menlo,monospace;margin-top:3px}
.res td,.res th{border:1px solid #dbe8f6;padding:2px 6px;text-align:left;vertical-align:top;white-space:pre-wrap;word-break:break-word}.res th{background:#eef5fd;font:700 11px Calibri,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:#2a5d94}
.res tr.f td{background:#fdeeee}.res tr.p td{background:#eefaf2}
.sol{flex:none;margin-top:6px;border:1px solid #cfe0f3;border-radius:8px;background:#f7fafd;max-height:300px;overflow:auto}
.sol h5{margin:0;padding:3px 9px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
pre{margin:0;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;white-space:pre;overflow:auto}
.hint{flex:none;margin-top:6px;background:#fff8e6;border-left:4px solid #f2b84b;padding:4px 10px;border-radius:0 8px 8px 0}
.sols .s{margin-bottom:10px}.sols h4{margin:0 0 3px;font-size:14px}
</style></head><body>
<div class=&quot;card&quot; id=&quot;card&quot;><div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><small id=&quot;sc&quot;></small></div>
<div class=&quot;pills&quot; id=&quot;pills&quot;></div><div class=&quot;body&quot; id=&quot;body&quot;></div></div>
<script>
const D={&quot;title&quot;: &quot;Practice: Testing APIs with Postman&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Assert a response&quot;, &quot;story&quot;: &quot;A Postman test checks the status and the fields of a response.&quot;, &quot;ask&quot;: &quot;Write `check(response, expected_status, keys)` returning a list of failure messages: `'status 404, expected 200'` when the status differs and `'missing key: x'` for each key absent from `response['body']`. A passing response returns `[]`.&quot;, &quot;starter&quot;: &quot;def check(response, expected_status, keys):\n    pass&quot;, &quot;solution&quot;: &quot;def check(response, expected_status, keys):\n    out = []\n    if response['status'] != expected_status:\n        out.append(f\&quot;status {response['status']}, expected {expected_status}\&quot;)\n    for k in keys:\n        if k not in response['body']:\n            out.append(f'missing key: {k}')\n    return out&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;check({'status':200,'body':{'id':1,'title':'A'}},200,['id','title'])&quot;, &quot;expect&quot;: []}, {&quot;call&quot;: &quot;check({'status':404,'body':{'detail':'x'}},200,['id'])&quot;, &quot;expect&quot;: [&quot;status 404, expected 200&quot;, &quot;missing key: id&quot;]}], &quot;hint&quot;: &quot;Build the messages in a list and return them.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Build the request&quot;, &quot;story&quot;: &quot;Describe a POST request the way Postman sends it.&quot;, &quot;ask&quot;: &quot;Write `make_request(method, url, body=None)` returning `{'method', 'url', 'headers', 'body'}`; when a body is given, add the header `Content-Type: application/json` and put the body as JSON text (keys sorted).&quot;, &quot;starter&quot;: &quot;import json\n\ndef make_request(method, url, body=None):\n    pass&quot;, &quot;solution&quot;: &quot;import json\n\ndef make_request(method, url, body=None):\n    headers = {}\n    text = None\n    if body is not None:\n        headers['Content-Type'] = 'application/json'\n        text = json.dumps(body, sort_keys=True)\n    return {'method': method, 'url': url, 'headers': headers, 'body': text}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;make_request('POST','/api/books/',{'title':'A'})&quot;, &quot;expect&quot;: {&quot;method&quot;: &quot;POST&quot;, &quot;url&quot;: &quot;/api/books/&quot;, &quot;headers&quot;: {&quot;Content-Type&quot;: &quot;application/json&quot;}, &quot;body&quot;: &quot;{\&quot;title\&quot;: \&quot;A\&quot;}&quot;}}, {&quot;call&quot;: &quot;make_request('GET','/api/books/')['body']&quot;, &quot;expect&quot;: null}], &quot;hint&quot;: &quot;A server cannot parse JSON without the content type.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Extract an id&quot;, &quot;story&quot;: &quot;Chain requests: use the id from the create response in the next URL.&quot;, &quot;ask&quot;: &quot;Write `next_url(response_text)` that parses the JSON response and returns `'/api/books/<id>/'`.&quot;, &quot;starter&quot;: &quot;import json\n\ndef next_url(response_text):\n    pass&quot;, &quot;solution&quot;: &quot;import json\n\ndef next_url(response_text):\n    return f\&quot;/api/books/{json.loads(response_text)['id']}/\&quot;&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;next_url('{\&quot;id\&quot;: 12, \&quot;title\&quot;: \&quot;A\&quot;}')&quot;, &quot;expect&quot;: &quot;/api/books/12/&quot;}], &quot;hint&quot;: &quot;Parse, read the id, build the address.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
const esc=s=>String(s).replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;
let i=0;const N=D.tasks.length,ok={},code={},res={},hint={},showsol={},tries={};
const J=v=>JSON.stringify(v);
let AUTO=false;try{AUTO=!!window.frameElement}catch(e){}
if(!AUTO)document.documentElement.classList.add(&quot;fx&quot;);
function fit(){if(!AUTO)return;try{const f=window.frameElement,h=$(&quot;card&quot;).offsetHeight+18;f.style.height=h+&quot;px&quot;;f.height=h}catch(e){}}
function grow(ta){if(!AUTO)return;ta.style.height=&quot;auto&quot;;ta.style.height=(ta.scrollHeight+2)+&quot;px&quot;}
let py=null;
async function loadPy(){if(py)return py;await new Promise((a,b)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=a;s.onerror=()=>b(new Error(&quot;Could not load Python. Check your internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide();return py}
const raises=f=>{try{f()}catch(e){return e&amp;&amp;e.name||'Error'}return null};
async function runTests(t,src){
 if(t.lang===&quot;js&quot;){const out=[];for(const x of t.tests){let got,err=&quot;&quot;;try{got=new Function(&quot;raises&quot;,src+&quot;\nreturn (&quot;+x.call+&quot;);&quot;)(raises)}catch(e){err=String(e&amp;&amp;e.message||e)}
   out.push({call:x.call,exp:J(x.expect),got:err?&quot;&quot;:J(got===undefined?null:got),err,pass:!err&amp;&amp;J(got===undefined?null:got)===J(x.expect)})}return out}
 const p=await loadPy();if(/\bsqlite3\b/.test(src))await p.loadPackage('sqlite3');p.globals.set(&quot;USER_CODE&quot;,src);p.globals.set(&quot;TESTS&quot;,J(t.tests));
 const r=await p.runPythonAsync(`
import json
def raises(f):
    try:
        f()
    except BaseException as e:
        return type(e).__name__
    return None
def _norm(x):
    if isinstance(x,bool): return x
    if isinstance(x,float) and x.is_integer(): return int(x)
    if isinstance(x,(list,tuple)): return [_norm(i) for i in x]
    if isinstance(x,dict): return {str(k):_norm(v) for k,v in x.items()}
    return x
_ns={'__name__':'__main__','raises':raises}
_out=[]
try:
    exec(compile(USER_CODE,'<your code>','exec'),_ns)
    _fail=''
except BaseException as e:
    _fail=type(e).__name__+': '+str(e)
for t in json.loads(TESTS):
    exp=json.dumps(t['expect'],sort_keys=True)
    if _fail:
        _out.append({'call':t['call'],'exp':exp,'got':'','err':_fail,'pass':False});continue
    try:
        got=json.dumps(_norm(eval(t['call'],_ns)),sort_keys=True,default=repr)
        _out.append({'call':t['call'],'exp':exp,'got':got,'err':'','pass':got==exp})
    except BaseException as e:
        _out.append({'call':t['call'],'exp':exp,'got':'','err':type(e).__name__+': '+str(e),'pass':False})
json.dumps(_out)`);
 return JSON.parse(r)}
async function run(btn){
 const t=D.tasks[i],src=$(&quot;ta&quot;).value;code[i]=src;
 if(!src.trim()){res[i]={empty:1};return render()}
 btn.disabled=true;btn.textContent=&quot;Running...&quot;;
 try{const r=await runTests(t,src);res[i]={r};const all=r.every(x=>x.pass);if(all)ok[i]=true;else tries[i]=(tries[i]||0)+1}
 catch(e){res[i]={err:String(e.message||e)}}
 render()}
function resHtml(k){const r=res[k];if(!r)return&quot;&quot;;
 if(r.empty)return`<div class=&quot;res&quot;><div class=&quot;sum no&quot;>Write your code in the box first, then press Run tests.</div></div>`;
 if(r.err)return`<div class=&quot;res&quot;><div class=&quot;sum no&quot;>${esc(r.err)}</div></div>`;
 const p=r.r.filter(x=>x.pass).length,all=p===r.r.length;
 return`<div class=&quot;res&quot;><div class=&quot;sum ${all?&quot;ok&quot;:&quot;no&quot;}&quot;>${all?&quot;All &quot;+r.r.length+&quot; tests passed. Well done.&quot;:p+&quot; of &quot;+r.r.length+&quot; tests passed. Compare your result with the expected one and fix your code.&quot;}</div><table><tr><th>Test</th><th>Expected</th><th>Your result</th></tr>${r.r.map(x=>`<tr class=&quot;${x.pass?&quot;p&quot;:&quot;f&quot;}&quot;><td>${esc(x.call)}</td><td>${esc(x.exp)}</td><td>${x.err?esc(x.err):esc(x.got)}</td></tr>`).join(&quot;&quot;)}</table></div>`}
function render(){
 const done=Object.keys(ok).length;$(&quot;sc&quot;).textContent=`Solved: ${done}/${N}`;
 $(&quot;pills&quot;).innerHTML=D.tasks.map((t,k)=>`<span class=&quot;pill ${k===i?&quot;on&quot;:&quot;&quot;} ${ok[k]?&quot;ok&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;>${k+1}. ${esc(t.title)}${ok[k]?&quot; ✓&quot;:&quot;&quot;}</span>`).join(&quot;&quot;)+`<span class=&quot;pill ${i===N?&quot;on&quot;:&quot;&quot;}&quot; data-k=&quot;${N}&quot;>Solutions</span>`;
 $(&quot;pills&quot;).querySelectorAll(&quot;.pill&quot;).forEach(p=>p.onclick=()=>{if(i<N&amp;&amp;$(&quot;ta&quot;))code[i]=$(&quot;ta&quot;).value;i=+p.dataset.k;render()});
 const B=$(&quot;body&quot;);
 if(i<N){const t=D.tasks[i];
  B.innerHTML=`<h3>${esc(t.title)}</h3><p class=&quot;story&quot;>${esc(t.story)}</p><div class=&quot;ask&quot;>${esc(t.ask).replace(/\`([^\`]+)\`/g,&quot;<code>$1</code>&quot;)}</div>
  <div class=&quot;ex&quot;><b>Examples</b>${[...new Set(t.tests.filter(x=>!/=>|lambda|__import__|raises\(/.test(x.call)).concat(t.tests))].slice(0,2).map(x=>esc(x.call)+&quot;  ->  &quot;+esc(J(x.expect))).join(&quot;\n&quot;)}</div>
  <textarea id=&quot;ta&quot; spellcheck=&quot;false&quot; rows=&quot;${Math.max(4,Math.max(t.solution.split(&quot;\n&quot;).length,t.starter.split(&quot;\n&quot;).length)+1)}&quot; placeholder=&quot;Write your ${t.lang===&quot;js&quot;?&quot;JavaScript&quot;:&quot;Python&quot;} code here.&quot;></textarea>
  <div class=&quot;go&quot;><button id=&quot;run&quot;>Run tests</button><button class=&quot;sec&quot; id=&quot;hb&quot;>${hint[i]?&quot;Hide hint&quot;:&quot;Hint&quot;}</button><button class=&quot;sec&quot; id=&quot;sb&quot;>${showsol[i]?&quot;Hide solution&quot;:&quot;Show solution&quot;}</button></div>
  ${hint[i]?`<div class=&quot;hint&quot;><b>Hint:</b> ${esc(t.hint)}</div>`:&quot;&quot;}${resHtml(i)}${showsol[i]?`<div class=&quot;sol&quot;><h5>Reference solution</h5><pre>${esc(t.solution)}</pre></div>`:&quot;&quot;}`;
  $(&quot;ta&quot;).value=code[i]!==undefined?code[i]:t.starter;$(&quot;ta&quot;).oninput=()=>{grow($(&quot;ta&quot;));fit()};grow($(&quot;ta&quot;));
  $(&quot;run&quot;).onclick=()=>run($(&quot;run&quot;));$(&quot;hb&quot;).onclick=()=>{code[i]=$(&quot;ta&quot;).value;hint[i]=!hint[i];render()};$(&quot;sb&quot;).onclick=()=>{code[i]=$(&quot;ta&quot;).value;showsol[i]=!showsol[i];render()};
 }else{
  B.innerHTML=`<h3>Solutions</h3><p class=&quot;story&quot;>Try each task yourself first. Come here to check your answer or to see one way of writing it.</p><div class=&quot;sols&quot;>${D.tasks.map((t,k)=>`<div class=&quot;s&quot;><h4>${k+1}. ${esc(t.title)}</h4><div class=&quot;sol&quot;><pre>${esc(t.solution)}</pre></div></div>`).join(&quot;&quot;)}</div>`}
fit();}
render();
window.addEventListener('load',fit);
</script></body></html>
"></iframe>
