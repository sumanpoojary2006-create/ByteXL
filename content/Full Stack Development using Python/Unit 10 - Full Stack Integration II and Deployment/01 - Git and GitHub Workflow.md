## From one laptop to a team

A Git repository on your laptop records your project's history, but it lives only on that laptop. A teammate cannot see your commits, a deployment platform cannot read your code, and a dead hard disk takes the whole history with it. A remote repository solves all three: a copy of the repository hosted on a server that everyone can push commits to and pull commits from.

On your own laptop, Git records your history, but a team and a hosting service need a shared copy. GitHub provides that, along with branches and pull requests for reviewing changes before they are merged. This is the workflow most development teams follow every day, and your deployment will use it as well.

![A remote repository on GitHub lets teammates share the same history](images/u10-01-local-remote-clone.png)

> A remote repository on GitHub lets teammates share the same history

GitHub is the most widely used host for Git repositories. It stores your repository online, shows its files and history in the browser, and adds collaboration features on top of Git: pull requests for reviewing changes before they are merged, issues for tracking work, and integrations with deployment platforms such as Render, which can redeploy your app every time you push.

The examples follow a two-person team working on the `campus-library` project. So that every command can run here, the shared remote is a repository in a local folder; with GitHub, the only difference is that the remote's address is a GitHub URL. Every output shown came from running the commands.

## Creating the GitHub repository and connecting it

On GitHub, choose New repository, give it a name (`campus-library`), leave it empty (no README, licence or `.gitignore`, since the local repository already has its files), and create it. GitHub then shows the repository's URL, such as `https://github.com/meera-rao/campus-library.git`.

In the local repository, `git remote add` stores that URL under a short name. By convention the main remote is called `origin`:

```text
git remote add origin https://github.com/meera-rao/campus-library.git
```


```bash norun
cd campus-library
git remote -v
```

```text
origin	../github.git (fetch)
origin	../github.git (push)
```

In these examples the remote's address is the local folder `../github.git`; with GitHub, the same command lists the GitHub URL twice, once for fetching and once for pushing. GitHub accepts pushes over HTTPS only with a personal access token or a credential manager, not your account password. On Windows, the Git installer's credential manager opens a browser window to sign in the first time you push, and remembers the result. The GitHub Desktop application and VS Code's built-in Git support handle this for you as well.

## Pushing commits with git push

`git push` sends local commits that the remote does not have. The first push of a branch uses `-u` to link the local branch with the remote branch, so later pushes and pulls need no arguments:

```bash norun
cd campus-library
git push -u origin main 2>&1 | grep -v -E '^(To|remote)' | sed 's|\.\./github\.git|origin|'
git log --oneline --decorate | head -3
```

```text
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
5d6df31 (HEAD -> main, origin/main) Initial project structure
```

`origin/main` in the log is Git's record of where the remote's `main` branch is. After the push, it points at the same commit as the local `main`, meaning the two are in step. On GitHub, refreshing the repository page now shows the files and the commit.

## A teammate clones the repository

A second developer, Ravi, gets the whole project with its complete history using `git clone`, which downloads the repository and sets up `origin` automatically:

```bash norun
git clone -q github.git ravi-copy
cd ravi-copy
git config user.name "Ravi Teja" && git config user.email "ravi@example.com"
git log --oneline
ls
```

```text
5d6df31 Initial project structure
README.md
backend
frontend
```

## Branches: working without disturbing main

A branch is an independent line of work. The `main` branch should always hold working code, the version that is deployed. New features are built on separate branches, where unfinished, half-working commits do not affect anyone else, and are merged into `main` only when they are ready.

![A branch holds new work apart from main until it is merged](images/u10-01-branch-and-merge.png)

> A branch holds new work apart from main until it is merged

Ravi starts a feature to show the number of available books. `git switch -c` creates a branch and moves to it:

```bash norun
cd ravi-copy
git switch -c feature/available-count
printf 'export default function App() {\n  return (\n    <>\n      <h1>Campus Library</h1>\n      <p>12 books available</p>\n    </>\n  );\n}\n' > frontend/src/App.jsx
git commit -q -am "Show available book count on home page"
git push -q -u origin feature/available-count 2>&1 | grep -v -E '^(To|remote)'
git branch -a
```

```text
Switched to a new branch 'feature/available-count'
* feature/available-count
  main
  remotes/origin/HEAD -> origin/main
  remotes/origin/feature/available-count
  remotes/origin/main
```

`git branch -a` lists local branches and the remote's branches; the asterisk marks the current one. The feature branch now exists on the remote too, without touching `main`. A branch name such as `feature/available-count` describes the work, and the `feature/` prefix is a common convention alongside `fix/` for bug fixes.

## Pull requests and merging

On GitHub, a pushed branch can be proposed for merging with a pull request (PR). The PR page shows the commits and the exact line-by-line changes, and teammates can comment on specific lines, request changes, and approve. Many teams also run automated tests on every PR. When the PR is approved, clicking Merge combines the branch into `main` on GitHub.

![A pull request asks a teammate to review a branch before it joins main](images/u10-01-pull-request-flow.png)

> A pull request asks a teammate to review a branch before it joins main

The merge itself is ordinary Git. Here is the same merge performed locally, as GitHub does it when the Merge button is pressed:

```bash norun
cd ravi-copy
git switch -q main
git merge --no-ff -q -m "Merge pull request #1 from feature/available-count" feature/available-count
git push -q origin main 2>&1 | grep -v -E '^(To|remote)'
git log --oneline --graph
```

```text
*   7ca7334 Merge pull request #1 from feature/available-count
|\  
| * e367c02 Show available book count on home page
|/  
* 5d6df31 Initial project structure
```

The graph shows the feature branch's commit joining `main` through a merge commit, recording that the work arrived as one reviewed change. After merging, the feature branch can be deleted, on GitHub with one click and locally with `git branch -d feature/available-count`.

## Pulling other people's work

Meera's copy does not know about Ravi's merge yet. `git pull` fetches new commits from the remote and merges them into the current branch:

```bash norun
cd campus-library
git pull -q
git log --oneline | head -3
grep "available" frontend/src/App.jsx
```

```text
7ca7334 Merge pull request #1 from feature/available-count
5d6df31 Initial project structure
e367c02 Show available book count on home page
      <p>12 books available</p>
```

Pull before starting new work each day, and before pushing, so that you build on the latest version. If you push while the remote has commits you do not have, Git refuses and asks you to pull first.

## When two people change the same lines

If two branches change the same lines differently, Git cannot decide which version to keep and reports a merge conflict. It marks the conflicting section in the file:

![A conflict marker shows both versions so you choose the final line](images/u10-01-merge-conflict.png)

> A conflict marker shows both versions so you choose the final line

```bash norun
cd campus-library
git merge fix/title 2>&1 | tail -2
sed -n '3,9p' frontend/src/App.jsx
```

```text
CONFLICT (content): Merge conflict in frontend/src/App.jsx
Automatic merge failed; fix conflicts and then commit the result.
    <>
<<<<<<< HEAD
      <h1>Campus Library Portal</h1>
=======
      <h1>Central Library</h1>
>>>>>>> fix/title
      <p>12 books available</p>
```

Between `<<<<<<<` and `=======` is the version on the current branch, and between `=======` and `>>>>>>>` the version from the branch being merged. Resolving a conflict means editing the file to the correct final content, removing the markers, then `git add` and `git commit` to complete the merge. VS Code highlights conflicts and offers buttons to accept either side or both. Small, frequent commits and pulling often keep conflicts rare and small.

## The team workflow in one table

| Step | Command or action |
|---|---|
| Get the project the first time | `git clone <url>` |
| Start the day | `git switch main` and `git pull` |
| Start a feature | `git switch -c feature/short-name` |
| Save progress | `git add`, `git commit -m "..."` |
| Share the branch | `git push -u origin feature/short-name` |
| Ask for review | Open a pull request on GitHub |
| After approval | Merge on GitHub, delete the branch |
| Update your copy | `git switch main` and `git pull` |

A repository's README is the first thing anyone sees on GitHub. It should say what the project is, how to run it from a fresh clone, and how to run its tests, so that a teammate, an instructor or a future employer can understand and use the project without asking.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-10-01-revise -->
<iframe title="Practice: Git and GitHub Workflow" width="100%" height="626" style="border:0;width:100%;height:626px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Git and GitHub Workflow&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Branch names&quot;, &quot;story&quot;: &quot;Teams name feature branches like `feature/login-form`.&quot;, &quot;ask&quot;: &quot;Write `valid_branch(name)` returning `True` when the name matches `feature/`, `fix/` or `docs/` followed by lowercase words joined with hyphens, else `False`.&quot;, &quot;starter&quot;: &quot;import re\n\ndef valid_branch(name):\n    pass&quot;, &quot;solution&quot;: &quot;import re\n\ndef valid_branch(name):\n    return bool(re.fullmatch(r'(feature|fix|docs)/[a-z0-9]+(-[a-z0-9]+)*', name))&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;valid_branch('feature/login-form')&quot;, &quot;expect&quot;: true}, {&quot;call&quot;: &quot;valid_branch('Feature/Login')&quot;, &quot;expect&quot;: false}, {&quot;call&quot;: &quot;valid_branch('main')&quot;, &quot;expect&quot;: false}, {&quot;call&quot;: &quot;valid_branch('fix/typo')&quot;, &quot;expect&quot;: true}], &quot;hint&quot;: &quot;A regular expression describes the whole pattern.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Detect a merge conflict&quot;, &quot;story&quot;: &quot;A conflict happens when both branches changed the same line.&quot;, &quot;ask&quot;: &quot;Write `conflicts(base, a, b)` where each argument is a list of lines of equal length; return the sorted line numbers (starting at 1) where BOTH `a` and `b` differ from `base` AND from each other.&quot;, &quot;starter&quot;: &quot;def conflicts(base, a, b):\n    pass&quot;, &quot;solution&quot;: &quot;def conflicts(base, a, b):\n    return [i + 1 for i in range(len(base)) if a[i] != base[i] and b[i] != base[i] and a[i] != b[i]]&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;conflicts(['x','y'],['x','Y1'],['x','Y2'])&quot;, &quot;expect&quot;: [2]}, {&quot;call&quot;: &quot;conflicts(['x','y'],['X','y'],['x','Y'])&quot;, &quot;expect&quot;: []}, {&quot;call&quot;: &quot;conflicts(['x'],['z'],['z'])&quot;, &quot;expect&quot;: []}], &quot;hint&quot;: &quot;If only one side changed a line, Git merges it silently.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Is my branch behind?&quot;, &quot;story&quot;: &quot;Pushing fails when the remote has commits you do not have.&quot;, &quot;ask&quot;: &quot;Write `can_push(local, remote)` where each is a list of commit ids from oldest to newest; return `True` when `remote` is a prefix of `local` (nothing new on the remote).&quot;, &quot;starter&quot;: &quot;def can_push(local, remote):\n    pass&quot;, &quot;solution&quot;: &quot;def can_push(local, remote):\n    return local[:len(remote)] == remote&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;can_push(['a','b','c'],['a','b'])&quot;, &quot;expect&quot;: true}, {&quot;call&quot;: &quot;can_push(['a','b'],['a','b','x'])&quot;, &quot;expect&quot;: false}, {&quot;call&quot;: &quot;can_push(['a'],[])&quot;, &quot;expect&quot;: true}], &quot;hint&quot;: &quot;Compare the start of your history with the remote's.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
