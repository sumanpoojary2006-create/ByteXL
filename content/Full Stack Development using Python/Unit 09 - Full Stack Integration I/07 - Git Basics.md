## Saving versions, not just files

A full-stack project changes every day: a new serializer field on Monday, a reworked login form on Tuesday, a CSS fix on Wednesday that somehow broke the book list. Without a record of what changed and when, the only way back from a bad change is to remember what the code used to look like. Copying the folder as `project-final`, `project-final-2` and `project-really-final` works for a week and then becomes a mess, and it is useless for a team of two working at the same time.

Projects change every day, and without version control it is hard to see what changed, undo a mistake or work with other people. Git records each change as a saved version you can return to. These basics are the foundation for the team workflow and deployment steps that follow.

![Git keeps a history of labelled snapshots instead of many renamed copies](images/u09-07-final-final-vs-git.png)

> Git keeps a history of labelled snapshots instead of many renamed copies

Git is a version control system: it records snapshots of a project's files over time, with a message describing each change, so you can see the history, compare versions and return to any earlier state. It is the standard tool in software development, it is how code is shared through GitHub, and deployment platforms read code from Git repositories. Every full-stack project should be a Git repository from its first day.

The examples put a small full-stack project, a `backend` folder with Django code and a `frontend` folder with React code, under version control. Every output shown came from running the commands.

## Installing and introducing yourself

Git is installed from git-scm.com on Windows (the installer also provides Git Bash, a terminal that understands the commands used here) and is usually present already on macOS and Linux. Every commit records who made it, so Git needs your name and email once per computer:

```text
git config --global user.name "Meera Rao"
git config --global user.email "meera@example.com"
```

Use the same email as your GitHub account, so that your commits are linked to your profile.

## Creating a repository with git init

A repository is a project folder that Git is tracking. `git init` turns the current folder into one by creating a hidden `.git` folder, where Git keeps the entire history.

```bash norun
cd campus-library
git init | sed "s|$(dirname "$PWD")/||"
git status --short --untracked-files=all
```

```text
Initialized empty Git repository in campus-library/.git/
?? backend/.env
?? backend/.venv/lib/site.py
?? backend/catalogue/__pycache__/models.cpython-313.pyc
?? backend/catalogue/models.py
?? backend/db.sqlite3
?? backend/manage.py
?? backend/requirements.txt
?? frontend/node_modules/react/index.js
?? frontend/package.json
?? frontend/src/App.jsx
```

On your computer, the full path of the folder appears where `campus-library` is shown. `git status` is the command you will run most. With `--short`, each line starts with a status code, and `--untracked-files=all` lists every file instead of just folder names; `??` means untracked: Git sees the file but has not been told to include it. Notice what Git is about to consider part of the project: the virtual environment, the `node_modules` folder, Python's compiled `__pycache__` files, the SQLite database and the `.env` file holding the secret key. None of these belong in a repository.

## Ignoring files with .gitignore

A file named `.gitignore` at the top of the repository lists patterns for files and folders Git should never track. Generated folders, local data and secrets go here.

![.gitignore keeps secrets and generated files out of the repository](images/u09-07-gitignore-filter.png)

> .gitignore keeps secrets and generated files out of the repository

```text
# Python and Django
.venv/
__pycache__/
*.pyc
db.sqlite3

# Node and React
node_modules/
dist/

# Secrets and local settings
.env
```

| Pattern | Ignores | Why |
|---|---|---|
| `.venv/`, `node_modules/` | Installed packages | Huge, machine-specific, recreated from `requirements.txt` and `package.json` |
| `__pycache__/`, `*.pyc`, `dist/` | Generated files | Rebuilt automatically |
| `db.sqlite3` | The development database | Local test data; each developer has their own |
| `.env` | Environment variables | Contains secrets such as `SECRET_KEY` |

Lines starting with `#` are comments, a trailing `/` matches folders, and `*` matches any characters.

```bash norun
cd campus-library
git status --short --untracked-files=all
```

```text
?? .gitignore
?? backend/catalogue/models.py
?? backend/manage.py
?? backend/requirements.txt
?? frontend/package.json
?? frontend/src/App.jsx
```

Only the project's real source files remain, plus `.gitignore` itself, which should be committed so the whole team shares the same rules.

A secret committed even once stays in the repository's history, and pushing that history to GitHub publishes it. Set up `.gitignore` before the first commit, not after.

## The staging area and git add

Git saves changes in two steps. `git add` places changes in the staging area, a list of what will go into the next snapshot. `git commit` then records everything staged as one commit. The two-step design lets you commit related changes together even when you have edited several unrelated things.

![A change moves from the working folder to staging and then into a commit](images/u09-07-three-areas.png)

> A change moves from the working folder to staging and then into a commit

```bash norun
cd campus-library
git add .gitignore backend
git status --short
```

```text
A  .gitignore
A  backend/catalogue/models.py
A  backend/manage.py
A  backend/requirements.txt
?? frontend/
```

`A` in the first column means "added to the staging area". The backend files are staged; the frontend files are still untracked, because only `backend` was named. `git add .` stages everything in the current folder that is not ignored.

## Recording a snapshot with git commit

```bash norun
cd campus-library
git commit -q -m "Add Django backend with Book model"
git add frontend
git commit -q -m "Add React frontend skeleton"
git status
```

```text
On branch main
nothing to commit, working tree clean
```

Each commit gets a message given with `-m`. A good message says what the change does, in the imperative, as if completing the sentence "This commit will...": "Add Book model", "Fix login error message", "Show author name on book list". Messages such as "changes", "update" or "final" make the history useless. "Nothing to commit, working tree clean" means every change has been recorded.

## Seeing changes and history

Now edit a file and ask Git what changed:

```text
from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    copies = models.PositiveIntegerField(default=1)
```

```bash norun
cd campus-library
git status --short
git diff
```

```text
 M backend/catalogue/models.py
diff --git a/backend/catalogue/models.py b/backend/catalogue/models.py
index dca26e0..089cb4a 100644
--- a/backend/catalogue/models.py
+++ b/backend/catalogue/models.py
@@ -3,3 +3,4 @@ from django.db import models
 
 class Book(models.Model):
     title = models.CharField(max_length=200)
+    copies = models.PositiveIntegerField(default=1)
```

`M` means modified. `git diff` shows exactly which lines changed: lines starting with `+` were added and lines starting with `-` were removed, with a few unchanged lines around them for context. Reading the diff before every commit is a good habit; it catches leftover debugging code and accidental edits.

```bash norun
cd campus-library
git add backend/catalogue/models.py
git commit -q -m "Add copies field to Book"
git log --oneline
```

```text
f6115ac Add copies field to Book
25512f1 Add React frontend skeleton
7015ace Add Django backend with Book model
```

`git log` lists commits from newest to oldest; `--oneline` shows each as a short ID and its message. The ID, a shortened hash of the commit's contents, is how you refer to a specific commit, and will differ on your computer. Without `--oneline`, `git log` also shows each commit's author and date.

## Undoing mistakes

| Situation | Command |
|---|---|
| Discard unsaved edits to a file, going back to the last commit | `git restore file` |
| Unstage a file added by mistake (keeps the edits) | `git restore --staged file` |
| See an old version of a file | `git show <commit-id>:path/to/file` |
| Fix the message of the last commit, before sharing it | `git commit --amend -m "Better message"` |
| Undo a shared commit safely by adding a new commit that reverses it | `git revert <commit-id>` |

```bash norun
cd campus-library
echo "BROKEN" >> frontend/src/App.jsx
git status --short
git restore frontend/src/App.jsx
git status --short
cat frontend/src/App.jsx
```

```text
 M frontend/src/App.jsx
export default function App() {
  return <h1>Campus Library</h1>;
}
```

The accidental edit was discarded and the file is back to its committed version. `git restore` throws away uncommitted changes permanently, so use it only when you are sure.

## The everyday cycle

Working with Git settles into a short loop that repeats many times a day:

![Most days follow the cycle of edit, add and commit](images/u09-07-git-daily-loop.png)

> Most days follow the cycle of edit, add and commit

1. Make a small, focused change and check that it works.
2. `git status` and `git diff` to see what changed.
3. `git add` the files that belong to this change.
4. `git commit -m "Describe the change"`.

Small commits with clear messages make the history a useful record: when something breaks, you can find the commit that broke it, see exactly what it changed, and undo just that.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-09-07-revise -->
<iframe title="Practice: Git Basics" width="100%" height="645" style="border:0;width:100%;height:645px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Git Basics&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;git status&quot;, &quot;story&quot;: &quot;Git shows which files are changed, staged or untracked.&quot;, &quot;ask&quot;: &quot;Write `status(files)` where `files` is a dict `{name: state}` with states `'modified'`, `'staged'`, `'new'`. Return a dict with the SORTED names grouped under those three keys.&quot;, &quot;starter&quot;: &quot;def status(files):\n    pass&quot;, &quot;solution&quot;: &quot;def status(files):\n    out = {'modified': [], 'staged': [], 'new': []}\n    for name in sorted(files):\n        out[files[name]].append(name)\n    return out&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;status({'b.py':'modified','a.py':'staged','c.py':'new','d.py':'modified'})&quot;, &quot;expect&quot;: {&quot;modified&quot;: [&quot;b.py&quot;, &quot;d.py&quot;], &quot;staged&quot;: [&quot;a.py&quot;], &quot;new&quot;: [&quot;c.py&quot;]}}], &quot;hint&quot;: &quot;Group the file names by their state.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Commit stages only&quot;, &quot;story&quot;: &quot;`git commit` records only what was staged.&quot;, &quot;ask&quot;: &quot;Write `commit(files, message)` returning a dict `{'message', 'files'}` with the sorted staged files, and a SECOND value: the new status dict where those files are no longer listed. Return the pair as a list `[commit, remaining]`.&quot;, &quot;starter&quot;: &quot;def commit(files, message):\n    pass&quot;, &quot;solution&quot;: &quot;def commit(files, message):\n    staged = sorted(n for n, s in files.items() if s == 'staged')\n    remaining = {n: s for n, s in files.items() if s != 'staged'}\n    return [{'message': message, 'files': staged}, remaining]&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;commit({'a.py':'staged','b.py':'modified'},'add a')&quot;, &quot;expect&quot;: [{&quot;message&quot;: &quot;add a&quot;, &quot;files&quot;: [&quot;a.py&quot;]}, {&quot;b.py&quot;: &quot;modified&quot;}]}], &quot;hint&quot;: &quot;Splitting staged from the rest is the whole idea of staging.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Read git log&quot;, &quot;story&quot;: &quot;`git log --oneline` prints `<hash> <message>` on each line.&quot;, &quot;ask&quot;: &quot;Write `messages(log_text)` returning just the messages, newest first as printed.&quot;, &quot;starter&quot;: &quot;def messages(log_text):\n    pass&quot;, &quot;solution&quot;: &quot;def messages(log_text):\n    return [line.split(' ', 1)[1] for line in log_text.splitlines() if line.strip()]&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;messages('a1b2c3 add login\\n9f8e7d fix typo')&quot;, &quot;expect&quot;: [&quot;add login&quot;, &quot;fix typo&quot;]}], &quot;hint&quot;: &quot;Split each line on the first space only.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
