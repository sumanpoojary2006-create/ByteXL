## When the client is not a browser

A college library's website builds HTML pages on the server. Now the library wants an Android app, a React front end and a kiosk at the entrance that shows which books are available. None of these want HTML. They want the data itself, books, authors, availability, in a form they can display however they like, and they want to send data back: a new review, a renewed loan.

Not every program that talks to your server is a browser. Mobile apps, React front ends and other services all need data in a clean, predictable form rather than as web pages. REST gives a set of conventions for designing that kind of interface, and following them makes an API easy for other developers to use.

![An API sends data that a program can use rather than a page for a person](images/u07-01-html-vs-json-client.png)

> An API sends data that a program can use rather than a page for a person

A web API (Application Programming Interface) is a set of URLs that clients use to read and change an application's data, exchanging data such as JSON instead of HTML pages. Almost every modern web and mobile application is built this way: a back end that exposes an API, and one or more front ends that call it. REST is the most widely used style for designing such APIs over HTTP, and Django REST Framework (DRF) is the standard toolkit for building them with Django.

This reading is about the design principles. The examples are real requests to a small library API, built with DRF and running on Django's development server, made with `curl` so that every request and response is visible.

## Resources and URLs

REST, short for Representational State Transfer, organises an API around resources: the things the application manages. In the library, the resources are books, authors, reviews and loans. Each resource is identified by a URL, and REST conventions give those URLs a predictable shape:

| URL | Identifies |
|---|---|
| `/api/books/` | The collection of all books |
| `/api/books/3/` | One book, the one with ID 3 |
| `/api/authors/2/books/` | The books of author 2 (a nested collection) |

URLs name things, using plural nouns, never actions. `/api/getBooks/`, `/api/books/delete/3/` and `/api/createReview/` are not RESTful, because the action belongs in the HTTP method, not in the URL. That separation is what makes REST APIs predictable: once a developer knows `/api/books/` exists, they can guess how to fetch, create, update and delete books without reading any documentation.

## HTTP methods are the verbs

The method of the request says what to do with the resource. Combining five methods with the two URL shapes gives every basic operation, often called CRUD (create, read, update, delete):

![The HTTP method says what to do and the URL says to what](images/u07-01-crud-verbs-table.png)

> The HTTP method says what to do and the URL says to what

| Method | On the collection `/api/books/` | On one item `/api/books/3/` |
|---|---|---|
| `GET` | List books | Fetch book 3 |
| `POST` | Create a new book | (not used) |
| `PUT` | (not used) | Replace book 3 entirely |
| `PATCH` | (not used) | Change some fields of book 3 |
| `DELETE` | (not used) | Delete book 3 |

Fetching the collection returns a JSON array of objects. The helper `./call.sh` used below is just `curl` with the status code printed after the body:

```bash norun
python manage.py runserver 8000 > /dev/null 2>&1 &
sleep 3
./call.sh http://127.0.0.1:8000/api/books/
./call.sh http://127.0.0.1:8000/api/books/3/
kill %1
```

```text
[{"id":1,"title":"The Guide","author":1,"genre":"FIC","published_year":1958,"copies":1},{"id":2,"title":"Malgudi Days","author":1,"genre":"FIC","published_year":1943,"copies":3},{"id":3,"title":"Wings of Fire","author":2,"genre":"BIO","published_year":1999,"copies":2},{"id":4,"title":"Ignited Minds","author":2,"genre":"BIO","published_year":2002,"copies":0},{"id":5,"title":"India After Gandhi","author":3,"genre":"HIS","published_year":2007,"copies":2}]
-> 200
{"id":3,"title":"Wings of Fire","author":2,"genre":"BIO","published_year":1999,"copies":2}
-> 200
```

Each book is represented as a JSON object. Notice `"author": 2`: the API represents the related author by its ID, and a client wanting the author's name would fetch `/api/authors/2/` or the API could be designed to include it. Choosing these representations is a large part of API design.

Creating, updating and deleting use the same URLs with other methods. The request body carries JSON, and the `Content-Type: application/json` header tells the server how to read it:

```bash norun
python manage.py runserver 8000 > /dev/null 2>&1 &
sleep 3
H='Content-Type: application/json'
echo "== POST a new book"
./call.sh -X POST -H "$H" -d '{"title": "Swami and Friends", "author": 1, "genre": "FIC", "published_year": 1935, "copies": 2}' http://127.0.0.1:8000/api/books/
echo "== PATCH one field"
./call.sh -X PATCH -H "$H" -d '{"copies": 4}' http://127.0.0.1:8000/api/books/6/
echo "== DELETE"
./call.sh -X DELETE http://127.0.0.1:8000/api/books/6/
echo "== GET the deleted book"
./call.sh http://127.0.0.1:8000/api/books/6/
kill %1
```

```text
== POST a new book
{"id":6,"title":"Swami and Friends","author":1,"genre":"FIC","published_year":1935,"copies":2}
-> 201
== PATCH one field
{"id":6,"title":"Swami and Friends","author":1,"genre":"FIC","published_year":1935,"copies":4}
-> 200
== DELETE

-> 204
== GET the deleted book
{"detail":"No Book matches the given query."}
-> 404
```

Read the status codes as much as the bodies. The `POST` returned 201 Created with the new book, including the ID the server assigned. The `PATCH` changed only `copies` and returned the updated book with 200. The `DELETE` returned 204 No Content, meaning success with nothing to send back. Asking for the deleted book now gives 404.

`PUT` and `PATCH` differ in a way that matters. `PUT` replaces the whole resource, so the request must include every required field; omitted fields are treated as missing. `PATCH` changes only the fields sent. Most front ends use `PATCH` for edit forms.

## Status codes tell the client what happened

A client program cannot read an error page the way a person can; it decides what to do from the status code. A well-designed API uses them precisely:

![Each status code tells the client exactly how the request went](images/u07-01-api-status-codes.png)

> Each status code tells the client exactly how the request went

| Code | Meaning | Typical cause |
|---|---|---|
| 200 OK | Success, with a body | `GET`, `PUT`, `PATCH` |
| 201 Created | A new resource was created | `POST` |
| 204 No Content | Success, nothing to return | `DELETE` |
| 400 Bad Request | The data sent is invalid | Missing or wrong fields |
| 401 Unauthorized | Not authenticated | No or invalid credentials |
| 403 Forbidden | Authenticated, but not allowed | Editing someone else's data |
| 404 Not Found | No such resource | Wrong ID |
| 405 Method Not Allowed | The URL does not support this method | `DELETE` on the collection |

A request with invalid data shows how a good API reports errors: a 400 status and a JSON body saying exactly which fields are wrong and why, so a front end can display the messages next to the right inputs.

```bash norun
python manage.py runserver 8000 > /dev/null 2>&1 &
sleep 3
./call.sh -X POST -H 'Content-Type: application/json' -d '{"title": "", "author": 99, "genre": "SCI", "published_year": -5}' http://127.0.0.1:8000/api/books/
./call.sh -X DELETE http://127.0.0.1:8000/api/books/
kill %1
```

```text
{"title":["This field may not be blank."],"author":["Invalid pk \"99\" - object does not exist."],"genre":["\"SCI\" is not a valid choice."],"published_year":["Ensure this value is greater than or equal to 0."]}
-> 400
{"detail":"Method \"DELETE\" not allowed."}
-> 405
```

Every problem was reported at once, field by field. The second request tried to delete the whole collection, which this API does not allow, and got 405 with a short explanation.

## JSON representations and headers

The same resource can be sent in different formats. The client says what it wants with the `Accept` header, and the server says what it sent with `Content-Type`. JSON is the default for almost every API today. DRF also offers a browsable HTML version of the API for people: open `http://127.0.0.1:8000/api/books/` in a browser and you get a page showing the JSON with forms for trying requests, which is very handy while developing.

```bash norun
python manage.py runserver 8000 > /dev/null 2>&1 &
sleep 3
curl -s -i -H 'Accept: application/json' http://127.0.0.1:8000/api/books/1/ | grep -E '^(HTTP|Content-Type|Allow)'
curl -s -H 'Accept: text/html' http://127.0.0.1:8000/api/books/1/ | grep -o '<title>[^<]*' | head -1
kill %1
```

```text
HTTP/1.1 200 OK
Content-Type: application/json
Allow: GET, PUT, PATCH, DELETE, HEAD, OPTIONS
<title>Book Instance – Django REST framework
```

The `Allow` header lists the methods this URL supports, and the HTML version is the browsable API page.

## Statelessness

REST APIs are stateless: every request must carry everything the server needs to understand it, including who the client is. The server keeps no memory of earlier requests from the same client between calls. In practice this means an API client sends credentials, usually a token in an `Authorization` header, with every request, instead of relying on a login session in the way a browser-based Django site does.

![A stateless server treats every request on its own so each one carries its own credentials](images/u07-01-stateless-requests.png)

> A stateless server treats every request on its own so each one carries its own credentials

Statelessness is what lets APIs scale: any of many identical servers can answer any request, because no server holds a particular client's conversation in memory. It also makes APIs easy to test, since every request can be understood on its own.

## A checklist for good API design

| Principle | Example |
|---|---|
| Nouns in URLs, plural, lower case | `/api/books/`, `/api/books/3/reviews/` |
| HTTP methods for actions | `DELETE /api/books/3/`, not `POST /api/deleteBook/` |
| Accurate status codes | 201 after creating, 404 for a missing ID, 400 for bad data |
| Consistent JSON field names | Always `published_year`, never `publishedYear` in one place and `year` in another |
| Helpful error bodies | `{"title": ["This field may not be blank."]}` |
| Filtering and paging with query parameters | `/api/books/?genre=FIC&page=2` |
| Versioning once others depend on it | `/api/v1/books/` |

An API is a contract with every client that uses it. Once an Android app in students' phones expects `published_year`, renaming that field breaks the app until every student updates it. Thinking carefully about resources, URLs and representations before building pays off for the life of the project.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-07-01-revise -->
<iframe title="Practice: REST API Principles" width="100%" height="645" style="border:0;width:100%;height:645px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: REST API Principles&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;The right status code&quot;, &quot;story&quot;: &quot;A REST API answers each action with a meaningful code.&quot;, &quot;ask&quot;: &quot;Write `status_for(action, ok=True)` returning: `201` for a successful `'create'`, `200` for a successful `'read'` or `'update'`, `204` for a successful `'delete'`, and `404` for any failed action on a missing item (`ok=False`).&quot;, &quot;starter&quot;: &quot;def status_for(action, ok=True):\n    pass&quot;, &quot;solution&quot;: &quot;def status_for(action, ok=True):\n    if not ok:\n        return 404\n    return {'create': 201, 'read': 200, 'update': 200, 'delete': 204}[action]&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;status_for('create')&quot;, &quot;expect&quot;: 201}, {&quot;call&quot;: &quot;status_for('delete')&quot;, &quot;expect&quot;: 204}, {&quot;call&quot;: &quot;status_for('read')&quot;, &quot;expect&quot;: 200}, {&quot;call&quot;: &quot;status_for('update',ok=False)&quot;, &quot;expect&quot;: 404}], &quot;hint&quot;: &quot;Look the successful codes up in a dictionary.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;RESTful URLs&quot;, &quot;story&quot;: &quot;A REST address names the thing, not the action: `/books/` for the collection, `/books/7/` for one book.&quot;, &quot;ask&quot;: &quot;Write `book_url(book_id=None)` returning `'/api/books/'` for the collection and `'/api/books/7/'` for a given id.&quot;, &quot;starter&quot;: &quot;def book_url(book_id=None):\n    pass&quot;, &quot;solution&quot;: &quot;def book_url(book_id=None):\n    return '/api/books/' if book_id is None else f'/api/books/{book_id}/'&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;book_url()&quot;, &quot;expect&quot;: &quot;/api/books/&quot;}, {&quot;call&quot;: &quot;book_url(7)&quot;, &quot;expect&quot;: &quot;/api/books/7/&quot;}], &quot;hint&quot;: &quot;The id comes after the collection name.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;PUT or PATCH&quot;, &quot;story&quot;: &quot;PUT replaces a whole record; PATCH changes only the fields sent.&quot;, &quot;ask&quot;: &quot;Write `apply_update(record, changes, method)`: for `'PUT'` return `changes`; for `'PATCH'` return a new dictionary of `record` updated with `changes`.&quot;, &quot;starter&quot;: &quot;def apply_update(record, changes, method):\n    pass&quot;, &quot;solution&quot;: &quot;def apply_update(record, changes, method):\n    if method == 'PUT':\n        return dict(changes)\n    return {**record, **changes}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;apply_update({'t':'A','y':1},{'y':2},'PATCH')&quot;, &quot;expect&quot;: {&quot;t&quot;: &quot;A&quot;, &quot;y&quot;: 2}}, {&quot;call&quot;: &quot;apply_update({'t':'A','y':1},{'t':'B'},'PUT')&quot;, &quot;expect&quot;: {&quot;t&quot;: &quot;B&quot;}}], &quot;hint&quot;: &quot;PATCH merges, PUT replaces.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
