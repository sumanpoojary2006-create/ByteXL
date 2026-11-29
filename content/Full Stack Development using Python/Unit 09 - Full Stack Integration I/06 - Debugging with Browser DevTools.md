## When the page just does not work

A full-stack bug can hide in many places. The React component might never send the request. The request might go to the wrong URL, carry the wrong JSON or miss its token. The browser might block it because of CORS. Django might reject it with a 400, refuse it with a 401, or crash with a 500. Or the API might answer correctly and the React code might fail to display the answer. From the user's side, all of these look the same: nothing happens, or the page shows an error.

When a full stack feature does not work, the problem could be in the React code, the request, the network or the server. Browser DevTools let you look at each of those places and see what really happened. Learning to use them turns a long guessing game into a quick, methodical search.

![Each DevTools tab answers a different kind of problem](images/u09-06-debug-where-to-look.png)

> Each DevTools tab answers a different kind of problem

Guessing wastes hours. The browser's developer tools (DevTools) let you see exactly what happened: which requests were sent, with which headers and bodies, what came back, and what errors the JavaScript raised. Combined with the Django terminal, they let you locate any bug to one side of the API in a minute or two.

The examples use the library's API on `http://127.0.0.1:8000/api/`, which requires a token for writing reviews. The terminal commands at the end reproduce requests exactly as DevTools shows them.

## Opening DevTools

In Chrome, Edge and Firefox, press F12, or Ctrl+Shift+I (Cmd+Option+I on a Mac), or right-click the page and choose Inspect. DevTools opens beside or below the page with several tabs. Four of them do most of the work in full-stack debugging:

| Tab | Shows | Use it to answer |
|---|---|---|
| Elements (Inspector in Firefox) | The live HTML and the CSS applied to each element | Is the element there? Which class does it have? Why does it look like that? |
| Console | JavaScript errors, warnings and your `console.log` output | Did the code crash? What value did this variable have? |
| Network | Every request the page made, with status, headers, request body and response | Was the request sent, to where, with what, and what came back? |
| Application (Storage in Firefox) | `localStorage`, `sessionStorage` and cookies | Is the token stored? Is it the one I expect? |

## The Console tab

The Console shows errors in red with the file name and line number; clicking the link jumps to the source. In a React app built with Vite, those links point to your own `.jsx` files, not to the bundled code. Common entries and their meaning:

| Console message | Usually means |
|---|---|
| `Uncaught TypeError: Cannot read properties of undefined (reading 'map')` | The code called `.map` on data that has not arrived yet or has a different shape; check the initial state and the API's response |
| `Each child in a list should have a unique "key" prop` | A `map` in JSX is missing `key` |
| `A component is changing an uncontrolled input to be controlled` | An input's `value` started as `undefined`; initialise state with `""` |
| `Access to XMLHttpRequest ... has been blocked by CORS policy` | The API does not allow the front end's origin |
| `AxiosError: Network Error` | No response reached the JavaScript: server down, wrong address, or CORS |
| `AxiosError: Request failed with status code 400` | The server rejected the data; look at the response body in the Network tab |

`console.log` is still the quickest way to inspect values: `console.log("books", books)` prints an object you can expand. `console.table(rows)` prints an array of objects as a table, which is handy for API data. Remove debugging logs before submitting code.

## The Network tab

Open the Network tab, then perform the action that fails. Every request appears as a row. Filtering by "Fetch/XHR" hides images and scripts and shows only API calls. Each row shows the method, the URL, the status code, the size and the time taken. Clicking a row opens its details:

![A request row shows the method, status, headers and the response body](images/u09-06-network-row-anatomy.png)

> A request row shows the method, status, headers and the response body

| Detail section | Look for |
|---|---|
| Headers | The full URL; the method; the status; request headers such as `Authorization` and `Content-Type`; response headers such as `Access-Control-Allow-Origin` |
| Payload | The JSON body the front end actually sent |
| Preview / Response | The body the server sent back, such as DRF's field errors |
| Timing | Where the time went, for slow requests |

Reading the status column alone often locates the bug:

| What you see | Where the problem is |
|---|---|
| No request at all | Front end: the handler never ran, or ran the wrong code |
| Request shown in red as "CORS error" or "(failed)" | Server configuration (CORS), or the server is not running |
| 400 | The data sent; read the response body for field errors |
| 401 | Missing or invalid token; check the `Authorization` request header |
| 403 | Signed in, but not allowed; a permission rule refused it |
| 404 | Wrong URL: compare the request URL with the API's routes, including the trailing slash |
| 405 | Wrong method for that URL |
| 500 | Django crashed; the traceback is in the terminal running `runserver` |
| 200 or 201, but the page did not update | Front end: the response arrived and the React code did not use it correctly |

## Reproducing a request outside the browser

Right-clicking a request in the Network tab and choosing "Copy as cURL" copies a terminal command that sends exactly the same request. Running it shows the raw response and separates "the API is wrong" from "the front end is wrong". Here are three requests of the kind a review form might send, with their responses. First, the form forgot to attach the token:

```bash norun
curl -s -i -X POST http://127.0.0.1:8000/api/reviews/ -H "Content-Type: application/json" -d '{"book": 2, "rating": 5, "comment": "Timeless."}' | grep -E '^(HTTP|WWW-Authenticate)|^\{'
```

```text
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Token
{"detail":"Authentication credentials were not provided."}
```

The status and the `WWW-Authenticate` header say the API expects a token. In DevTools, the request headers would show no `Authorization` line, which points at the interceptor or the stored token. Next, with a valid token but the rating sent as text from a select box with an unexpected value:

```bash norun
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d '{"username": "meera", "password": "Reading-Room-42"}' | python -c "import sys, json; print(json.load(sys.stdin)['token'])")
curl -s -i -X POST http://127.0.0.1:8000/api/reviews/ -H "Content-Type: application/json" -H "Authorization: Token $TOKEN" -d '{"book": 2, "rating": "five", "comment": "Timeless."}' | grep -E '^HTTP|^\{'
curl -s -i -X POST http://127.0.0.1:8000/api/reviews/ -H "Content-Type: application/json" -H "Authorization: Token $TOKEN" -d '{"book": 2, "rating": 5, "comment": "Timeless."}' | grep -E '^HTTP|^\{'
```

```text
HTTP/1.1 400 Bad Request
{"rating":["A valid integer is required."]}
HTTP/1.1 201 Created
{"id":4,"book":2,"book_title":"Malgudi Days","reviewer":"meera","rating":5,"comment":"Timeless."}
```

The 400 body names the field and the problem, so the fix is in the front end's form, which sent `"five"` where a number was expected. The final request, with correct data, succeeded with 201. Each request also appears in the Django terminal:

```text
"POST /api/reviews/ HTTP/1.1" 401
"POST /api/token/ HTTP/1.1" 200
"POST /api/reviews/ HTTP/1.1" 400
"POST /api/reviews/ HTTP/1.1" 201
```

When the terminal shows the request, the problem is on the server's side of the line or in the data; when it does not show the request at all, the request never left the browser or never reached Django.

## The Application tab and the Elements tab

The Application tab's "Local storage" section, opened for the front end's origin (`http://localhost:5173`), shows every stored key. If a signed-in feature fails, check that the token key is present and that its value is the 40-character token, not `undefined` or `null` stored as text. You can delete the entry here to test the signed-out experience without writing code.

The Elements tab shows the HTML React produced. It answers questions such as "is the error message element rendered at all, or is it there but hidden by CSS?". Selecting an element shows every CSS rule that applies to it, crossed out where overridden, which settles most "why is this not red?" questions. With CSS Modules, the class names you see are the generated ones.

## React Developer Tools

The free React Developer Tools browser extension adds two tabs. "Components" shows the component tree rather than the HTML tree, and, for the selected component, its current props and state, which you can even edit to see the effect. "Profiler" records which components re-rendered and how long they took. When a page shows stale data, the Components tab tells you at once whether the state holds the new data (a rendering problem) or not (a fetching problem).

## A debugging routine

1. Reproduce the bug with DevTools open, Console and Network tabs visible.
2. Read the Console for red errors first; fix crashes before anything else.
3. Find the API request in the Network tab. If there is none, the bug is in the front-end code that should send it.
4. Check the request: URL, method, headers (`Authorization`, `Content-Type`) and payload.
5. Check the response: status and body. 4xx means the request was wrong; 5xx means look at the Django terminal.
6. If the response is right but the page is wrong, inspect the component's state with React Developer Tools or a `console.log`.
7. Change one thing at a time, and repeat.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-09-06-revise -->
<iframe title="Practice: Debugging with Browser DevTools" width="100%" height="635" style="border:0;width:100%;height:635px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Debugging with Browser DevTools&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Find the failed requests&quot;, &quot;story&quot;: &quot;The DevTools Network tab lists every request and its status.&quot;, &quot;ask&quot;: &quot;Write `failed(requests)` returning the `url` of every request whose `status` is 400 or higher.&quot;, &quot;starter&quot;: &quot;function failed(requests) {\n  \n}&quot;, &quot;solution&quot;: &quot;function failed(requests) {\n  return requests.filter(r => r.status >= 400).map(r => r.url);\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;failed([{url:'/a',status:200},{url:'/b',status:404},{url:'/c',status:500}])&quot;, &quot;expect&quot;: [&quot;/b&quot;, &quot;/c&quot;]}], &quot;hint&quot;: &quot;Filter on the status, then collect the urls.&quot;, &quot;lang&quot;: &quot;js&quot;}, {&quot;title&quot;: &quot;Diagnose a status&quot;, &quot;story&quot;: &quot;Each status code points at a different place to look.&quot;, &quot;ask&quot;: &quot;Write `where(status)` returning `'the front end request'` for 400-499 and `'the Django server'` for 500-599, `'nothing'` otherwise.&quot;, &quot;starter&quot;: &quot;function where(status) {\n  \n}&quot;, &quot;solution&quot;: &quot;function where(status) {\n  if (status >= 400 &amp;&amp; status < 500) return 'the front end request';\n  if (status >= 500 &amp;&amp; status < 600) return 'the Django server';\n  return 'nothing';\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;where(404)&quot;, &quot;expect&quot;: &quot;the front end request&quot;}, {&quot;call&quot;: &quot;where(500)&quot;, &quot;expect&quot;: &quot;the Django server&quot;}, {&quot;call&quot;: &quot;where(200)&quot;, &quot;expect&quot;: &quot;nothing&quot;}], &quot;hint&quot;: &quot;4xx means the request was wrong; 5xx means the server failed.&quot;, &quot;lang&quot;: &quot;js&quot;}, {&quot;title&quot;: &quot;Spot a CORS failure&quot;, &quot;story&quot;: &quot;A CORS error shows no status, because the browser hides the response.&quot;, &quot;ask&quot;: &quot;Write `looksLikeCors(entry)` returning `true` when `entry.status` is `0` (or missing) and `entry.error` contains `'CORS'`.&quot;, &quot;starter&quot;: &quot;function looksLikeCors(entry) {\n  \n}&quot;, &quot;solution&quot;: &quot;function looksLikeCors(entry) {\n  return !entry.status &amp;&amp; String(entry.error || '').includes('CORS');\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;looksLikeCors({status:0,error:'blocked by CORS policy'})&quot;, &quot;expect&quot;: true}, {&quot;call&quot;: &quot;looksLikeCors({status:404,error:''})&quot;, &quot;expect&quot;: false}], &quot;hint&quot;: &quot;No status plus the word CORS in the message.&quot;, &quot;lang&quot;: &quot;js&quot;}]};const $=i=>document.getElementById(i);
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
