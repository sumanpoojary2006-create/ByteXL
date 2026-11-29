## Two projects, two versions of the same library

Python's standard library is large, but real projects need more: Django to build web applications, `requests` to call other websites' APIs, Pillow to resize uploaded images. These third-party packages are published on the Python Package Index (PyPI, at pypi.org), which hosts hundreds of thousands of them, and installed with a tool called pip.

Different projects often need different versions of the same library, and installing everything into one shared place leads to conflicts that are hard to untangle. A virtual environment gives each project its own private set of packages, and pip installs them. Every Django project you build from here on starts with these two tools.

![A virtual environment gives each project its own private set of libraries](images/u03-06-two-projects-two-versions.png)

> A virtual environment gives each project its own private set of libraries

Installing packages raises a problem that bites every developer sooner or later. Suppose last semester's project was built with Django 4.2 and this semester's needs Django 5. If both projects share one Python installation, installing Django 5 for the new project replaces 4.2, and the old project may stop working. Multiply that by the twenty or thirty packages a typical web project uses, each with its own version requirements, and a single shared installation quickly becomes a tangle nobody can reproduce.

A virtual environment fixes this. It is a self-contained folder holding its own Python interpreter link and its own set of installed packages, separate from every other project. Think of it as giving each project its own toolbox: what you put in one toolbox does not appear in, or replace anything in, another. Every Python web project, Django included, is normally developed inside a virtual environment.

## Creating a virtual environment with venv

Python ships with a module called `venv` that creates virtual environments. From a terminal, inside your project folder, run:

```bash norun
mkdir campus-store && cd campus-store
python -m venv .venv
ls -A
ls .venv
```

```text
.venv
bin
include
lib
lib64
pyvenv.cfg
```

`python -m venv .venv` runs the `venv` module and asks it to create an environment in a folder named `.venv`. The name is a convention, not a rule; the leading dot hides the folder in some file browsers, and many editors, including VS Code, recognise `.venv` automatically. Inside are the folders that hold the environment's interpreter and installed packages. On Windows the layout differs slightly (a `Scripts` folder instead of `bin`), but it plays the same role.

You never edit the contents of `.venv` by hand, and it should not be shared or uploaded. It can always be recreated from a list of packages, which is covered further down.

## Activating and deactivating

Creating the environment does not switch to it. Activating it changes your terminal so that the `python` and `pip` commands refer to the environment's copies rather than the system-wide ones. The command depends on your operating system and shell:

| System and shell | Activate |
|---|---|
| Windows, Command Prompt | `.venv\Scripts\activate` |
| Windows, PowerShell | `.venv\Scripts\Activate.ps1` |
| macOS or Linux | `source .venv/bin/activate` |

Once activated, most terminals show the environment's name in brackets at the start of the prompt, for example `(.venv) C:\projects\campus-store>`. That prefix is your reminder of which toolbox is in use.

You can confirm which Python is running by asking it where its environment is:

```bash norun
cd campus-store
python -c "import sys; print(sys.prefix)"
source .venv/bin/activate
python -c "import sys; print(sys.prefix)"
```

```text
/usr/local
/tmp/tmpbqu7kz00/campus-store/.venv
```

Before activation, `sys.prefix` points at the system-wide Python installation. After it, it points into the project's `.venv` folder. On your machine the paths will be different; what matters is that the second one ends in `.venv`.

To leave the environment, run `deactivate`. Activation only affects the current terminal window, so a new terminal starts outside the environment and needs activating again. Forgetting this is the most common cause of "I installed it, but Python says the module is not found": the package went into one environment and the program is running in another.

On Windows PowerShell, activation can fail with a message that running scripts is disabled. Running `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once allows it, or you can use Command Prompt instead.

## Installing packages with pip

With the environment active, `pip install` downloads a package from PyPI and installs it into the environment, along with any other packages it depends on.

![pip downloads a package into the active virtual environment only](images/u03-06-pip-install-flow.png)

> pip downloads a package into the active virtual environment only

```bash norun
cd campus-store
source .venv/bin/activate
pip install --quiet requests
pip list
```

```text
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.20
pip                26.2.2
requests           2.34.2
urllib3            2.8.0
```

Only `requests` was asked for, but `pip list` shows several packages. The others are dependencies: packages that `requests` itself needs, which pip found and installed automatically. Your list may show newer version numbers.

The `--quiet` flag only shortens pip's progress messages for this example; you can leave it out.

The package is now importable inside this environment. A second project with its own environment does not see it at all:

```bash norun
cd campus-store
source .venv/bin/activate
python -c "import requests; print(requests.__version__)"
deactivate
cd ..
mkdir other-project && cd other-project
python -m venv .venv
source .venv/bin/activate
python -c "import requests" 2>&1 | tail -1
```

```text
2.34.2
ModuleNotFoundError: No module named 'requests'
```

`requests` exists in the campus store's toolbox and nowhere else. That is the isolation working as intended: each project gets exactly the packages it installed, and no project's installs can disturb another's.

### Choosing versions

`pip install name` installs the latest version. You can ask for a particular version, or a range, with a version specifier. Quote the requirement in the terminal so the shell does not misread `<` or `>` as redirection.

| Command | Installs |
|---|---|
| `pip install django` | The latest release |
| `pip install "django==5.2.8"` | Exactly version 5.2.8 |
| `pip install "django>=5.2,<6"` | The newest 5.x release from 5.2 upwards |
| `pip install --upgrade django` | Upgrades an installed package to the latest |
| `pip uninstall django` | Removes it (its dependencies stay) |
| `pip show django` | Details: version, location, what it requires |

Version numbers usually follow the pattern major.minor.patch. A change in the major number (5 to 6) may break existing code, a minor change (5.1 to 5.2) adds features, and a patch (5.2.7 to 5.2.8) fixes bugs. Pinning a range such as `>=5.2,<6` accepts bug fixes and new features while protecting the project from a breaking major release.

`pip show` is handy for seeing what a package depends on:

```bash norun
cd campus-store
source .venv/bin/activate
pip show requests | grep -E "^(Name|Version|Requires)"
```

```text
Name: requests
Version: 2.34.2
Requires: certifi, charset_normalizer, idna, urllib3
```

## Recording dependencies in requirements.txt

When a teammate clones your project, or you deploy it to a server, the same packages must be installed there. The convention is a text file named `requirements.txt` that lists every package and its exact version. `pip freeze` prints the installed packages in exactly that format, so the file is created by redirecting its output:

![requirements.txt lets a teammate recreate the same environment](images/u03-06-requirements-roundtrip.png)

> requirements.txt lets a teammate recreate the same environment

```bash norun
cd campus-store
source .venv/bin/activate
pip freeze > requirements.txt
cat requirements.txt
```

```text
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.20
requests==2.34.2
urllib3==2.8.0
```

Each line pins a package to the exact version installed, using `==`. Installing from this file elsewhere reproduces the same environment. Here is the whole cycle on a "second computer": a brand-new folder and a fresh environment, with nothing but the requirements file copied across.

```bash norun
mkdir teammate-copy && cp campus-store/requirements.txt teammate-copy/
cd teammate-copy
python -m venv .venv
source .venv/bin/activate
pip install --quiet -r requirements.txt
pip freeze | diff - requirements.txt && echo "environments match"
```

```text
environments match
```

`pip install -r requirements.txt` reads the file and installs everything in it. The final line compares the new environment's packages with the file and reports that they match. This is exactly what a deployment platform does when it builds a Python web application: it reads `requirements.txt` and installs what it lists.

Update the file whenever you install or upgrade a package, and commit it to version control along with your code. A project whose `requirements.txt` is out of date works on the author's laptop and fails everywhere else.

## Keeping the environment out of version control

The `.venv` folder can hold thousands of files and is tied to one computer's operating system and Python installation, so it must not be committed to Git. The `requirements.txt` file is what gets shared; each person creates their own `.venv` from it. Adding a line to the project's `.gitignore` file tells Git to ignore the folder:

```text
.venv/
__pycache__/
```

`__pycache__` folders, which Python creates to store compiled versions of your modules, are ignored for the same reason: they can be rebuilt at any time.

## A typical start to a new project

Putting it together, starting any new Python web project looks the same every time:

```text
mkdir my-project
cd my-project
python -m venv .venv
.venv\Scripts\activate            (Windows; on macOS or Linux: source .venv/bin/activate)
pip install django
pip freeze > requirements.txt
```

And picking up an existing project from someone else:

```text
cd their-project
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Two habits prevent most environment problems. Check for the `(.venv)` prefix before installing anything or running the project, and use `python -m pip install ...` rather than plain `pip install ...` if you are ever unsure which pip is being used: `python -m pip` always installs into whichever Python `python` refers to, so the package lands where your code will look for it.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-03-06-revise -->
<iframe title="Practice: Virtual Environments and pip" width="100%" height="635" style="border:0;width:100%;height:635px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Virtual Environments and pip&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Parse a requirements line&quot;, &quot;story&quot;: &quot;pip reads lines like `Django==5.0.4` from a requirements file.&quot;, &quot;ask&quot;: &quot;Write `parse_req(line)` returning `('Django','5.0.4')` for `'Django==5.0.4'`, and `(name, None)` when there is no `==`.&quot;, &quot;starter&quot;: &quot;def parse_req(line):\n    pass&quot;, &quot;solution&quot;: &quot;def parse_req(line):\n    if '==' in line:\n        name, version = line.strip().split('==')\n        return (name, version)\n    return (line.strip(), None)&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;parse_req('Django==5.0.4')&quot;, &quot;expect&quot;: [&quot;Django&quot;, &quot;5.0.4&quot;]}, {&quot;call&quot;: &quot;parse_req('requests')&quot;, &quot;expect&quot;: [&quot;requests&quot;, null]}], &quot;hint&quot;: &quot;Split on `==` only when it is present.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Find the conflicts&quot;, &quot;story&quot;: &quot;Two projects need different versions of the same library, which is why each needs its own environment.&quot;, &quot;ask&quot;: &quot;Write `conflicts(a, b)` where `a` and `b` are dictionaries of `{package: version}`; return the sorted list of packages present in both with DIFFERENT versions.&quot;, &quot;starter&quot;: &quot;def conflicts(a, b):\n    pass&quot;, &quot;solution&quot;: &quot;def conflicts(a, b):\n    return sorted(p for p in a if p in b and a[p] != b[p])&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;conflicts({'django':'4','x':'1'},{'django':'5','x':'1','y':'2'})&quot;, &quot;expect&quot;: [&quot;django&quot;]}, {&quot;call&quot;: &quot;conflicts({},{})&quot;, &quot;expect&quot;: []}], &quot;hint&quot;: &quot;Compare only the packages that appear in both dictionaries.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Write requirements text&quot;, &quot;story&quot;: &quot;`pip freeze` writes one `name==version` per line.&quot;, &quot;ask&quot;: &quot;Write `freeze(packages)` returning the lines sorted by name, joined with newlines.&quot;, &quot;starter&quot;: &quot;def freeze(packages):\n    pass&quot;, &quot;solution&quot;: &quot;def freeze(packages):\n    return '\\n'.join(f'{n}=={v}' for n, v in sorted(packages.items()))&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;freeze({'requests':'2.31','django':'5.0'})&quot;, &quot;expect&quot;: &quot;django==5.0\nrequests==2.31&quot;}], &quot;hint&quot;: &quot;Sort the items, then build one line for each.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
