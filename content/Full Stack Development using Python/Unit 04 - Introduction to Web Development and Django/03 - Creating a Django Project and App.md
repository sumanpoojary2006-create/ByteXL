## From an empty folder to a running site

Every Django website starts the same way: a handful of commands create a folder structure, a settings file and a development server you can open in a browser. Knowing what each generated file is for makes the rest of Django much less mysterious, because every later step (adding pages, models, an admin, an API) means editing one of these files or adding to them.

Django does a lot for you, but it needs a particular structure to work with: a project, one or more apps and a settings file. Creating these correctly at the start, and understanding what each generated file is for, saves confusion later. By the end you will have a site running on your own machine and know what every piece is doing.

![The first five commands take you from an empty folder to a running site](images/u04-03-setup-steps.png)

> The first five commands take you from an empty folder to a running site

The example here sets up the website for a college library: a project called `library` with one app called `catalogue` for browsing books.

## Install Django in a virtual environment

Django is a third-party package, so it is installed with pip into the project's own virtual environment. On Windows, activate with `.venv\Scripts\activate` instead of the `source` line.

```bash norun
mkdir library-site && cd library-site
python -m venv .venv
source .venv/bin/activate
pip install --quiet django
python -m django --version
```

```text
6.1.3
```

The version printed is the newest release at the time of writing. Any Django release from 5.2 onwards behaves the same for everything shown here.

## startproject: creating the project

Installing Django gives you a command-line tool called `django-admin`. Its `startproject` command creates a new project. The full stop at the end of the command is important: it tells Django to create the project in the current folder rather than inside an extra folder of the same name.

![startproject creates manage.py and a configuration folder with settings and URLs](images/u04-03-startproject-tree.png)

> startproject creates manage.py and a configuration folder with settings and URLs

```bash norun
cd library-site
source .venv/bin/activate
django-admin startproject library .
tree .
```

```text
./
├── library/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── manage.py
```

Two things were created: a file called `manage.py` and a folder called `library`, which is a Python package (it has an `__init__.py`) holding the project's configuration. The `.venv` folder is not shown in the listing.

| File | Purpose |
|---|---|
| `manage.py` | The command-line tool for this particular project. Every Django command (`runserver`, `startapp`, `migrate`, `createsuperuser`) is run through it. |
| `library/__init__.py` | Marks `library` as a Python package. Empty. |
| `library/settings.py` | All configuration: installed apps, database, templates, time zone, security settings. |
| `library/urls.py` | The root URL configuration: the top-level list that maps URL paths to views. |
| `library/wsgi.py`, `library/asgi.py` | Entry points that production web servers use to run the project. You rarely edit them. |

Leaving out the full stop is a common slip that produces `library/library/settings.py` and `library/manage.py`, an extra level of folders that makes every later path confusing. If it happens, delete the outer folder and run the command again.

Project names must be valid Python identifiers: `library` and `campus_library` work, but `library-site` and `my library` do not, because the name becomes a package that Python must be able to import.

## runserver: the development server

`manage.py runserver` starts a small web server built into Django for use while developing. It is not meant for real traffic, but it is perfect for building and testing: it reloads automatically whenever you save a Python file.

```bash norun
cd library-site
source .venv/bin/activate
timeout 4 python manage.py runserver 8000 2>&1 | grep -v -E '^(November|December|January) ' || true
```

```text
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).

You have 18 unapplied migration(s). Your project may not work properly until you apply the migrations for app(s): admin, auth, contenttypes, sessions.
Run 'python manage.py migrate' to apply them.
Django version 6.1.3, using settings 'library.settings'
Starting WSGI development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.1/howto/deployment/
```

The date line that Django prints first has been left out. The closing warning is Django reminding you that this server is for development only; real deployments use a production server such as gunicorn. Open `http://127.0.0.1:8000/` in a browser and you see Django's welcome page with a rocket and the message that the install worked. The server keeps running until you press Ctrl+C in the terminal.

The warning about unapplied migrations is normal for a brand-new project. Django's built-in apps (users, sessions, the admin) need database tables, and `python manage.py migrate` creates them. Running it now creates a SQLite database file, `db.sqlite3`, in the project folder:

```bash norun
cd library-site
source .venv/bin/activate
python manage.py migrate > migrate.log
head -6 migrate.log
echo ...
rm migrate.log
ls
```

```text
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
...
db.sqlite3
library
manage.py
```

SQLite stores the whole database in that single file, which needs no separate database server. That is why it is Django's default for development.

If port 8000 is already in use, perhaps by another project's server still running in a forgotten terminal, start this one on another port with `python manage.py runserver 8080`.

## startapp: creating an app

A project is the whole site; apps are its parts. Create the catalogue app with `startapp`, run through `manage.py`:

![An app is only used once its name is listed in INSTALLED_APPS](images/u04-03-register-the-app.png)

> An app is only used once its name is listed in INSTALLED_APPS

```bash norun
cd library-site
source .venv/bin/activate
python manage.py startapp catalogue
tree catalogue
```

```text
catalogue/
├── __init__.py
├── admin.py
├── apps.py
├── migrations/
│   └── __init__.py
├── models.py
├── tests.py
└── views.py
```

| File | Purpose |
|---|---|
| `models.py` | The app's data models (database tables) |
| `views.py` | The functions that handle requests |
| `admin.py` | Registers models with the admin site |
| `apps.py` | The app's configuration class |
| `tests.py` | Automated tests for the app |
| `migrations/` | Files that record changes to the app's models, used to update the database |

Notice what is not there: no `urls.py` and no `templates` folder. Django leaves them out because not every app needs them, but most do, and you create them yourself when you add pages.

### Registering the app in settings

Creating an app does not make the project aware of it. Every app must be listed in `INSTALLED_APPS` in `settings.py`; until it is, Django will not find its models or templates. Open `library/settings.py` and add the app's name at the end of the list:

```bash norun
cd library-site
sed -n '/^INSTALLED_APPS/,/^]/p' library/settings.py
```

```text
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "catalogue",
]
```

The first six entries are Django's own apps, which every new project includes. Forgetting to add your own app here is one of the most common causes of "template does not exist" and "no such table" errors early on.

## A tour of settings.py

`settings.py` is an ordinary Python module full of capitalised variables. A few of them matter from day one:

```bash norun
cd library-site
grep -n -E '^(DEBUG|ALLOWED_HOSTS|ROOT_URLCONF|LANGUAGE_CODE|TIME_ZONE|USE_TZ|STATIC_URL)' library/settings.py
grep -n -A3 '^DATABASES' library/settings.py
```

```text
26:DEBUG = True
28:ALLOWED_HOSTS = []
53:ROOT_URLCONF = "library.urls"
106:LANGUAGE_CODE = "en-us"
108:TIME_ZONE = "UTC"
112:USE_TZ = True
118:STATIC_URL = "static/"
76:DATABASES = {
77-    "default": {
78-        "ENGINE": "django.db.backends.sqlite3",
79-        "NAME": BASE_DIR / "db.sqlite3",
```

| Setting | Meaning |
|---|---|
| `DEBUG` | `True` shows detailed error pages with code and variable values. Essential in development, and a security risk in production, where it must be `False`. |
| `ALLOWED_HOSTS` | The domain names this site may be served under. Empty is allowed only while `DEBUG` is `True`. |
| `ROOT_URLCONF` | The module holding the top-level URL patterns. |
| `DATABASES` | Which database to use; SQLite in a file called `db.sqlite3` by default. |
| `TIME_ZONE`, `USE_TZ` | Times are stored in UTC; `TIME_ZONE` sets the zone used for display. For India, set `TIME_ZONE = "Asia/Kolkata"`. |
| `STATIC_URL` | The URL prefix for CSS, JavaScript and image files. |

`settings.py` also holds `SECRET_KEY`, a long random string Django uses to sign cookies and tokens. Every project gets a fresh one. It must be kept secret: anyone who has it can forge login sessions. Keeping it, and other secrets, out of files that are shared publicly is part of preparing a project for deployment.

## The manage.py commands you will use most

`python manage.py help` lists every available command. In daily work a small set comes up again and again:

| Command | What it does |
|---|---|
| `runserver` | Starts the development server |
| `startapp name` | Creates a new app |
| `makemigrations` | Records model changes as migration files |
| `migrate` | Applies migrations to the database |
| `createsuperuser` | Creates an admin login |
| `shell` | Opens a Python shell with the project loaded |
| `check` | Looks for configuration problems without starting the server |
| `test` | Runs the project's automated tests |

`check` is worth knowing early, because it catches mistakes such as a misspelt app name in `INSTALLED_APPS` without having to start the server and read a traceback:

```bash norun
cd library-site
source .venv/bin/activate
python manage.py check
sed -i 's/"catalogue",/"catalog",/' library/settings.py
python manage.py check 2>&1 | tail -1
sed -i 's/"catalog",/"catalogue",/' library/settings.py
```

```text
System check identified no issues (0 silenced).
ModuleNotFoundError: No module named 'catalog'
```

With the app name correct, the check passes. With `catalog` instead of `catalogue`, Django cannot import an app by that name and says so: `ModuleNotFoundError` always means Python looked for a module with exactly that name and found nothing.

## The finished layout

After these steps, the project looks like this. The `.venv` folder (hidden here) and `db.sqlite3` should both be listed in `.gitignore`, so that only the code and `requirements.txt` go into version control.

```bash norun
cd library-site
source .venv/bin/activate
pip freeze > requirements.txt
tree .
```

```text
./
├── catalogue/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── db.sqlite3
├── library/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
└── requirements.txt
```

## Run it in a Django project

**A running project and app.** The project below is a real Django project with one app called `hello`. Press **Run** and the preview on the right shows the page that `hello/views.py` returns.

Everything runs in the browser. You do not install anything and you do not type any command: the project prepares its own database when you press **Run**.

<!-- onecompiler-django: r04-03 -->
<iframe frameBorder="0" height="600" src="https://onecompiler.com/embed/django/45am3ksmu" title="Django project r04-03" allow="clipboard-read; clipboard-write" width="100%"></iframe>
<!-- /onecompiler-django: r04-03 -->

**Try this**

1. Open `hello/views.py` and change the heading text. Press **Run** again and watch the preview change.
2. Open `hello/urls.py` and change the route from `""` to `"welcome/"`. Run again: the home page now fails with a 404 and `/welcome/` works. Which of the three files you touched decides the address?
3. Open `mysite/urls.py` and find the line that connects the app's `urls.py` to the project.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-04-03-revise -->
<iframe title="Practice: Creating a Django Project and App" width="100%" height="704" style="border:0;width:100%;height:704px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Creating a Django Project and App&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Register an app&quot;, &quot;story&quot;: &quot;A new Django app must be added to `INSTALLED_APPS` or Django will not find its models.&quot;, &quot;ask&quot;: &quot;Write `register(apps, name)` returning a NEW list with `name` added at the end, unless it is already there.&quot;, &quot;starter&quot;: &quot;def register(apps, name):\n    pass&quot;, &quot;solution&quot;: &quot;def register(apps, name):\n    return apps if name in apps else apps + [name]&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;register(['django.contrib.admin'],'catalogue')&quot;, &quot;expect&quot;: [&quot;django.contrib.admin&quot;, &quot;catalogue&quot;]}, {&quot;call&quot;: &quot;register(['catalogue'],'catalogue')&quot;, &quot;expect&quot;: [&quot;catalogue&quot;]}], &quot;hint&quot;: &quot;Check membership first so the name is never listed twice.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Read a manage.py command&quot;, &quot;story&quot;: &quot;`python manage.py runserver 8080` starts the server on port 8080 (default 8000).&quot;, &quot;ask&quot;: &quot;Write `server_port(command)` returning the port as an int for a `runserver` command, or `None` if the command is anything else.&quot;, &quot;starter&quot;: &quot;def server_port(command):\n    pass&quot;, &quot;solution&quot;: &quot;def server_port(command):\n    parts = command.split()\n    if parts[:3] != ['python', 'manage.py', 'runserver']:\n        return None\n    return int(parts[3]) if len(parts) > 3 else 8000&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;server_port('python manage.py runserver')&quot;, &quot;expect&quot;: 8000}, {&quot;call&quot;: &quot;server_port('python manage.py runserver 8080')&quot;, &quot;expect&quot;: 8080}, {&quot;call&quot;: &quot;server_port('python manage.py migrate')&quot;, &quot;expect&quot;: null}], &quot;hint&quot;: &quot;Split the command into words and look at each position.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Is it safe to deploy?&quot;, &quot;story&quot;: &quot;`DEBUG = True` and a visible secret key must never reach production.&quot;, &quot;ask&quot;: &quot;Write `safe_settings(settings)` returning a list of problems: `'DEBUG is on'` if `DEBUG` is true, and `'default secret key'` if `SECRET_KEY` starts with `'django-insecure'`. An OK configuration returns `[]`.&quot;, &quot;starter&quot;: &quot;def safe_settings(settings):\n    pass&quot;, &quot;solution&quot;: &quot;def safe_settings(settings):\n    problems = []\n    if settings.get('DEBUG'):\n        problems.append('DEBUG is on')\n    if settings.get('SECRET_KEY', '').startswith('django-insecure'):\n        problems.append('default secret key')\n    return problems&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;safe_settings({'DEBUG':True,'SECRET_KEY':'django-insecure-abc'})&quot;, &quot;expect&quot;: [&quot;DEBUG is on&quot;, &quot;default secret key&quot;]}, {&quot;call&quot;: &quot;safe_settings({'DEBUG':False,'SECRET_KEY':'x9'})&quot;, &quot;expect&quot;: []}], &quot;hint&quot;: &quot;Collect the problems in a list and return it.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
