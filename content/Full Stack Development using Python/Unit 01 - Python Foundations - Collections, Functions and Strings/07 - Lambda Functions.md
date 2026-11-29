## A function too small to deserve a name

A job portal shows a list of openings, and the user clicks "sort by salary". Python's `sorted()` can sort, but it needs to be told what to compare: each job is a dictionary, and dictionaries cannot be compared with one another. What `sorted()` needs is a tiny rule, "given one job, give me its salary", and it will apply that rule to every job and sort by the results.

Many Python tools ask you to pass in a small piece of logic: how to sort a list, which items to keep, what to calculate for each row. A lambda lets you write that logic right where it is needed, without defining a separate named function. It is a small feature, but it appears often enough that you need to read it comfortably.

![A lambda is a small one-line function you write where you need it](images/u01-07-sticky-note-function.png)

> A lambda is a small one-line function you write where you need it

You could write that rule as an ordinary function:

<!-- widget: fsd-01-07-00 -->
<iframe title="jobs = [" width="100%" height="648" style="border:0;width:100%;height:648px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;jobs = [&quot;, &quot;code&quot;: &quot;jobs = [\n    {\&quot;title\&quot;: \&quot;Backend Developer\&quot;, \&quot;company\&quot;: \&quot;Zenith Labs\&quot;, \&quot;lpa\&quot;: 9.5},\n    {\&quot;title\&quot;: \&quot;Data Analyst\&quot;, \&quot;company\&quot;: \&quot;Kaveri Analytics\&quot;, \&quot;lpa\&quot;: 6.0},\n    {\&quot;title\&quot;: \&quot;Frontend Developer\&quot;, \&quot;company\&quot;: \&quot;PixelCraft\&quot;, \&quot;lpa\&quot;: 7.5},\n    {\&quot;title\&quot;: \&quot;DevOps Engineer\&quot;, \&quot;company\&quot;: \&quot;CloudNest\&quot;, \&quot;lpa\&quot;: 11.0},\n]\n\ndef salary_of(job):\n    return job[\&quot;lpa\&quot;]\n\nfor job in sorted(jobs, key=salary_of):\n    print(job[\&quot;lpa\&quot;], job[\&quot;title\&quot;])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 6, &quot;title&quot;: &quot;Create jobs&quot;, &quot;say&quot;: &quot;Python builds a list of 4 values and stores it under the name <code>jobs<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Define salary_of&quot;, &quot;say&quot;: &quot;Python records a function called <code>salary_of<\/code> that takes <code>job<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4427808256, &quot;salary_of()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Inside salary_of: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>job['lpa']<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395193472, &quot;salary_of()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>job['lpa']<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4395132544, &quot;salary_of()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>job['lpa']<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395132224, &quot;salary_of()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>job['lpa']<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395132224, &quot;salary_of()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>6.0 Data Analyst<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395193472, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4395132544, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>7.5 Frontend Developer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4395132544, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4427808256, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>9.5 Backend Developer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4427808256, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395132224, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>11.0 DevOps Engineer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395132224, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n11.0 DevOps Engineer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4428558528, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395132224, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n11.0 DevOps Engineer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 413, &quot;hs&quot;: 99, &quot;H&quot;: 648};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

It works, but `salary_of` is a one-line function used in exactly one place. Giving it a name and a separate definition puts distance between the sort and the rule it uses. Python lets you write such a small function inline, right where it is needed, with the `lambda` keyword.

<!-- widget: fsd-01-07-01 -->
<iframe title="for job in sorted(jobs, key=lambda job: job[&quot;lpa" width="100%" height="563" style="border:0;width:100%;height:563px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;for job in sorted(jobs, key=lambda job: job[\&quot;lpa&quot;, &quot;code&quot;: &quot;for job in sorted(jobs, key=lambda job: job[\&quot;lpa\&quot;]):\n    print(job[\&quot;lpa\&quot;], job[\&quot;title\&quot;])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4427782144, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4428536768, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4428536640, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>6.0 Data Analyst<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4428536768, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4428536640, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>7.5 Frontend Developer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4428536640, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4427782144, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>9.5 Backend Developer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4427782144, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>11.0 DevOps Engineer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n11.0 DevOps Engineer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;]], &quot;out&quot;: &quot;6.0 Data Analyst\n7.5 Frontend Developer\n9.5 Backend Developer\n11.0 DevOps Engineer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427805504, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4428534464, &quot;&quot;]], &quot;setup&quot;: &quot;jobs = [\n    {\&quot;title\&quot;: \&quot;Backend Developer\&quot;, \&quot;company\&quot;: \&quot;Zenith Labs\&quot;, \&quot;lpa\&quot;: 9.5},\n    {\&quot;title\&quot;: \&quot;Data Analyst\&quot;, \&quot;company\&quot;: \&quot;Kaveri Analytics\&quot;, \&quot;lpa\&quot;: 6.0},\n    {\&quot;title\&quot;: \&quot;Frontend Developer\&quot;, \&quot;company\&quot;: \&quot;PixelCraft\&quot;, \&quot;lpa\&quot;: 7.5},\n    {\&quot;title\&quot;: \&quot;DevOps Engineer\&quot;, \&quot;company\&quot;: \&quot;CloudNest\&quot;, \&quot;lpa\&quot;: 11.0},\n]\n\ndef salary_of(job):\n    return job[\&quot;lpa\&quot;]\n\nfor job in sorted(jobs, key=salary_of):\n    print(job[\&quot;lpa\&quot;], job[\&quot;title\&quot;])&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>job<\/code>, <code>jobs<\/code>.&quot;, &quot;hm&quot;: 308, &quot;hs&quot;: 99, &quot;H&quot;: 563};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

The output is the same. `lambda job: job["lpa"]` is a function, just one without a name, defined in the middle of the call that uses it. Salaries are in lakhs per annum (LPA), the usual way Indian job listings state annual pay, and the companies are invented for the example.

## Lambda syntax

A lambda expression has three parts:

```
lambda parameters : expression
```

The parameters come after the keyword `lambda`, separated by commas if there are several. After the colon comes a single expression, and its value is what the function returns. There is no `return` keyword; the return is implied.

A lambda creates a function object, the same kind of object `def` creates. You can even assign it to a name and call it, which makes the equivalence easy to see:

<!-- widget: fsd-01-07-02 -->
<iframe title="def add_gst(amount):" width="100%" height="545" style="border:0;width:100%;height:545px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;def add_gst(amount):&quot;, &quot;code&quot;: &quot;def add_gst(amount):\n    return amount * 1.18\n\nadd_gst_lambda = lambda amount: amount * 1.18\n\nprint(add_gst(500))\nprint(add_gst_lambda(500))\nprint(type(add_gst_lambda))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define add_gst&quot;, &quot;say&quot;: &quot;Python records a function called <code>add_gst<\/code> that takes <code>amount<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;add_gst&quot;, &quot;function add_gst&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Create add_gst_lambda&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>add_gst_lambda<\/code>.&quot;, &quot;vars&quot;: [[&quot;add_gst&quot;, &quot;function add_gst&quot;, 0, &quot;&quot;], [&quot;add_gst_lambda&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;add_gst&quot;, &quot;function add_gst&quot;, 0, &quot;&quot;], [&quot;add_gst_lambda&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;amount&quot;, &quot;500&quot;, 0, &quot;add_gst()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Inside add_gst: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>amount * 1.18<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;add_gst&quot;, &quot;function add_gst&quot;, 0, &quot;&quot;], [&quot;add_gst_lambda&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;amount&quot;, &quot;500&quot;, 0, &quot;add_gst()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>590.0<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;add_gst&quot;, &quot;function add_gst&quot;, 0, &quot;&quot;], [&quot;add_gst_lambda&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;amount&quot;, &quot;500&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;590.0\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Create add_gst_lambda&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>add_gst_lambda<\/code>.&quot;, &quot;vars&quot;: [[&quot;add_gst&quot;, &quot;function add_gst&quot;, 0, &quot;&quot;], [&quot;add_gst_lambda&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;amount&quot;, &quot;500&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;590.0\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>590.0<\/code> / <code>&amp;lt;class 'function'><\/code>. <code>type<\/code> tells you what kind of value something is.&quot;, &quot;vars&quot;: [[&quot;add_gst&quot;, &quot;function add_gst&quot;, 0, &quot;&quot;], [&quot;add_gst_lambda&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;590.0\n590.0\n<class 'function'>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 310, &quot;hs&quot;: 99, &quot;H&quot;: 545};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

Both are functions and both give the same result. Assigning a lambda to a name, as in the second line, is legal but considered poor style; if a function deserves a name, `def` gives it one properly, along with a place for a docstring and a clearer error message when it fails. Lambdas are meant for the places where a function is passed straight into another function and never needed again.

Lambdas can take more than one parameter, or none:

<!-- widget: fsd-01-07-03 -->
<iframe title="line_total = lambda price, qty: price * qty" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;line_total = lambda price, qty: price * qty&quot;, &quot;code&quot;: &quot;line_total = lambda price, qty: price * qty\ngreeting = lambda: \&quot;Welcome back!\&quot;\nprint(line_total(349, 3))\nprint(greeting())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create line_total&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>line_total<\/code>.&quot;, &quot;vars&quot;: [[&quot;line_total&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Create greeting&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>greeting<\/code>.&quot;, &quot;vars&quot;: [[&quot;line_total&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;greeting&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;line_total&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;greeting&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;price&quot;, &quot;349&quot;, 0, &quot;<lambda>()&quot;], [&quot;qty&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create line_total&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>line_total<\/code>.&quot;, &quot;vars&quot;: [[&quot;line_total&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;greeting&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;price&quot;, &quot;349&quot;, 0, &quot;<lambda>()&quot;], [&quot;qty&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>1047<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;line_total&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;greeting&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;1047\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Create greeting&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>greeting<\/code>.&quot;, &quot;vars&quot;: [[&quot;line_total&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;greeting&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;1047\nWelcome back!\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 207, &quot;hs&quot;: 99, &quot;H&quot;: 458};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

### What a lambda cannot contain

The body of a lambda must be one expression: something that produces a value. Statements such as `if` blocks, `for` loops, assignments and `return` are not allowed.

```python norun
check = lambda x: if x > 0: "positive"
```

```text
SyntaxError: invalid syntax
```

A conditional expression, `a if condition else b`, is an expression rather than a statement, so it is allowed. This is the usual way to put a simple decision inside a lambda.

<!-- widget: fsd-01-07-05 -->
<iframe title="label = lambda lpa: &quot;high&quot; if lpa &gt;= 9 else &quot;sta" width="100%" height="539" style="border:0;width:100%;height:539px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;label = lambda lpa: \&quot;high\&quot; if lpa >= 9 else \&quot;sta&quot;, &quot;code&quot;: &quot;label = lambda lpa: \&quot;high\&quot; if lpa >= 9 else \&quot;standard\&quot;\nprint([label(j[\&quot;lpa\&quot;]) for j in jobs])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create label&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>label<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;9.5&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create label&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>label<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;9.5&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;6.0&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create label&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>label<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;6.0&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;7.5&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create label&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>label<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;7.5&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;11.0&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create label&quot;, &quot;say&quot;: &quot;Python builds a small nameless function and stores it under the name <code>label<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;], [&quot;lpa&quot;, &quot;11.0&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>['high', 'standard', 'standard', 'high']<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;], [&quot;label&quot;, &quot;function <lambda>&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;['high', 'standard', 'standard', 'high']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395156800, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395353344, &quot;&quot;]], &quot;setup&quot;: &quot;jobs = [\n    {\&quot;title\&quot;: \&quot;Backend Developer\&quot;, \&quot;company\&quot;: \&quot;Zenith Labs\&quot;, \&quot;lpa\&quot;: 9.5},\n    {\&quot;title\&quot;: \&quot;Data Analyst\&quot;, \&quot;company\&quot;: \&quot;Kaveri Analytics\&quot;, \&quot;lpa\&quot;: 6.0},\n    {\&quot;title\&quot;: \&quot;Frontend Developer\&quot;, \&quot;company\&quot;: \&quot;PixelCraft\&quot;, \&quot;lpa\&quot;: 7.5},\n    {\&quot;title\&quot;: \&quot;DevOps Engineer\&quot;, \&quot;company\&quot;: \&quot;CloudNest\&quot;, \&quot;lpa\&quot;: 11.0},\n]\n\ndef salary_of(job):\n    return job[\&quot;lpa\&quot;]\n\nfor job in sorted(jobs, key=salary_of):\n    print(job[\&quot;lpa\&quot;], job[\&quot;title\&quot;])&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>job<\/code>, <code>jobs<\/code>.&quot;, &quot;hm&quot;: 284, &quot;hs&quot;: 99, &quot;H&quot;: 539};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

If the logic needs more than one line or more than one condition, that is the signal to write a regular function with `def`.

## Lambdas with sorted

The most common home for a lambda is the `key` argument of `sorted()`, the list method `sort()`, `min()` and `max()`. The `key` function is called once per element, and the elements are then ordered by the values it returns. The elements themselves are not changed.

![The key function tells sorted which part of each item to compare](images/u01-07-sort-by-key.png)

> The key function tells sorted which part of each item to compare

Sorting by a field in reverse order is a matter of adding `reverse=True`:

<!-- widget: fsd-01-07-06 -->
<iframe title="for job in sorted(jobs, key=lambda j: j[&quot;lpa&quot;], " width="100%" height="563" style="border:0;width:100%;height:563px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;for job in sorted(jobs, key=lambda j: j[\&quot;lpa\&quot;], &quot;, &quot;code&quot;: &quot;for job in sorted(jobs, key=lambda j: j[\&quot;lpa\&quot;], reverse=True):\n    print(f'{job[\&quot;lpa\&quot;]:>5}  {job[\&quot;title\&quot;]}')&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4395132224, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395132416, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4395134400, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code> 11.0  DevOps Engineer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4395132224, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>  9.5  Backend Developer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4395132224, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n  9.5  Backend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4395134400, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n  9.5  Backend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>  7.5  Frontend Developer<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4395134400, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n  9.5  Backend Developer\n  7.5  Frontend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>job<\/code> again.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395132416, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n  9.5  Backend Developer\n  7.5  Frontend Developer\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>  6.0  Data Analyst<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395132416, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n  9.5  Backend Developer\n  7.5  Frontend Developer\n  6.0  Data Analyst\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395132416, &quot;&quot;]], &quot;out&quot;: &quot; 11.0  DevOps Engineer\n  9.5  Backend Developer\n  7.5  Frontend Developer\n  6.0  Data Analyst\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427798208, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395133632, &quot;&quot;]], &quot;setup&quot;: &quot;jobs = [\n    {\&quot;title\&quot;: \&quot;Backend Developer\&quot;, \&quot;company\&quot;: \&quot;Zenith Labs\&quot;, \&quot;lpa\&quot;: 9.5},\n    {\&quot;title\&quot;: \&quot;Data Analyst\&quot;, \&quot;company\&quot;: \&quot;Kaveri Analytics\&quot;, \&quot;lpa\&quot;: 6.0},\n    {\&quot;title\&quot;: \&quot;Frontend Developer\&quot;, \&quot;company\&quot;: \&quot;PixelCraft\&quot;, \&quot;lpa\&quot;: 7.5},\n    {\&quot;title\&quot;: \&quot;DevOps Engineer\&quot;, \&quot;company\&quot;: \&quot;CloudNest\&quot;, \&quot;lpa\&quot;: 11.0},\n]\n\ndef salary_of(job):\n    return job[\&quot;lpa\&quot;]\n\nfor job in sorted(jobs, key=salary_of):\n    print(job[\&quot;lpa\&quot;], job[\&quot;title\&quot;])&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>job<\/code>, <code>jobs<\/code>.&quot;, &quot;hm&quot;: 308, &quot;hs&quot;: 99, &quot;H&quot;: 563};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

`min()` and `max()` use the same `key` idea to find the single best element:

<!-- widget: fsd-01-07-07 -->
<iframe title="best = max(jobs, key=lambda j: j[&quot;lpa&quot;])" width="100%" height="586" style="border:0;width:100%;height:586px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;best = max(jobs, key=lambda j: j[\&quot;lpa\&quot;])&quot;, &quot;code&quot;: &quot;best = max(jobs, key=lambda j: j[\&quot;lpa\&quot;])\nprint(best[\&quot;title\&quot;], \&quot;at\&quot;, best[\&quot;company\&quot;])\nshortest_title = min(jobs, key=lambda j: len(j[\&quot;title\&quot;]))\nprint(shortest_title[\&quot;title\&quot;])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in best&quot;, &quot;say&quot;: &quot;Python works out <code>max(jobs, key=lambda j: j['lpa'])<\/code> first, then stores the result under the name <code>best<\/code>. <code>max<\/code> finds the largest value. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4395285312, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in best&quot;, &quot;say&quot;: &quot;Python works out <code>max(jobs, key=lambda j: j['lpa'])<\/code> first, then stores the result under the name <code>best<\/code>. <code>max<\/code> finds the largest value.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395353792, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in best&quot;, &quot;say&quot;: &quot;Python works out <code>max(jobs, key=lambda j: j['lpa'])<\/code> first, then stores the result under the name <code>best<\/code>. <code>max<\/code> finds the largest value.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4427801024, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in best&quot;, &quot;say&quot;: &quot;Python works out <code>max(jobs, key=lambda j: j['lpa'])<\/code> first, then stores the result under the name <code>best<\/code>. <code>max<\/code> finds the largest value.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in best&quot;, &quot;say&quot;: &quot;Python works out <code>max(jobs, key=lambda j: j['lpa'])<\/code> first, then stores the result under the name <code>best<\/code>. <code>max<\/code> finds the largest value.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>DevOps Engineer at CloudNest<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;best&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;]], &quot;out&quot;: &quot;DevOps Engineer at CloudNest\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in shortest_title&quot;, &quot;say&quot;: &quot;Python works out <code>min(jobs, key=lambda j: len(j['title']))<\/code> first, then stores the result under the name <code>shortest_title<\/code>. <code>min<\/code> finds the smallest value. <code>len<\/code> counts how many values or characters something holds. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;best&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4395285312, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;DevOps Engineer at CloudNest\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in shortest_title&quot;, &quot;say&quot;: &quot;Python works out <code>min(jobs, key=lambda j: len(j['title']))<\/code> first, then stores the result under the name <code>shortest_title<\/code>. <code>min<\/code> finds the smallest value. <code>len<\/code> counts how many values or characters something holds.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;best&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395353792, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;DevOps Engineer at CloudNest\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in shortest_title&quot;, &quot;say&quot;: &quot;Python works out <code>min(jobs, key=lambda j: len(j['title']))<\/code> first, then stores the result under the name <code>shortest_title<\/code>. <code>min<\/code> finds the smallest value. <code>len<\/code> counts how many values or characters something holds.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;best&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4427801024, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;DevOps Engineer at CloudNest\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in shortest_title&quot;, &quot;say&quot;: &quot;Python works out <code>min(jobs, key=lambda j: len(j['title']))<\/code> first, then stores the result under the name <code>shortest_title<\/code>. <code>min<\/code> finds the smallest value. <code>len<\/code> counts how many values or characters something holds.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;best&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;DevOps Engineer at CloudNest\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in shortest_title&quot;, &quot;say&quot;: &quot;Python works out <code>min(jobs, key=lambda j: len(j['title']))<\/code> first, then stores the result under the name <code>shortest_title<\/code>. <code>min<\/code> finds the smallest value. <code>len<\/code> counts how many values or characters something holds.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;best&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;DevOps Engineer at CloudNest\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Data Analyst<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;best&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;], [&quot;shortest_title&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395353792, &quot;&quot;]], &quot;out&quot;: &quot;DevOps Engineer at CloudNest\nData Analyst\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4395050816, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4427802112, &quot;&quot;]], &quot;setup&quot;: &quot;jobs = [\n    {\&quot;title\&quot;: \&quot;Backend Developer\&quot;, \&quot;company\&quot;: \&quot;Zenith Labs\&quot;, \&quot;lpa\&quot;: 9.5},\n    {\&quot;title\&quot;: \&quot;Data Analyst\&quot;, \&quot;company\&quot;: \&quot;Kaveri Analytics\&quot;, \&quot;lpa\&quot;: 6.0},\n    {\&quot;title\&quot;: \&quot;Frontend Developer\&quot;, \&quot;company\&quot;: \&quot;PixelCraft\&quot;, \&quot;lpa\&quot;: 7.5},\n    {\&quot;title\&quot;: \&quot;DevOps Engineer\&quot;, \&quot;company\&quot;: \&quot;CloudNest\&quot;, \&quot;lpa\&quot;: 11.0},\n]\n\ndef salary_of(job):\n    return job[\&quot;lpa\&quot;]\n\nfor job in sorted(jobs, key=salary_of):\n    print(job[\&quot;lpa\&quot;], job[\&quot;title\&quot;])&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>job<\/code>, <code>jobs<\/code>.&quot;, &quot;hm&quot;: 308, &quot;hs&quot;: 122, &quot;H&quot;: 586};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

### Sorting by more than one field

When two elements tie on the first field, you often want a second field to break the tie. If the key function returns a tuple, Python compares tuples element by element: first the first elements, and only if they are equal, the second elements, and so on.

Here is a list of students applying to a placement drive, to be sorted by CGPA from highest to lowest, with ties broken alphabetically by name:

<!-- widget: fsd-01-07-08 -->
<iframe title="applicants = [" width="100%" height="649" style="border:0;width:100%;height:649px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;applicants = [&quot;, &quot;code&quot;: &quot;applicants = [\n    (\&quot;Meera\&quot;, 8.7),\n    (\&quot;Arjun\&quot;, 9.1),\n    (\&quot;Kiran\&quot;, 8.7),\n    (\&quot;Sana\&quot;, 9.1),\n    (\&quot;Dev\&quot;, 7.9),\n]\nranked = sorted(applicants, key=lambda a: (-a[1], a[0]))\nfor name, cgpa in ranked:\n    print(cgpa, name)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 7, &quot;title&quot;: &quot;Create applicants&quot;, &quot;say&quot;: &quot;Python builds a list of 5 values and stores it under the name <code>applicants<\/code>.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Store a result in ranked&quot;, &quot;say&quot;: &quot;Python works out <code>sorted(applicants, key=lambda a: (-a[1], a[0]))<\/code> first, then stores the result under the name <code>ranked<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;a&quot;, &quot;('Meera', 8.7)&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Store a result in ranked&quot;, &quot;say&quot;: &quot;Python works out <code>sorted(applicants, key=lambda a: (-a[1], a[0]))<\/code> first, then stores the result under the name <code>ranked<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;a&quot;, &quot;('Arjun', 9.1)&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Store a result in ranked&quot;, &quot;say&quot;: &quot;Python works out <code>sorted(applicants, key=lambda a: (-a[1], a[0]))<\/code> first, then stores the result under the name <code>ranked<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;a&quot;, &quot;('Kiran', 8.7)&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Store a result in ranked&quot;, &quot;say&quot;: &quot;Python works out <code>sorted(applicants, key=lambda a: (-a[1], a[0]))<\/code> first, then stores the result under the name <code>ranked<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;a&quot;, &quot;('Sana', 9.1)&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Store a result in ranked&quot;, &quot;say&quot;: &quot;Python works out <code>sorted(applicants, key=lambda a: (-a[1], a[0]))<\/code> first, then stores the result under the name <code>ranked<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;a&quot;, &quot;('Dev', 7.9)&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Store a result in ranked&quot;, &quot;say&quot;: &quot;Python works out <code>sorted(applicants, key=lambda a: (-a[1], a[0]))<\/code> first, then stores the result under the name <code>ranked<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;a&quot;, &quot;('Dev', 7.9)&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Start a for loop&quot;, &quot;say&quot;: &quot;A <code>for<\/code> loop goes through <code>ranked<\/code> one value at a time and stores each in <code>(name, cgpa)<\/code>. The indented lines below run once per value.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Arjun'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;9.1&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>9.1 Arjun<\/code>.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Arjun'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;9.1&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>(name, cgpa)<\/code> again.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Sana'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;9.1&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>9.1 Sana<\/code>.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Sana'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;9.1&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>(name, cgpa)<\/code> again.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Kiran'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>8.7 Kiran<\/code>.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Kiran'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n8.7 Kiran\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>(name, cgpa)<\/code> again.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n8.7 Kiran\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>8.7 Meera<\/code>.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n8.7 Kiran\n8.7 Meera\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>(name, cgpa)<\/code> again.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Dev'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;7.9&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n8.7 Kiran\n8.7 Meera\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>7.9 Dev<\/code>.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Dev'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;7.9&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n8.7 Kiran\n8.7 Meera\n7.9 Dev\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;applicants&quot;, &quot;[('Meera', 8.7), ('Arjun', 9.1), ('Kiran', 8.7), ('Sana', 9.1), ('Dev\u2026&quot;, 4427783360, &quot;&quot;], [&quot;ranked&quot;, &quot;[('Arjun', 9.1), ('Sana', 9.1), ('Kiran', 8.7), ('Meera', 8.7), ('Dev\u2026&quot;, 4427782336, &quot;&quot;], [&quot;name&quot;, &quot;'Dev'&quot;, 0, &quot;&quot;], [&quot;cgpa&quot;, &quot;7.9&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;9.1 Arjun\n9.1 Sana\n8.7 Kiran\n8.7 Meera\n7.9 Dev\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 391, &quot;hs&quot;: 122, &quot;H&quot;: 649};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

The minus sign on the CGPA makes higher CGPAs sort first, while the name still sorts A to Z. Arjun and Sana tie at 9.1 and appear alphabetically, as do Kiran and Meera at 8.7. This trick works because CGPA is a number; you cannot negate a string, which is why the reverse ordering is applied to the number rather than by setting `reverse=True`, which would have reversed both fields.

Sorting strings can also give surprising results, because Python compares strings by character codes, and every upper-case letter comes before every lower-case one. A key function fixes this by sorting on a lower-cased copy:

<!-- widget: fsd-01-07-09 -->
<iframe title="cities = [&quot;hyderabad&quot;, &quot;Bengaluru&quot;, &quot;chennai&quot;, &quot;" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;cities = [\&quot;hyderabad\&quot;, \&quot;Bengaluru\&quot;, \&quot;chennai\&quot;, \&quot;&quot;, &quot;code&quot;: &quot;cities = [\&quot;hyderabad\&quot;, \&quot;Bengaluru\&quot;, \&quot;chennai\&quot;, \&quot;Delhi\&quot;, \&quot;mumbai\&quot;]\nprint(sorted(cities))\nprint(sorted(cities, key=lambda c: c.lower()))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create cities&quot;, &quot;say&quot;: &quot;Python builds a list of 5 values and stores it under the name <code>cities<\/code>.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;]], &quot;out&quot;: &quot;['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>sorted<\/code> builds a new, sorted list and leaves the original alone. <code>lower<\/code> makes every letter small. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;], [&quot;c&quot;, &quot;'hyderabad'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>sorted<\/code> builds a new, sorted list and leaves the original alone. <code>lower<\/code> makes every letter small.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;], [&quot;c&quot;, &quot;'Bengaluru'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>sorted<\/code> builds a new, sorted list and leaves the original alone. <code>lower<\/code> makes every letter small.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;], [&quot;c&quot;, &quot;'chennai'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>sorted<\/code> builds a new, sorted list and leaves the original alone. <code>lower<\/code> makes every letter small.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;], [&quot;c&quot;, &quot;'Delhi'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>sorted<\/code> builds a new, sorted list and leaves the original alone. <code>lower<\/code> makes every letter small.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;], [&quot;c&quot;, &quot;'mumbai'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>['Bengaluru', 'chennai', 'Delhi', 'hyderabad', 'mumbai']<\/code>. <code>sorted<\/code> builds a new, sorted list and leaves the original alone. <code>lower<\/code> makes every letter small.&quot;, &quot;vars&quot;: [[&quot;cities&quot;, &quot;['hyderabad', 'Bengaluru', 'chennai', 'Delhi', 'mumbai']&quot;, 4427806912, &quot;&quot;]], &quot;out&quot;: &quot;['Bengaluru', 'Delhi', 'chennai', 'hyderabad', 'mumbai']\n['Bengaluru', 'chennai', 'Delhi', 'hyderabad', 'mumbai']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 186, &quot;hs&quot;: 122, &quot;H&quot;: 458};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

In the first result the two capitalised cities jump to the front. The second sorts as a person would expect. Since `str.lower` is already a function, `key=str.lower` works just as well; a lambda is only needed when the rule is not already available as a function.

## Lambdas with map

`map(function, collection)` applies a function to every element of a collection and gives back the results. It returns a `map` object, which produces its values one at a time when you loop over it; wrapping it in `list()` collects them all.

![map changes every item while filter keeps only the items that pass a test](images/u01-07-map-filter-pipeline.png)

> map changes every item while filter keeps only the items that pass a test

<!-- widget: fsd-01-07-10 -->
<iframe title="prices_inr = [199, 549, 1299, 89]" width="100%" height="465" style="border:0;width:100%;height:465px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;prices_inr = [199, 549, 1299, 89]&quot;, &quot;code&quot;: &quot;prices_inr = [199, 549, 1299, 89]\nwith_gst = map(lambda p: round(p * 1.18, 2), prices_inr)\nprint(with_gst)\nprint(list(with_gst))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create prices_inr&quot;, &quot;say&quot;: &quot;Python builds a list of 4 values and stores it under the name <code>prices_inr<\/code>.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in with_gst&quot;, &quot;say&quot;: &quot;Python works out <code>map(lambda p: round(p * 1.18, 2), prices_inr)<\/code> first, then stores the result under the name <code>with_gst<\/code>. <code>map<\/code> applies a function to every value. <code>round<\/code> rounds a number to the given number of decimal places.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;], [&quot;with_gst&quot;, &quot;map object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>&amp;lt;map object at 0x105efc070><\/code>.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;], [&quot;with_gst&quot;, &quot;map object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;<map object at 0x105efc070>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;], [&quot;with_gst&quot;, &quot;map object&quot;, 0, &quot;&quot;], [&quot;p&quot;, &quot;199&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;<map object at 0x105efc070>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in with_gst&quot;, &quot;say&quot;: &quot;Python works out <code>map(lambda p: round(p * 1.18, 2), prices_inr)<\/code> first, then stores the result under the name <code>with_gst<\/code>. <code>map<\/code> applies a function to every value. <code>round<\/code> rounds a number to the given number of decimal places.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;], [&quot;with_gst&quot;, &quot;map object&quot;, 0, &quot;&quot;], [&quot;p&quot;, &quot;549&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;<map object at 0x105efc070>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in with_gst&quot;, &quot;say&quot;: &quot;Python works out <code>map(lambda p: round(p * 1.18, 2), prices_inr)<\/code> first, then stores the result under the name <code>with_gst<\/code>. <code>map<\/code> applies a function to every value. <code>round<\/code> rounds a number to the given number of decimal places.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;], [&quot;with_gst&quot;, &quot;map object&quot;, 0, &quot;&quot;], [&quot;p&quot;, &quot;1299&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;<map object at 0x105efc070>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in with_gst&quot;, &quot;say&quot;: &quot;Python works out <code>map(lambda p: round(p * 1.18, 2), prices_inr)<\/code> first, then stores the result under the name <code>with_gst<\/code>. <code>map<\/code> applies a function to every value. <code>round<\/code> rounds a number to the given number of decimal places.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;], [&quot;with_gst&quot;, &quot;map object&quot;, 0, &quot;&quot;], [&quot;p&quot;, &quot;89&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;<map object at 0x105efc070>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in with_gst&quot;, &quot;say&quot;: &quot;Python works out <code>map(lambda p: round(p * 1.18, 2), prices_inr)<\/code> first, then stores the result under the name <code>with_gst<\/code>. <code>map<\/code> applies a function to every value. <code>round<\/code> rounds a number to the given number of decimal places.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4395262336, &quot;&quot;], [&quot;with_gst&quot;, &quot;map object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;<map object at 0x105efc070>\n[234.82, 647.82, 1532.82, 105.02]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 207, &quot;hs&quot;: 122, &quot;H&quot;: 465};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

The first `print` shows only that a map object exists; it has not computed anything yet. The values appear when `list()` asks for them. A map object can be consumed only once, so calling `list()` on it again would give an empty list.

`map` can take several collections at once, passing one element from each to a function with that many parameters:

<!-- widget: fsd-01-07-11 -->
<iframe title="prices = [299, 65, 120]" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;prices = [299, 65, 120]&quot;, &quot;code&quot;: &quot;prices = [299, 65, 120]\nquantities = [1, 2, 3]\nprint(list(map(lambda p, q: p * q, prices, quantities)))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create prices&quot;, &quot;say&quot;: &quot;Python builds a list of 3 values and stores it under the name <code>prices<\/code>.&quot;, &quot;vars&quot;: [[&quot;prices&quot;, &quot;[299, 65, 120]&quot;, 4395354432, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Create quantities&quot;, &quot;say&quot;: &quot;Python builds a list of 3 values and stores it under the name <code>quantities<\/code>.&quot;, &quot;vars&quot;: [[&quot;prices&quot;, &quot;[299, 65, 120]&quot;, 4395354432, &quot;&quot;], [&quot;quantities&quot;, &quot;[1, 2, 3]&quot;, 4395072640, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;prices&quot;, &quot;[299, 65, 120]&quot;, 4395354432, &quot;&quot;], [&quot;quantities&quot;, &quot;[1, 2, 3]&quot;, 4395072640, &quot;&quot;], [&quot;p&quot;, &quot;299&quot;, 0, &quot;<lambda>()&quot;], [&quot;q&quot;, &quot;1&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;prices&quot;, &quot;[299, 65, 120]&quot;, 4395354432, &quot;&quot;], [&quot;quantities&quot;, &quot;[1, 2, 3]&quot;, 4395072640, &quot;&quot;], [&quot;p&quot;, &quot;65&quot;, 0, &quot;<lambda>()&quot;], [&quot;q&quot;, &quot;2&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;prices&quot;, &quot;[299, 65, 120]&quot;, 4395354432, &quot;&quot;], [&quot;quantities&quot;, &quot;[1, 2, 3]&quot;, 4395072640, &quot;&quot;], [&quot;p&quot;, &quot;120&quot;, 0, &quot;<lambda>()&quot;], [&quot;q&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[299, 130, 360]<\/code>. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;prices&quot;, &quot;[299, 65, 120]&quot;, 4395354432, &quot;&quot;], [&quot;quantities&quot;, &quot;[1, 2, 3]&quot;, 4395072640, &quot;&quot;]], &quot;out&quot;: &quot;[299, 130, 360]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 175, &quot;hs&quot;: 122, &quot;H&quot;: 458};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

## Lambdas with filter

`filter(function, collection)` keeps only the elements for which the function returns a true value. Like `map`, it returns a lazy object.

<!-- widget: fsd-01-07-12 -->
<iframe title="jobs_above_8 = filter(lambda j: j[&quot;lpa&quot;] &gt; 8, jo" width="100%" height="609" style="border:0;width:100%;height:609px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;jobs_above_8 = filter(lambda j: j[\&quot;lpa\&quot;] > 8, jo&quot;, &quot;code&quot;: &quot;jobs_above_8 = filter(lambda j: j[\&quot;lpa\&quot;] > 8, jobs)\nprint([j[\&quot;title\&quot;] for j in jobs_above_8])\n\npincodes = [\&quot;500081\&quot;, \&quot;5000\&quot;, \&quot;500032\&quot;, \&quot;abc123\&quot;, \&quot;560001\&quot;]\nvalid = list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))\nprint(valid)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in jobs_above_8&quot;, &quot;say&quot;: &quot;Python works out <code>filter(lambda j: j['lpa'] > 8, jobs)<\/code> first, then stores the result under the name <code>jobs_above_8<\/code>. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;.0&quot;, &quot;filter object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4395335744, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in jobs_above_8&quot;, &quot;say&quot;: &quot;Python works out <code>filter(lambda j: j['lpa'] > 8, jobs)<\/code> first, then stores the result under the name <code>jobs_above_8<\/code>. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}&quot;, 4395335744, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Data Analyst', 'company': 'Kaveri Analytics', 'lpa': 6.0}&quot;, 4395338368, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in jobs_above_8&quot;, &quot;say&quot;: &quot;Python works out <code>filter(lambda j: j['lpa'] > 8, jobs)<\/code> first, then stores the result under the name <code>jobs_above_8<\/code>. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'Frontend Developer', 'company': 'PixelCraft', 'lpa': 7.5}&quot;, 4395336320, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in jobs_above_8&quot;, &quot;say&quot;: &quot;Python works out <code>filter(lambda j: j['lpa'] > 8, jobs)<\/code> first, then stores the result under the name <code>jobs_above_8<\/code>. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in jobs_above_8&quot;, &quot;say&quot;: &quot;Python works out <code>filter(lambda j: j['lpa'] > 8, jobs)<\/code> first, then stores the result under the name <code>jobs_above_8<\/code>. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;.0&quot;, &quot;filter object&quot;, 0, &quot;<listcomp>()&quot;], [&quot;j&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Create pincodes&quot;, &quot;say&quot;: &quot;Python builds a list of 5 values and stores it under the name <code>pincodes<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in valid&quot;, &quot;say&quot;: &quot;Python works out <code>list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))<\/code> first, then stores the result under the name <code>valid<\/code>. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test. <code>isdigit<\/code> checks whether the text is only digits. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;], [&quot;p&quot;, &quot;'500081'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in valid&quot;, &quot;say&quot;: &quot;Python works out <code>list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))<\/code> first, then stores the result under the name <code>valid<\/code>. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test. <code>isdigit<\/code> checks whether the text is only digits.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;], [&quot;p&quot;, &quot;'5000'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in valid&quot;, &quot;say&quot;: &quot;Python works out <code>list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))<\/code> first, then stores the result under the name <code>valid<\/code>. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test. <code>isdigit<\/code> checks whether the text is only digits.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;], [&quot;p&quot;, &quot;'500032'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in valid&quot;, &quot;say&quot;: &quot;Python works out <code>list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))<\/code> first, then stores the result under the name <code>valid<\/code>. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test. <code>isdigit<\/code> checks whether the text is only digits.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;], [&quot;p&quot;, &quot;'abc123'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in valid&quot;, &quot;say&quot;: &quot;Python works out <code>list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))<\/code> first, then stores the result under the name <code>valid<\/code>. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test. <code>isdigit<\/code> checks whether the text is only digits.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;], [&quot;p&quot;, &quot;'560001'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in valid&quot;, &quot;say&quot;: &quot;Python works out <code>list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))<\/code> first, then stores the result under the name <code>valid<\/code>. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test. <code>isdigit<\/code> checks whether the text is only digits.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;], [&quot;p&quot;, &quot;'560001'&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>['500081', '500032', '560001']<\/code>.&quot;, &quot;vars&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;], [&quot;jobs_above_8&quot;, &quot;filter object&quot;, 0, &quot;&quot;], [&quot;pincodes&quot;, &quot;['500081', '5000', '500032', 'abc123', '560001']&quot;, 4395343424, &quot;&quot;], [&quot;valid&quot;, &quot;['500081', '500032', '560001']&quot;, 4395158336, &quot;&quot;]], &quot;out&quot;: &quot;['Backend Developer', 'DevOps Engineer']\n['500081', '500032', '560001']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;jobs&quot;, &quot;[{'title': 'Backend Developer', 'company': 'Zenith Labs', 'lpa': 9.5}\u2026&quot;, 4427839808, &quot;&quot;], [&quot;salary_of&quot;, &quot;function salary_of&quot;, 0, &quot;&quot;], [&quot;job&quot;, &quot;{'title': 'DevOps Engineer', 'company': 'CloudNest', 'lpa': 11.0}&quot;, 4395336512, &quot;&quot;]], &quot;setup&quot;: &quot;jobs = [\n    {\&quot;title\&quot;: \&quot;Backend Developer\&quot;, \&quot;company\&quot;: \&quot;Zenith Labs\&quot;, \&quot;lpa\&quot;: 9.5},\n    {\&quot;title\&quot;: \&quot;Data Analyst\&quot;, \&quot;company\&quot;: \&quot;Kaveri Analytics\&quot;, \&quot;lpa\&quot;: 6.0},\n    {\&quot;title\&quot;: \&quot;Frontend Developer\&quot;, \&quot;company\&quot;: \&quot;PixelCraft\&quot;, \&quot;lpa\&quot;: 7.5},\n    {\&quot;title\&quot;: \&quot;DevOps Engineer\&quot;, \&quot;company\&quot;: \&quot;CloudNest\&quot;, \&quot;lpa\&quot;: 11.0},\n]\n\ndef salary_of(job):\n    return job[\&quot;lpa\&quot;]\n\nfor job in sorted(jobs, key=salary_of):\n    print(job[\&quot;lpa\&quot;], job[\&quot;title\&quot;])&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>job<\/code>, <code>jobs<\/code>.&quot;, &quot;hm&quot;: 308, &quot;hs&quot;: 145, &quot;H&quot;: 609};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

The second example is a small taste of form validation: an Indian PIN code is exactly six digits, so the filter keeps the three entries that match and drops the rest.

## Lambda, map and filter or a comprehension?

Everything `map` and `filter` do with a lambda can also be written as a comprehension, and most Python programmers find the comprehension easier to read, because it does not need the extra `lambda` keyword and reads left to right:

<!-- widget: fsd-01-07-13 -->
<iframe title="prices_inr = [199, 549, 1299, 89]" width="100%" height="525" style="border:0;width:100%;height:525px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;prices_inr = [199, 549, 1299, 89]&quot;, &quot;code&quot;: &quot;prices_inr = [199, 549, 1299, 89]\nprint(list(map(lambda p: p * 2, prices_inr)))\nprint([p * 2 for p in prices_inr])\nprint(list(filter(lambda p: p > 200, prices_inr)))\nprint([p for p in prices_inr if p > 200])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create prices_inr&quot;, &quot;say&quot;: &quot;Python builds a list of 4 values and stores it under the name <code>prices_inr<\/code>.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;199&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;549&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;1299&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;89&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;89&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[398, 1098, 2598, 178]<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[398, 1098, 2598, 178]<\/code>. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;199&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n[398, 1098, 2598, 178]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;549&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n[398, 1098, 2598, 178]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;1299&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n[398, 1098, 2598, 178]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;89&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n[398, 1098, 2598, 178]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>list<\/code> builds a list from the values it is given. <code>filter<\/code> keeps only the values that pass a test.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;p&quot;, &quot;89&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n[398, 1098, 2598, 178]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[549, 1299]<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n[398, 1098, 2598, 178]\n[549, 1299]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[549, 1299]<\/code>.&quot;, &quot;vars&quot;: [[&quot;prices_inr&quot;, &quot;[199, 549, 1299, 89]&quot;, 4428444736, &quot;&quot;]], &quot;out&quot;: &quot;[398, 1098, 2598, 178]\n[398, 1098, 2598, 178]\n[549, 1299]\n[549, 1299]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 267, &quot;hs&quot;: 122, &quot;H&quot;: 525};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

A sensible division of labour:

| Situation | Clearest choice |
|---|---|
| Sort, min or max by a field or computed value | `key=lambda ...` |
| Transform or filter a list into a new list | A comprehension |
| Apply a function that already has a name, such as `str.upper` or `int` | `map(str.upper, names)` is fine |
| Logic with several steps, conditions or a need for a docstring | A named function with `def` |

The third row deserves an example, because it shows where `map` stays neat. Form data and query strings arrive as text, and converting a list of text numbers to integers is a one-word job when the function already exists:

<!-- widget: fsd-01-07-14 -->
<iframe title="query_ids = &quot;12,45,7,103&quot;.split(&quot;,&quot;)" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;query_ids = \&quot;12,45,7,103\&quot;.split(\&quot;,\&quot;)&quot;, &quot;code&quot;: &quot;query_ids = \&quot;12,45,7,103\&quot;.split(\&quot;,\&quot;)\nprint(query_ids)\nprint(list(map(int, query_ids)))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in query_ids&quot;, &quot;say&quot;: &quot;Python works out <code>'12,45,7,103'.split(',')<\/code> first, then stores the result under the name <code>query_ids<\/code>. <code>split<\/code> breaks text into a list of pieces.&quot;, &quot;vars&quot;: [[&quot;query_ids&quot;, &quot;['12', '45', '7', '103']&quot;, 4428547648, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>['12', '45', '7', '103']<\/code>.&quot;, &quot;vars&quot;: [[&quot;query_ids&quot;, &quot;['12', '45', '7', '103']&quot;, 4428547648, &quot;&quot;]], &quot;out&quot;: &quot;['12', '45', '7', '103']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[12, 45, 7, 103]<\/code>. <code>list<\/code> builds a list from the values it is given. <code>map<\/code> applies a function to every value.&quot;, &quot;vars&quot;: [[&quot;query_ids&quot;, &quot;['12', '45', '7', '103']&quot;, 4428547648, &quot;&quot;]], &quot;out&quot;: &quot;['12', '45', '7', '103']\n[12, 45, 7, 103]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 186, &quot;hs&quot;: 100, &quot;H&quot;: 458};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

No lambda is needed here: `int` is itself a function and can be passed directly. Recognising when a lambda would only wrap an existing function, as in `lambda s: int(s)`, and passing the function itself instead, is a small sign of fluent Python.

## A lambda captures names, not values

A lambda that refers to a variable from outside looks up that variable's value when the lambda is called, not when it is created. This rarely matters, but it produces one well-known puzzle when lambdas are created in a loop:

<!-- widget: fsd-01-07-15 -->
<iframe title="multipliers = [lambda x: x * n for n in [1, 2, 3" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;multipliers = [lambda x: x * n for n in [1, 2, 3&quot;, &quot;code&quot;: &quot;multipliers = [lambda x: x * n for n in [1, 2, 3]]\nprint([m(10) for m in multipliers])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;.0&quot;, &quot;tuple_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;.0&quot;, &quot;tuple_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[30, 30, 30]<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4395069568, &quot;&quot;]], &quot;out&quot;: &quot;[30, 30, 30]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 188, &quot;hs&quot;: 122, &quot;H&quot;: 458};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

You might expect 10, 20 and 30, but all three lambdas look up `n` when they are called, and by then the loop has finished with `n` equal to 3. The usual fix is to bind the current value as a default argument, because defaults are evaluated when the function is created:

<!-- widget: fsd-01-07-16 -->
<iframe title="multipliers = [lambda x, n=n: x * n for n in [1," width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;multipliers = [lambda x, n=n: x * n for n in [1,&quot;, &quot;code&quot;: &quot;multipliers = [lambda x, n=n: x * n for n in [1, 2, 3]]\nprint([m(10) for m in multipliers])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;.0&quot;, &quot;tuple_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;.0&quot;, &quot;tuple_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;1&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;1&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;2&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;2&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Create multipliers&quot;, &quot;say&quot;: &quot;Python builds a new list built by a comprehension and stores it under the name <code>multipliers<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;], [&quot;x&quot;, &quot;10&quot;, 0, &quot;<lambda>()&quot;], [&quot;n&quot;, &quot;3&quot;, 0, &quot;<lambda>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[10, 20, 30]<\/code>.&quot;, &quot;vars&quot;: [[&quot;multipliers&quot;, &quot;[<function <listcomp>.<lambda> at 0x105f76ee0>, <function <listcomp>.\u2026&quot;, 4427786304, &quot;&quot;]], &quot;out&quot;: &quot;[10, 20, 30]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 194, &quot;hs&quot;: 122, &quot;H&quot;: 458};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-01-07-revise -->
<iframe title="Practice: Lambda Functions" width="100%" height="596" style="border:0;width:100%;height:596px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Lambda Functions&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Sort by salary&quot;, &quot;story&quot;: &quot;A job portal lists openings as dictionaries and sorts them by salary.&quot;, &quot;ask&quot;: &quot;Write `by_salary(jobs)` that returns the jobs sorted from highest to lowest `'salary'` using `sorted` with a lambda.&quot;, &quot;starter&quot;: &quot;def by_salary(jobs):\n    pass&quot;, &quot;solution&quot;: &quot;def by_salary(jobs):\n    return sorted(jobs, key=lambda j: j['salary'], reverse=True)&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;by_salary([{'t':'A','salary':5},{'t':'B','salary':9}])&quot;, &quot;expect&quot;: [{&quot;t&quot;: &quot;B&quot;, &quot;salary&quot;: 9}, {&quot;t&quot;: &quot;A&quot;, &quot;salary&quot;: 5}]}], &quot;hint&quot;: &quot;`key=` takes a small function that says what to sort by.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Sort by two things&quot;, &quot;story&quot;: &quot;Sort students by branch, and inside each branch by marks with the highest first.&quot;, &quot;ask&quot;: &quot;Write `rank(students)` where each student is `(name, branch, marks)`; return them sorted by branch, then marks descending.&quot;, &quot;starter&quot;: &quot;def rank(students):\n    pass&quot;, &quot;solution&quot;: &quot;def rank(students):\n    return sorted(students, key=lambda s: (s[1], -s[2]))&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;rank([('A','ECE',70),('B','CSE',60),('C','CSE',90)])&quot;, &quot;expect&quot;: [[&quot;C&quot;, &quot;CSE&quot;, 90], [&quot;B&quot;, &quot;CSE&quot;, 60], [&quot;A&quot;, &quot;ECE&quot;, 70]]}], &quot;hint&quot;: &quot;A tuple key sorts by the first item, then the second.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Apply a rule with map&quot;, &quot;story&quot;: &quot;Every price needs a 10% discount.&quot;, &quot;ask&quot;: &quot;Write `discount(prices)` that returns the discounted prices as a list, using `map` and a lambda.&quot;, &quot;starter&quot;: &quot;def discount(prices):\n    pass&quot;, &quot;solution&quot;: &quot;def discount(prices):\n    return list(map(lambda p: p * 0.9, prices))&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;discount([100,200])&quot;, &quot;expect&quot;: [90.0, 180.0]}], &quot;hint&quot;: &quot;`map(function, items)` applies the function to every item; wrap it in `list()`.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
