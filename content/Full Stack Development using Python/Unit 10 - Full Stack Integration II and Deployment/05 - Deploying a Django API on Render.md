## From runserver to a real server

`python manage.py runserver` is built for development: it handles one request at a time, reloads when files change, and prints a warning that it must not be used in production. A deployed API needs a production web server that runs several worker processes, survives errors and serves static files efficiently. It also needs a machine on the internet, a public HTTPS address, environment variables for its secrets, and a database that persists.

Running your API with the development server is fine on your own machine, but a live site needs a production-grade server. Deploying means preparing the project, choosing the right start command and setting its configuration on the host. By the end, your Django API will be running at a public address.

![gunicorn runs the app with several workers and is made for production](images/u10-05-runserver-vs-gunicorn.png)

> gunicorn runs the app with several workers and is made for production

Render is a hosting platform that provides all of these with little configuration, and it has a free tier suitable for student projects. It connects to a GitHub repository, builds the project by running commands you specify, starts it with a start command, and redeploys automatically whenever you push to the chosen branch. The same steps, with small differences in the interface, apply to similar platforms such as Railway, Fly.io and PythonAnywhere.

The examples prepare the library API for Render. The project already reads `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` and `DATABASE_URL` from environment variables. Every command output shown was produced by running the production set-up locally; the Render interface itself is described in words, since its screens change from time to time.

## gunicorn: the production web server

Django applications are run in production by a WSGI server, a program that receives HTTP requests and passes them to Django through the standard WSGI interface. Every project already has the entry point it needs: `library/wsgi.py` defines an object called `application`. gunicorn ("green unicorn") is the most common WSGI server for Django on Linux servers.

```text
pip install gunicorn
```

gunicorn is started with the module path of the `application` object. On the server it will be the start command; it can be tried locally with production-style settings (gunicorn runs on Linux and macOS; on Windows, try it inside WSL or simply trust the server to run it):

```bash norun
export DJANGO_SECRET_KEY="local-test-key-0123456789-abcdefghijklmnopqrstuvwxyz-ABCDE" DJANGO_ALLOWED_HOSTS="127.0.0.1"
python manage.py migrate > /dev/null
gunicorn library.wsgi --workers 2 --bind 127.0.0.1:8001 > gunicorn.log 2>&1 &
sleep 3
grep -E 'Starting|Listening|worker' gunicorn.log | sed -E 's/^\[[^]]*\] \[[0-9]+\] //; s/ \([0-9]+\)$//; s/pid: [0-9]+/pid: N/'
curl -s -o /dev/null -w "GET /api/books/ -> %{http_code}\n" http://127.0.0.1:8001/api/books/
curl -s -o /dev/null -w "GET /static/rest_framework/css/default.css -> %{http_code}\n" http://127.0.0.1:8001/static/rest_framework/css/default.css
kill %1
```

```text
[INFO] Starting gunicorn 27.0.1
[INFO] Listening at: http://127.0.0.1:8001
[INFO] Using worker: sync
[INFO] Booting worker with pid: N
[INFO] Booting worker with pid: N
GET /api/books/ -> 200
GET /static/rest_framework/css/default.css -> 404
```

Timestamps and process numbers have been trimmed from gunicorn's log lines. gunicorn started two worker processes, each able to handle requests, and the API answered. The second request shows a problem: with `DEBUG` off, Django does not serve static files, so the CSS of the browsable API and the admin is missing.

## WhiteNoise: serving static files

WhiteNoise is a small package that lets the Django application serve its own static files efficiently in production, with compression and long-lived caching headers, so no separate file server is needed. It needs three settings: a middleware placed right after `SecurityMiddleware`, a `STATIC_ROOT` folder where `collectstatic` gathers the files, and optionally a storage backend that compresses them.

![WhiteNoise answers requests for static files before Django sees them](images/u10-05-whitenoise-serves-static.png)

> WhiteNoise answers requests for static files before Django sees them

```text
pip install whitenoise
```


```bash norun
grep -n -A1 '"django.middleware.security.SecurityMiddleware"' library/settings.py
sed -n '/^STATIC_ROOT/,/^}/p' library/settings.py
```

```text
48:    "django.middleware.security.SecurityMiddleware",
49-    "whitenoise.middleware.WhiteNoiseMiddleware",
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
```

`CompressedManifestStaticFilesStorage` stores each file under a name that includes a hash of its contents, so browsers can cache files indefinitely and still fetch new versions after a change. It requires `collectstatic` to run before the app starts, which the build step will do.

```bash norun
export DJANGO_SECRET_KEY="local-test-key-0123456789-abcdefghijklmnopqrstuvwxyz-ABCDE" DJANGO_ALLOWED_HOSTS="127.0.0.1"
python manage.py collectstatic --noinput 2>&1 | tail -1 | sed "s|$PWD/||"
gunicorn library.wsgi --workers 2 --bind 127.0.0.1:8001 > /dev/null 2>&1 &
sleep 3
curl -s -o /dev/null -w "GET /static/rest_framework/css/default.css -> %{http_code}\n" http://127.0.0.1:8001/static/rest_framework/css/default.css
curl -s -o /dev/null -w "GET /api/books/ -> %{http_code}\n" http://127.0.0.1:8001/api/books/
kill %1
```

```text
157 static files copied to 'staticfiles', 453 post-processed.
GET /static/rest_framework/css/default.css -> 200
GET /api/books/ -> 200
```

Static files now load with `DEBUG` off. The number of files includes those of the admin and Django REST Framework.

## The build script and requirements

Render needs two commands. The build command runs once per deployment, after pulling the code: it installs packages, collects static files and applies migrations. The start command runs gunicorn. Keeping the build steps in a script in the repository makes them easy to read and change:

```bash norun
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
```

`set -o errexit` stops the script, and the deployment, at the first failing command, so a failed migration never leads to a half-updated site. The script must be executable, which Git records: `git update-index --chmod=+x build.sh` marks it so on Windows, `chmod +x build.sh` on macOS and Linux.

`requirements.txt` must list everything the server needs. After installing the production packages, regenerate it:

```text
pip freeze > requirements.txt
```

It should now include, among others, `Django`, `djangorestframework`, `django-cors-headers`, `gunicorn`, `whitenoise`, `dj-database-url` and `psycopg`. A missing package is the most common cause of a failed first deployment: it works on your laptop, where the package happens to be installed, and fails on the server with `ModuleNotFoundError`.

Running the build script locally is a good final check that it works from start to finish. Here the database is already up to date and the static files already collected, so there is little to do:

```bash norun
export DJANGO_SECRET_KEY="local-test-key-0123456789-abcdefghijklmnopqrstuvwxyz-ABCDE"
pip freeze | grep -i -E '^(django|djangorestframework|django-cors-headers|gunicorn|whitenoise|dj-database-url|psycopg)==' > requirements.txt
chmod +x build.sh
./build.sh > build.log 2>&1; echo "exit code: $?"
grep -E 'static files|Apply all|Running migrations|No migrations' build.log | sed "s|$PWD/||"
```

```text
exit code: 0
0 static files copied to 'staticfiles', 157 unmodified, 408 post-processed.
  Apply all migrations: admin, auth, catalogue, contenttypes, sessions
Running migrations:
  No migrations to apply.
```

## Creating the services on Render

With the code pushed to GitHub, the deployment itself takes place in Render's dashboard:

![Render runs the build command once and then the start command](images/u10-05-render-build-start.png)

> Render runs the build command once and then the start command

1. Create a PostgreSQL database (New, then Postgres). Choose a name, a region close to your users (for India, Singapore is the nearest at the time of writing) and the free plan. When it is ready, copy its "Internal Database URL".
2. Create a Web Service (New, then Web Service) and connect it to the GitHub repository. If the Django project is in a subfolder such as `backend`, set Root Directory to `backend`.
3. Set Runtime to Python, Build Command to `./build.sh` and Start Command to `gunicorn library.wsgi`, using your own project's package name in place of `library`.
4. Under Environment, add the variables:

| Variable | Value |
|---|---|
| `DATABASE_URL` | The database's internal URL from step 1 |
| `DJANGO_SECRET_KEY` | A new random key (Render can generate one) |
| `DJANGO_ALLOWED_HOSTS` | The service's address, such as `library-api.onrender.com` |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://library-api.onrender.com` |
| `CORS_ALLOWED_ORIGINS` (if your settings read it) | The deployed front end's address |
| `PYTHON_VERSION` | The version you developed with, such as `3.13.1` |

5. Create the service. Render shows the build log as it runs your build script, then starts gunicorn. When the log shows gunicorn listening and the status says Live, open `https://<your-service>.onrender.com/api/books/`.

Every later `git push` to the branch triggers a new build and deployment automatically. The free plan stops the service after a period without traffic, so the first request after a pause can take several seconds while it starts again.

## After the first deployment

Create an admin account on the server from Render's Shell tab with `python manage.py createsuperuser`. Watch the Logs tab while you try the API: each request appears there, and if something returns 500, the Python traceback is there too, since `DEBUG` is off and the browser shows only a generic error.

| Symptom | Likely cause |
|---|---|
| Build fails with `ModuleNotFoundError` | Package missing from `requirements.txt` |
| Build fails at `./build.sh: Permission denied` | Script not marked executable in Git |
| `400 Bad Request` on every page | The service's domain is missing from `ALLOWED_HOSTS` |
| Admin and browsable API unstyled | WhiteNoise middleware or `collectstatic` missing |
| `KeyError: 'DJANGO_SECRET_KEY'` in the log | Environment variable not set on the service |
| Data disappears after each deploy | Still using SQLite; `DATABASE_URL` not set |
| Front end gets CORS errors | Deployed front-end address missing from the CORS settings |

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-10-05-revise -->
<iframe title="Practice: Deploying a Django API on Render" width="100%" height="615" style="border:0;width:100%;height:615px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Deploying a Django API on Render&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;The start command&quot;, &quot;story&quot;: &quot;Render starts a Django API with gunicorn.&quot;, &quot;ask&quot;: &quot;Write `start_command(project)` returning `'gunicorn <project>.wsgi:application --bind 0.0.0.0:$PORT'`.&quot;, &quot;starter&quot;: &quot;def start_command(project):\n    pass&quot;, &quot;solution&quot;: &quot;def start_command(project):\n    return f'gunicorn {project}.wsgi:application --bind 0.0.0.0:$PORT'&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;start_command('library')&quot;, &quot;expect&quot;: &quot;gunicorn library.wsgi:application --bind 0.0.0.0:$PORT&quot;}], &quot;hint&quot;: &quot;The WSGI path is `<project>.wsgi:application`.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Build steps in order&quot;, &quot;story&quot;: &quot;A build script must install, collect static files and migrate, in that order.&quot;, &quot;ask&quot;: &quot;Write `build_script_ok(lines)` returning `True` only when the lines contain `pip install`, `collectstatic` and `migrate`, appearing in that order.&quot;, &quot;starter&quot;: &quot;def build_script_ok(lines):\n    pass&quot;, &quot;solution&quot;: &quot;def build_script_ok(lines):\n    want = ['pip install', 'collectstatic', 'migrate']\n    pos = [next((i for i, l in enumerate(lines) if w in l), None) for w in want]\n    return None not in pos and pos == sorted(pos)&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;build_script_ok(['pip install -r requirements.txt','python manage.py collectstatic --noinput','python manage.py migrate'])&quot;, &quot;expect&quot;: true}, {&quot;call&quot;: &quot;build_script_ok(['python manage.py migrate','pip install -r requirements.txt'])&quot;, &quot;expect&quot;: false}], &quot;hint&quot;: &quot;Find where each step appears, then compare the positions.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Missing requirements&quot;, &quot;story&quot;: &quot;Deployment fails when an imported package is not in `requirements.txt`.&quot;, &quot;ask&quot;: &quot;Write `missing(requirements, used)` returning the sorted packages in `used` that are not listed in `requirements` (ignore case).&quot;, &quot;starter&quot;: &quot;def missing(requirements, used):\n    pass&quot;, &quot;solution&quot;: &quot;def missing(requirements, used):\n    have = {r.lower() for r in requirements}\n    return sorted(u for u in used if u.lower() not in have)&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;missing(['Django','gunicorn'],['django','whitenoise','gunicorn'])&quot;, &quot;expect&quot;: [&quot;whitenoise&quot;]}, {&quot;call&quot;: &quot;missing([],[])&quot;, &quot;expect&quot;: []}], &quot;hint&quot;: &quot;Compare lowercase names.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
