## Why the database has to change

SQLite has served the library project well: the whole database is one file, there is nothing to install, and tests run fast. Deployed on the internet, those same properties become weaknesses.

SQLite is ideal for development, but a site with real traffic needs a database server that handles many users at once. Moving a Django project to PostgreSQL is mostly a matter of configuration, but it brings a few differences you should know about. This is the database that most production Django sites actually use.

![A database server serves many users at once where a single file cannot](images/u10-04-sqlite-vs-postgres.png)

> A database server serves many users at once where a single file cannot

Hosting platforms such as Render run web applications on servers whose disk is temporary. Every time the app is redeployed or restarted, the server's files are recreated from the code in Git, so a `db.sqlite3` file on that disk would be wiped, along with every book, user and review, on each deployment. SQLite also lets only one write happen at a time, which becomes a bottleneck when many users post at once, and it cannot be shared by two copies of the application running side by side for extra capacity.

Production Django sites therefore use a database server, most often PostgreSQL. A database server is a separate program, usually on its own machine with its own persistent storage and backups, that many application processes can connect to over the network. PostgreSQL is free, open source, extremely reliable, and the database Django's developers recommend; every major hosting platform offers it as a managed service.

| | SQLite | PostgreSQL |
|---|---|---|
| Where the data lives | A file next to the code | A database server with persistent storage |
| Survives redeploys on platforms with temporary disks | No | Yes |
| Many simultaneous writers | One at a time | Designed for it |
| Several app servers sharing one database | No | Yes |
| Setup | None | A server, a database, a user and a password |
| Typical use | Development, tests, small single-user tools | Production websites |

Because Django code talks to the database through the ORM, switching databases does not change models, views or serializers. Only the `DATABASES` setting and one driver package change.

The examples move the library project to PostgreSQL 16 running on the local machine, which behaves exactly as a hosted PostgreSQL service does. Every output shown came from running the commands.

## Creating a database and a user

A PostgreSQL server holds many databases and many users (called roles). Each project gets its own database and its own user, with a password, so that one project cannot read another's data. On a hosting platform, creating a PostgreSQL instance does this for you and shows the connection details. On your own computer, after installing PostgreSQL, the same is done with `psql`, PostgreSQL's command-line client:

```bash norun
psql -h 127.0.0.1 -U postgres -c "CREATE ROLE library_user WITH LOGIN PASSWORD 'Shelf-Rack-2026';"
psql -h 127.0.0.1 -U postgres -c "CREATE DATABASE library_db OWNER library_user;"
psql -h 127.0.0.1 -U postgres -c "\l library_db" | head -4
```

```text
CREATE ROLE
CREATE DATABASE
                                                    List of databases
    Name    |    Owner     | Encoding | Locale Provider | Collate |  Ctype  | ICU Locale | ICU Rules | Access privileges 
------------+--------------+----------+-----------------+---------+---------+------------+-----------+-------------------
 library_db | library_user | UTF8     | libc            | C.UTF-8 | C.UTF-8 |            |           | 
```

`CREATE ROLE ... WITH LOGIN PASSWORD` creates a user who can connect, and `CREATE DATABASE ... OWNER` creates an empty database belonging to that user. `\l` lists databases.

## Connection details as one URL

A database connection needs five pieces of information: host, port, database name, user and password. Hosting platforms provide them as a single database URL, and Django projects conventionally read it from an environment variable called `DATABASE_URL`:

![One connection URL packs the user, password, host, port and database name](images/u10-04-database-url-parts.png)

> One connection URL packs the user, password, host, port and database name

```text
postgresql://library_user:Shelf-Rack-2026@127.0.0.1:5432/library_db
```

The parts read as scheme, user, password, host, port and database. The `dj-database-url` package converts such a URL into the dictionary Django's `DATABASES` setting expects, and `psycopg` is the driver Django uses to talk to PostgreSQL:

```text
pip install "psycopg[binary]" dj-database-url
```

```bash norun
python -c "
import dj_database_url
cfg = dj_database_url.parse('postgresql://library_user:Shelf-Rack-2026@127.0.0.1:5432/library_db')
for key in ['ENGINE', 'NAME', 'USER', 'HOST', 'PORT']:
    print(f'{key:<7}', cfg[key])
"
```

```text
ENGINE  django.db.backends.postgresql
NAME    library_db
USER    library_user
HOST    127.0.0.1
PORT    5432
```

## Changing the DATABASES setting

The setting reads `DATABASE_URL` when it is present, and falls back to SQLite when it is not. Developers who have not installed PostgreSQL can keep working with SQLite, while the server, which always sets `DATABASE_URL`, uses PostgreSQL:

```bash norun
grep -n "dj_database_url" library/settings.py | head -1
sed -n '/^DATABASES/,/^}/p' library/settings.py
```

```text
15:import dj_database_url
DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
    )
}
```

`dj_database_url.config()` reads `DATABASE_URL` from the environment and uses `default` if it is missing. `conn_max_age=600` keeps database connections open for up to ten minutes and reuses them, instead of opening a new connection for every request, which noticeably speeds up a deployed site.

Django can report which database it is connected to. Without the variable, it is SQLite; with it, PostgreSQL:

```bash norun
python -c "import django, os; os.environ['DJANGO_SETTINGS_MODULE']='library.settings'; django.setup(); from django.db import connection; print(connection.vendor, connection.settings_dict['NAME'])" | sed "s|$PWD/||"
export DATABASE_URL="postgresql://library_user:Shelf-Rack-2026@127.0.0.1:5432/library_db"
python -c "import django, os; os.environ['DJANGO_SETTINGS_MODULE']='library.settings'; django.setup(); from django.db import connection; print(connection.vendor, connection.settings_dict['NAME'])"
```

```text
sqlite db.sqlite3
postgresql library_db
```

## Creating the tables in PostgreSQL

A new database is empty. The same migrations that built the SQLite tables build the PostgreSQL ones:

```bash norun
export DATABASE_URL="postgresql://library_user:Shelf-Rack-2026@127.0.0.1:5432/library_db"
python manage.py migrate > migrate.log && grep -c "OK" migrate.log | sed 's/$/ migrations applied/'
python manage.py shell -c "
from catalogue.models import Author, Book
n = Author.objects.create(name='R. K. Narayan', city='Mysuru')
Book.objects.create(title='The Guide', author=n, published_year=1958)
Book.objects.create(title='Malgudi Days', author=n, published_year=1943, copies=3)
print(Book.objects.count(), 'books saved')
" 2>/dev/null | tail -1
psql "postgresql://library_user:Shelf-Rack-2026@127.0.0.1:5432/library_db" -c "SELECT id, title, published_year FROM catalogue_book ORDER BY id;"
```

```text
19 migrations applied
2 books saved
 id |    title     | published_year 
----+--------------+----------------
  1 | The Guide    |           1958
  2 | Malgudi Days |           1943
(2 rows)
```

The books created through Django's ORM are visible to `psql`, in a real PostgreSQL table named `catalogue_book`. Nothing in the models, views or serializers changed; the ORM generated PostgreSQL's SQL instead of SQLite's.

The data in the development SQLite file does not move to PostgreSQL by itself. For a new deployment that is usually fine: create a superuser on the server and enter real data there. When existing data must be carried over, `python manage.py dumpdata` exports it as JSON and `python manage.py loaddata` imports it into the new database.

## Differences you may notice

Code that worked on SQLite occasionally behaves differently on PostgreSQL, because PostgreSQL is stricter:

| Behaviour | SQLite | PostgreSQL |
|---|---|---|
| `max_length` on text fields | Not enforced | Enforced: too-long values raise an error |
| Text comparison with `filter(name="narayan")` | Case-sensitive for most text | Case-sensitive; use `iexact` or `icontains` for case-insensitive matching |
| Order of rows without `order_by` | Usually insertion order | Not guaranteed; always use `order_by` (or `Meta.ordering`) when order matters |
| Several processes writing at once | One at a time | Handled concurrently |

The safest way to avoid surprises is to run against PostgreSQL before deploying, either locally or on a staging copy of the site, and to keep automated tests that run against PostgreSQL in your continuous integration.

## Keeping the password secret

The database URL contains the password, so it is a secret, handled exactly like `SECRET_KEY`: set as an environment variable on the hosting platform, kept in the untracked `.env` file during development if you use PostgreSQL locally, and never committed to Git. Hosting platforms show the URL on the database's page and let you copy it into the web service's environment variables, or link the two so it is filled in automatically.

| Package or setting | Role |
|---|---|
| `psycopg[binary]` | The PostgreSQL driver Django uses |
| `dj-database-url` | Turns `DATABASE_URL` into Django's `DATABASES` dictionary |
| `DATABASE_URL` | The connection details, set by the platform in production |
| `conn_max_age` | Reuses connections between requests |

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-10-04-revise -->
<iframe title="Practice: PostgreSQL for Production" width="100%" height="654" style="border:0;width:100%;height:654px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: PostgreSQL for Production&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Read a database URL&quot;, &quot;story&quot;: &quot;Render gives the database as `postgres://user:password@host:5432/name`.&quot;, &quot;ask&quot;: &quot;Write `parse_db_url(url)` returning `{'user','password','host','port','name'}` (port as an int) using `urllib.parse`.&quot;, &quot;starter&quot;: &quot;from urllib.parse import urlparse\n\ndef parse_db_url(url):\n    pass&quot;, &quot;solution&quot;: &quot;from urllib.parse import urlparse\n\ndef parse_db_url(url):\n    u = urlparse(url)\n    return {'user': u.username, 'password': u.password, 'host': u.hostname, 'port': u.port, 'name': u.path.lstrip('/')}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;parse_db_url('postgres://app:s3cret@db.example.com:5432/library')&quot;, &quot;expect&quot;: {&quot;user&quot;: &quot;app&quot;, &quot;password&quot;: &quot;s3cret&quot;, &quot;host&quot;: &quot;db.example.com&quot;, &quot;port&quot;: 5432, &quot;name&quot;: &quot;library&quot;}}], &quot;hint&quot;: &quot;`urlparse` understands the pieces of this URL.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Choose the engine&quot;, &quot;story&quot;: &quot;Development uses SQLite; production uses PostgreSQL.&quot;, &quot;ask&quot;: &quot;Write `engine(url)` returning `'sqlite'` for URLs starting `sqlite:` and `'postgresql'` for `postgres://` or `postgresql://`; otherwise raise `ValueError`.&quot;, &quot;starter&quot;: &quot;def engine(url):\n    pass&quot;, &quot;solution&quot;: &quot;def engine(url):\n    if url.startswith('sqlite:'):\n        return 'sqlite'\n    if url.startswith(('postgres://', 'postgresql://')):\n        return 'postgresql'\n    raise ValueError('unsupported database')&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;engine('sqlite:///db.sqlite3')&quot;, &quot;expect&quot;: &quot;sqlite&quot;}, {&quot;call&quot;: &quot;engine('postgres://u:p@h/db')&quot;, &quot;expect&quot;: &quot;postgresql&quot;}, {&quot;call&quot;: &quot;raises(lambda: engine('mysql://x'))&quot;, &quot;expect&quot;: &quot;ValueError&quot;}], &quot;hint&quot;: &quot;`startswith` accepts a tuple of choices.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Do not rely on row order&quot;, &quot;story&quot;: &quot;SQLite often returns rows in insertion order; PostgreSQL does not promise any order.&quot;, &quot;ask&quot;: &quot;Write `stable_list(rows)` returning the rows sorted by `id`, so the result is the same on every database.&quot;, &quot;starter&quot;: &quot;def stable_list(rows):\n    pass&quot;, &quot;solution&quot;: &quot;def stable_list(rows):\n    return sorted(rows, key=lambda r: r['id'])&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;stable_list([{'id':3},{'id':1},{'id':2}])&quot;, &quot;expect&quot;: [{&quot;id&quot;: 1}, {&quot;id&quot;: 2}, {&quot;id&quot;: 3}]}], &quot;hint&quot;: &quot;Always ask for the order you need.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
