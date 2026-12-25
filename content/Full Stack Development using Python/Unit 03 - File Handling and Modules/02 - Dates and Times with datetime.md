## Why "23/11/2026" is not good enough

A movie-ticket app needs to answer questions like these: is the show in the past or the future? How many minutes until it starts? Was the booking made within the 24-hour cancellation window? Which bookings happened last week?

Dates and times appear in nearly every real application, for bookings, deadlines, log entries and reports. Handling them as plain text leads to wrong sorting and wrong arithmetic, which is why Python has a dedicated type for them. Django stores and displays dates the same way, so the ideas here carry straight into your models and templates.

![A date written as text can be read two ways, a datetime object cannot](images/u03-02-ambiguous-date.png)

> A date written as text can be read two ways, a datetime object cannot

If dates are kept as strings such as `"23/11/2026 18:45"`, none of these questions has an easy answer. Strings compare letter by letter, so `"09/12/2026"` sorts before `"23/11/2026"` even though December comes after November. There is no way to subtract two strings to get a number of minutes. And "23/11/2026" means 23 November in India but is nonsense in the United States, where the month comes first.

Python's `datetime` module provides proper date and time objects. They know the calendar (how many days are in February 2028, what comes after 31 December), they compare correctly, and subtracting one from another gives a duration. Every web framework stores timestamps this way: when a user registers, when an order is placed, when a password reset link expires.

## Creating dates and times

The module has three main classes: `date` for a calendar date, `time` for a time of day, and `datetime` for both together. You create them by passing the parts as numbers, largest unit first.

<!-- widget: fsd-03-02-00 -->
<iframe title="from datetime import date, time, datetime" width="100%" height="647" style="border:0;width:100%;height:647px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;from datetime import date, time, datetime&quot;, &quot;code&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;ImportFrom&quot;, &quot;say&quot;: &quot;<code>from datetime import date, time, datetime<\/code> loads named tools from a module.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in exam_day&quot;, &quot;say&quot;: &quot;Python works out <code>date(2026, 12, 14)<\/code> first, then stores the result under the name <code>exam_day<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store a result in show_time&quot;, &quot;say&quot;: &quot;Python works out <code>time(18, 45)<\/code> first, then stores the result under the name <code>show_time<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in show&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 28, 18, 45)<\/code> first, then stores the result under the name <code>show<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-12-14<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-12-14\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>18:45:00<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-12-14\n18:45:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-11-28 18:45:00<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-12-14\n18:45:00\n2026-11-28 18:45:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026 11 28 18 45<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-12-14\n18:45:00\n2026-11-28 18:45:00\n2026 11 28 18 45\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Saturday<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-12-14\n18:45:00\n2026-11-28 18:45:00\n2026 11 28 18 45\nSaturday\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 412, &quot;hs&quot;: 99, &quot;H&quot;: 647};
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

Printing a date gives the ISO format: year, month and day separated by hyphens, and for a `datetime`, the time after a space. This is the international standard (ISO 8601) and the format databases and APIs use, because it is unambiguous and sorts correctly as text. Each part is available as an attribute, and the last line asks for the weekday name, which is computed from the calendar.

Invalid dates are rejected immediately, which is one more advantage over plain strings:

<!-- widget: fsd-03-02-01 -->
<iframe title="date(2026, 2, 30)" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;date(2026, 2, 30)&quot;, &quot;code&quot;: &quot;date(2026, 2, 30)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>date(2026, 2, 30)<\/code>. This line raises an error, so the program stops here and Python prints the error message.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Traceback (most recent call last):\n  ...\nValueError: day is out of range for month\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null, &quot;error&quot;: true}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 189, &quot;hs&quot;: 77, &quot;H&quot;: 458};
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

`date.today()` and `datetime.now()` give the current date and the current date and time from the computer's clock. Their output will be different every time you run them, so the values below are only an example.

```python norun
print(date.today())
print(datetime.now())
```

```text
2026-11-23
2026-11-23 16:07:02.155439
```

The long tail after the seconds is microseconds. Because `now()` changes every moment, the rest of the examples use fixed datetimes so the outputs can be checked.

## Formatting with strftime

`strftime()` (read it as "string format time") turns a date or datetime into text in any layout you choose. The layout is a string in which special codes, each starting with `%`, are replaced by parts of the date.

![strftime turns a datetime into text using format codes](images/u03-02-strftime-codes.png)

> strftime turns a datetime into text using format codes

| Code | Meaning | Example for 28 Nov 2026, 18:45 |
|---|---|---|
| `%d` | Day of month, two digits | `28` |
| `%m` | Month number, two digits | `11` |
| `%b` / `%B` | Short / full month name | `Nov` / `November` |
| `%Y` / `%y` | Four-digit / two-digit year | `2026` / `26` |
| `%a` / `%A` | Short / full weekday name | `Sat` / `Saturday` |
| `%H` | Hour, 24-hour clock | `18` |
| `%I` | Hour, 12-hour clock | `06` |
| `%M` | Minute | `45` |
| `%S` | Second | `00` |
| `%p` | AM or PM | `PM` |

<!-- widget: fsd-03-02-03 -->
<iframe title="show = datetime(2026, 11, 28, 18, 45)" width="100%" height="540" style="border:0;width:100%;height:540px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;show = datetime(2026, 11, 28, 18, 45)&quot;, &quot;code&quot;: &quot;show = datetime(2026, 11, 28, 18, 45)\nprint(show.strftime(\&quot;%d/%m/%Y\&quot;))\nprint(show.strftime(\&quot;%d %b %Y, %I:%M %p\&quot;))\nprint(show.strftime(\&quot;%A, %d %B\&quot;))\nprint(show.strftime(\&quot;%Y-%m-%d %H:%M:%S\&quot;))\nprint(f\&quot;Show starts {show:%I:%M %p} on {show:%a %d %b}\&quot;)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in show&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 28, 18, 45)<\/code> first, then stores the result under the name <code>show<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>28/11/2026<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;28/11/2026\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>28 Nov 2026, 06:45 PM<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;28/11/2026\n28 Nov 2026, 06:45 PM\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Saturday, 28 November<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;28/11/2026\n28 Nov 2026, 06:45 PM\nSaturday, 28 November\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-11-28 18:45:00<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;28/11/2026\n28 Nov 2026, 06:45 PM\nSaturday, 28 November\n2026-11-28 18:45:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Show starts 06:45 PM on Sat 28 Nov<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;28/11/2026\n28 Nov 2026, 06:45 PM\nSaturday, 28 November\n2026-11-28 18:45:00\nShow starts 06:45 PM on Sat 28 Nov\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 307, &quot;hs&quot;: 77, &quot;H&quot;: 540};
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

The last line shows that the same codes work inside an f-string after a colon, which is often more convenient. A good habit is to store and exchange dates in ISO format and convert to friendly formats such as `28 Nov 2026, 06:45 PM` only when showing them to people.

## Parsing with strptime

The reverse job, turning text into a datetime, is `datetime.strptime()` ("string parse time"). You give it the text and a format string describing exactly how the text is laid out, using the same codes.

![strptime reads text into a datetime when the format matches the text](images/u03-02-strptime-parse.png)

> strptime reads text into a datetime when the format matches the text

<!-- widget: fsd-03-02-04 -->
<iframe title="booking = datetime.strptime(&quot;23/11/2026 09:30&quot;, " width="100%" height="546" style="border:0;width:100%;height:546px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;booking = datetime.strptime(\&quot;23/11/2026 09:30\&quot;, &quot;, &quot;code&quot;: &quot;booking = datetime.strptime(\&quot;23/11/2026 09:30\&quot;, \&quot;%d/%m/%Y %H:%M\&quot;)\nprint(booking)\nprint(type(booking))\n\ndob = datetime.strptime(\&quot;2004-08-15\&quot;, \&quot;%Y-%m-%d\&quot;).date()\nprint(dob, type(dob))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in booking&quot;, &quot;say&quot;: &quot;Python works out <code>datetime.strptime('23/11/2026 09:30', '%d/%m/%Y %H:%M')<\/code> first, then stores the result under the name <code>booking<\/code>. <code>strptime<\/code> reads text into a date using the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booking&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-11-23 09:30:00<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booking&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-23 09:30:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>&amp;lt;class 'datetime.datetime'><\/code>. <code>type<\/code> tells you what kind of value something is.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booking&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-23 09:30:00\n<class 'datetime.datetime'>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in dob&quot;, &quot;say&quot;: &quot;Python works out <code>datetime.strptime('2004-08-15', '%Y-%m-%d').date()<\/code> first, then stores the result under the name <code>dob<\/code>. <code>strptime<\/code> reads text into a date using the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booking&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-23 09:30:00\n<class 'datetime.datetime'>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2004-08-15 &amp;lt;class 'datetime.date'><\/code>. <code>type<\/code> tells you what kind of value something is.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booking&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-23 09:30:00\n<class 'datetime.datetime'>\n2004-08-15 <class 'datetime.date'>\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 268, &quot;hs&quot;: 122, &quot;H&quot;: 546};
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

`.date()` keeps only the date part of a datetime, which suits values like a date of birth where the time is meaningless.

The format must match the text exactly, including the separators. A mismatch is a `ValueError` whose message says what went wrong, which makes `strptime` a natural validator for dates typed into forms:

<!-- widget: fsd-03-02-05 -->
<iframe title="for raw in [&quot;15/08/2004&quot;, &quot;2004-08-15&quot;, &quot;31/02/2" width="100%" height="605" style="border:0;width:100%;height:605px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;for raw in [\&quot;15/08/2004\&quot;, \&quot;2004-08-15\&quot;, \&quot;31/02/2&quot;, &quot;code&quot;: &quot;for raw in [\&quot;15/08/2004\&quot;, \&quot;2004-08-15\&quot;, \&quot;31/02/2004\&quot;, \&quot;15-08-2004\&quot;]:\n    try:\n        d = datetime.strptime(raw, \&quot;%d/%m/%Y\&quot;).date()\n        print(raw, \&quot;->\&quot;, d)\n    except ValueError as e:\n        print(raw, \&quot;-> invalid:\&quot;, e)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Start a for loop&quot;, &quot;say&quot;: &quot;A <code>for<\/code> loop goes through <code>['15/08/2004', '2004-08-15', '31/02/2004', '15-08-2004']<\/code> one value at a time and stores each in <code>raw<\/code>. The indented lines below run once per value.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15/08/2004'&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Start a try block&quot;, &quot;say&quot;: &quot;Python tries the indented block below. If an error occurs, it jumps to a matching <code>except<\/code> instead of crashing.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15/08/2004'&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in d&quot;, &quot;say&quot;: &quot;Python works out <code>datetime.strptime(raw, '%d/%m/%Y').date()<\/code> first, then stores the result under the name <code>d<\/code>. <code>strptime<\/code> reads text into a date using the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15/08/2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>15/08/2004 -> 2004-08-15<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15/08/2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>raw<\/code> again.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'2004-08-15'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Start a try block&quot;, &quot;say&quot;: &quot;Python tries the indented block below. If an error occurs, it jumps to a matching <code>except<\/code> instead of crashing.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'2004-08-15'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in d&quot;, &quot;say&quot;: &quot;Python works out <code>datetime.strptime(raw, '%d/%m/%Y').date()<\/code> first, then stores the result under the name <code>d<\/code>. <code>strptime<\/code> reads text into a date using the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'2004-08-15'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;], [&quot;e&quot;, &quot;ValueError(\&quot;time data '2004-08-15' does not match format '%d/%m/%Y'\&quot;)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'2004-08-15'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>raw<\/code> again.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'31/02/2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Start a try block&quot;, &quot;say&quot;: &quot;Python tries the indented block below. If an error occurs, it jumps to a matching <code>except<\/code> instead of crashing.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'31/02/2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in d&quot;, &quot;say&quot;: &quot;Python works out <code>datetime.strptime(raw, '%d/%m/%Y').date()<\/code> first, then stores the result under the name <code>d<\/code>. <code>strptime<\/code> reads text into a date using the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'31/02/2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;], [&quot;e&quot;, &quot;ValueError('day is out of range for month')&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>31/02/2004 -> invalid: day is out of range for month<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'31/02/2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n31/02/2004 -> invalid: day is out of range for month\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>raw<\/code> again.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15-08-2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n31/02/2004 -> invalid: day is out of range for month\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Start a try block&quot;, &quot;say&quot;: &quot;Python tries the indented block below. If an error occurs, it jumps to a matching <code>except<\/code> instead of crashing.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15-08-2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n31/02/2004 -> invalid: day is out of range for month\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in d&quot;, &quot;say&quot;: &quot;Python works out <code>datetime.strptime(raw, '%d/%m/%Y').date()<\/code> first, then stores the result under the name <code>d<\/code>. <code>strptime<\/code> reads text into a date using the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15-08-2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;], [&quot;e&quot;, &quot;ValueError(\&quot;time data '15-08-2004' does not match format '%d/%m/%Y'\&quot;)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n31/02/2004 -> invalid: day is out of range for month\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>15-08-2004 -> invalid: time data '15-08-2004' does not match format '%d/%m/%Y'<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15-08-2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n31/02/2004 -> invalid: day is out of range for month\n15-08-2004 -> invalid: time data '15-08-2004' does not match format '%d/%m/%Y'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;raw&quot;, &quot;'15-08-2004'&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.date(2004, 8, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;15/08/2004 -> 2004-08-15\n2004-08-15 -> invalid: time data '2004-08-15' does not match format '%d/%m/%Y'\n31/02/2004 -> invalid: day is out of range for month\n15-08-2004 -> invalid: time data '15-08-2004' does not match format '%d/%m/%Y'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 327, &quot;hs&quot;: 122, &quot;H&quot;: 605};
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

Only the first value matches the format and is a real date. The third has the right layout but 31 February does not exist, and the calendar check catches it.

For text that is already in ISO format, `datetime.fromisoformat()` parses it without needing a format string, and `isoformat()` produces it. These are the pair to use when dates travel through JSON or a database.

<!-- widget: fsd-03-02-06 -->
<iframe title="d = datetime.fromisoformat(&quot;2026-11-28T18:45:00&quot;" width="100%" height="466" style="border:0;width:100%;height:466px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;d = datetime.fromisoformat(\&quot;2026-11-28T18:45:00\&quot;&quot;, &quot;code&quot;: &quot;d = datetime.fromisoformat(\&quot;2026-11-28T18:45:00\&quot;)\nprint(d)\nprint(d.isoformat())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in d&quot;, &quot;say&quot;: &quot;Python works out <code>datetime.fromisoformat('2026-11-28T18:45:00')<\/code> first, then stores the result under the name <code>d<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-11-28 18:45:00<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-28 18:45:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-11-28T18:45:00<\/code>. <code>isoformat<\/code> gives the date as standard text.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;d&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-28 18:45:00\n2026-11-28T18:45:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 211, &quot;hs&quot;: 99, &quot;H&quot;: 466};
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

## Comparing dates

Date and datetime objects compare the way you would expect: earlier is less than later. Sorting a list of datetimes puts them in time order.

<!-- widget: fsd-03-02-07 -->
<iframe title="show = datetime(2026, 11, 28, 18, 45)" width="100%" height="647" style="border:0;width:100%;height:647px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;show = datetime(2026, 11, 28, 18, 45)&quot;, &quot;code&quot;: &quot;show = datetime(2026, 11, 28, 18, 45)\nbooked_at = datetime(2026, 11, 23, 9, 30)\nprint(booked_at < show)\n\nbookings = [\n    datetime(2026, 11, 22, 20, 15),\n    datetime(2026, 11, 20, 11, 0),\n    datetime(2026, 11, 23, 9, 30),\n]\nfor b in sorted(bookings):\n    print(b.strftime(\&quot;%d %b %H:%M\&quot;))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in show&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 28, 18, 45)<\/code> first, then stores the result under the name <code>show<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in booked_at&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 23, 9, 30)<\/code> first, then stores the result under the name <code>booked_at<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 9, &quot;title&quot;: &quot;Create bookings&quot;, &quot;say&quot;: &quot;Python builds a list of 3 values and stores it under the name <code>bookings<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;]], &quot;out&quot;: &quot;True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Start a for loop&quot;, &quot;say&quot;: &quot;A <code>for<\/code> loop goes through <code>sorted(bookings)<\/code> one value at a time and stores each in <code>b<\/code>. The indented lines below run once per value.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;], [&quot;b&quot;, &quot;datetime.datetime(2026, 11, 20, 11, 0)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>20 Nov 11:00<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;], [&quot;b&quot;, &quot;datetime.datetime(2026, 11, 20, 11, 0)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n20 Nov 11:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>b<\/code> again.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;], [&quot;b&quot;, &quot;datetime.datetime(2026, 11, 22, 20, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n20 Nov 11:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>22 Nov 20:15<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;], [&quot;b&quot;, &quot;datetime.datetime(2026, 11, 22, 20, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n20 Nov 11:00\n22 Nov 20:15\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>b<\/code> again.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;], [&quot;b&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n20 Nov 11:00\n22 Nov 20:15\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>23 Nov 09:30<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;], [&quot;b&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n20 Nov 11:00\n22 Nov 20:15\n23 Nov 09:30\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;bookings&quot;, &quot;[datetime.datetime(2026, 11, 22, 20, 15), datetime.datetime(2026, 11,\u2026&quot;, 4428565440, &quot;&quot;], [&quot;b&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n20 Nov 11:00\n22 Nov 20:15\n23 Nov 09:30\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 392, &quot;hs&quot;: 99, &quot;H&quot;: 647};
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

A `date` and a `datetime` cannot be compared directly, because Python will not guess what time of day the date means; convert one to the other first.

## Doing arithmetic with timedelta

A `timedelta` represents a duration: a number of days, hours, minutes and seconds. Subtracting two datetimes gives a timedelta, and adding a timedelta to a datetime moves it forward in time.

![A timedelta is a length of time that can be added to or taken from a date](images/u03-02-timeline-timedelta.png)

> A timedelta is a length of time that can be added to or taken from a date

<!-- widget: fsd-03-02-08 -->
<iframe title="from datetime import timedelta" width="100%" height="605" style="border:0;width:100%;height:605px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;from datetime import timedelta&quot;, &quot;code&quot;: &quot;from datetime import timedelta\n\nshow = datetime(2026, 11, 28, 18, 45)\nbooked_at = datetime(2026, 11, 23, 9, 30)\ngap = show - booked_at\nprint(gap)\nprint(type(gap).__name__)\nprint(gap.days, gap.seconds)\nprint(gap.total_seconds() / 3600)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;ImportFrom&quot;, &quot;say&quot;: &quot;<code>from datetime import timedelta<\/code> loads named tools from a module.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in show&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 28, 18, 45)<\/code> first, then stores the result under the name <code>show<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store a result in booked_at&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 23, 9, 30)<\/code> first, then stores the result under the name <code>booked_at<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in gap&quot;, &quot;say&quot;: &quot;Python works out <code>show - booked_at<\/code> first, then stores the result under the name <code>gap<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>5 days, 9:15:00<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;5 days, 9:15:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>timedelta<\/code>. <code>type<\/code> tells you what kind of value something is.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;5 days, 9:15:00\ntimedelta\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>5 33300<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;5 days, 9:15:00\ntimedelta\n5 33300\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>129.25<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;5 days, 9:15:00\ntimedelta\n5 33300\n129.25\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 350, &quot;hs&quot;: 99, &quot;H&quot;: 605};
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

The gap is 5 days and 9 hours 15 minutes. A timedelta stores days and seconds separately, so `gap.seconds` is only the part left over after whole days (33,300 seconds, which is 9 hours 15 minutes), not the full length. For the whole duration in one unit, use `total_seconds()` and divide: 129.25 hours.

Adding durations answers "when" questions. Here are the end of a 24-hour free-cancellation window, a reminder two hours before the show, and the date a library book is due back:

<!-- widget: fsd-03-02-09 -->
<iframe title="booked_at = datetime(2026, 11, 23, 9, 30)" width="100%" height="566" style="border:0;width:100%;height:566px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;booked_at = datetime(2026, 11, 23, 9, 30)&quot;, &quot;code&quot;: &quot;booked_at = datetime(2026, 11, 23, 9, 30)\nshow = datetime(2026, 11, 28, 18, 45)\ncancel_by = booked_at + timedelta(hours=24)\nreminder = show - timedelta(hours=2)\ndue = date(2026, 11, 23) + timedelta(days=14)\nprint(\&quot;free cancellation until\&quot;, cancel_by.strftime(\&quot;%d %b %I:%M %p\&quot;))\nprint(\&quot;send reminder at\&quot;, reminder.strftime(\&quot;%d %b %I:%M %p\&quot;))\nprint(\&quot;book due on\&quot;, due.strftime(\&quot;%d %b %Y\&quot;))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in booked_at&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 23, 9, 30)<\/code> first, then stores the result under the name <code>booked_at<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in show&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 28, 18, 45)<\/code> first, then stores the result under the name <code>show<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store a result in cancel_by&quot;, &quot;say&quot;: &quot;Python works out <code>booked_at + timedelta(hours=24)<\/code> first, then stores the result under the name <code>cancel_by<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;cancel_by&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store a result in reminder&quot;, &quot;say&quot;: &quot;Python works out <code>show - timedelta(hours=2)<\/code> first, then stores the result under the name <code>reminder<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;cancel_by&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;&quot;], [&quot;reminder&quot;, &quot;datetime.datetime(2026, 11, 28, 16, 45)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in due&quot;, &quot;say&quot;: &quot;Python works out <code>date(2026, 11, 23) + timedelta(days=14)<\/code> first, then stores the result under the name <code>due<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;cancel_by&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;&quot;], [&quot;reminder&quot;, &quot;datetime.datetime(2026, 11, 28, 16, 45)&quot;, 0, &quot;&quot;], [&quot;due&quot;, &quot;datetime.date(2026, 12, 7)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>free cancellation until 24 Nov 09:30 AM<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;cancel_by&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;&quot;], [&quot;reminder&quot;, &quot;datetime.datetime(2026, 11, 28, 16, 45)&quot;, 0, &quot;&quot;], [&quot;due&quot;, &quot;datetime.date(2026, 12, 7)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;free cancellation until 24 Nov 09:30 AM\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>send reminder at 28 Nov 04:45 PM<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;cancel_by&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;&quot;], [&quot;reminder&quot;, &quot;datetime.datetime(2026, 11, 28, 16, 45)&quot;, 0, &quot;&quot;], [&quot;due&quot;, &quot;datetime.date(2026, 12, 7)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;free cancellation until 24 Nov 09:30 AM\nsend reminder at 28 Nov 04:45 PM\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>book due on 07 Dec 2026<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;cancel_by&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;&quot;], [&quot;reminder&quot;, &quot;datetime.datetime(2026, 11, 28, 16, 45)&quot;, 0, &quot;&quot;], [&quot;due&quot;, &quot;datetime.date(2026, 12, 7)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;free cancellation until 24 Nov 09:30 AM\nsend reminder at 28 Nov 04:45 PM\nbook due on 07 Dec 2026\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))\nfrom datetime import timedelta\n\nshow = datetime(2026, 11, 28, 18, 45)\nbooked_at = datetime(2026, 11, 23, 9, 30)\ngap = show - booked_at\nprint(gap)\nprint(type(gap).__name__)\nprint(gap.days, gap.seconds)\nprint(gap.total_seconds() / 3600)&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>booked_at<\/code>, <code>exam_day<\/code>, <code>gap<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 310, &quot;hs&quot;: 100, &quot;H&quot;: 566};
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

The calendar is handled for you: fourteen days after 23 November is 7 December, across the month boundary, with no special code.

Combining arithmetic with comparison expresses rules cleanly. Can this booking still be cancelled for free at a given moment?

<!-- widget: fsd-03-02-10 -->
<iframe title="def can_cancel_free(booked_at, now):" width="100%" height="586" style="border:0;width:100%;height:586px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;def can_cancel_free(booked_at, now):&quot;, &quot;code&quot;: &quot;def can_cancel_free(booked_at, now):\n    return now - booked_at <= timedelta(hours=24)\n\nbooked_at = datetime(2026, 11, 23, 9, 30)\nprint(can_cancel_free(booked_at, datetime(2026, 11, 23, 22, 0)))\nprint(can_cancel_free(booked_at, datetime(2026, 11, 24, 9, 30)))\nprint(can_cancel_free(booked_at, datetime(2026, 11, 24, 9, 31)))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define can_cancel_free&quot;, &quot;say&quot;: &quot;Python records a function called <code>can_cancel_free<\/code> that takes <code>booked_at, now<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store a result in booked_at&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 23, 9, 30)<\/code> first, then stores the result under the name <code>booked_at<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;can_cancel_free()&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 23, 22, 0)&quot;, 0, &quot;can_cancel_free()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Inside can_cancel_free: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>now - booked_at <= timedelta(hours=24)<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;can_cancel_free()&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 23, 22, 0)&quot;, 0, &quot;can_cancel_free()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;can_cancel_free()&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;can_cancel_free()&quot;]], &quot;out&quot;: &quot;True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>now - booked_at <= timedelta(hours=24)<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;can_cancel_free()&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 30)&quot;, 0, &quot;can_cancel_free()&quot;]], &quot;out&quot;: &quot;True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;can_cancel_free()&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 24, 9, 31)&quot;, 0, &quot;can_cancel_free()&quot;]], &quot;out&quot;: &quot;True\nTrue\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>now - booked_at <= timedelta(hours=24)<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;], [&quot;can_cancel_free&quot;, &quot;function can_cancel_free&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\nTrue\nFalse\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timedelta&quot;, &quot;class timedelta&quot;, 0, &quot;&quot;], [&quot;booked_at&quot;, &quot;datetime.datetime(2026, 11, 23, 9, 30)&quot;, 0, &quot;&quot;], [&quot;gap&quot;, &quot;datetime.timedelta(days=5, seconds=33300)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))\nfrom datetime import timedelta\n\nshow = datetime(2026, 11, 28, 18, 45)\nbooked_at = datetime(2026, 11, 23, 9, 30)\ngap = show - booked_at\nprint(gap)\nprint(type(gap).__name__)\nprint(gap.days, gap.seconds)\nprint(gap.total_seconds() / 3600)&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>booked_at<\/code>, <code>exam_day<\/code>, <code>gap<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 308, &quot;hs&quot;: 122, &quot;H&quot;: 586};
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

Passing `now` in as a parameter, rather than calling `datetime.now()` inside the function, is deliberate. It makes the function easy to test with exact moments, like the boundary case of exactly 24 hours, which is still allowed because the rule uses `<=`.

timedelta has no "months" unit, because months have different lengths. "One month after 31 January" has no single correct answer, so if a rule genuinely needs months, the code has to decide what it means, or use a third-party library that does.

## Age and countdowns

Two calculations come up in almost every application: a person's age from their date of birth, and the time remaining until an event.

<!-- widget: fsd-03-02-11 -->
<iframe title="def age_on(dob, today):" width="100%" height="712" style="border:0;width:100%;height:712px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;def age_on(dob, today):&quot;, &quot;code&quot;: &quot;def age_on(dob, today):\n    years = today.year - dob.year\n    if (today.month, today.day) < (dob.month, dob.day):\n        years -= 1\n    return years\n\ndob = date(2004, 12, 15)\nprint(age_on(dob, date(2026, 12, 14)))\nprint(age_on(dob, date(2026, 12, 15)))\n\nexam = datetime(2026, 12, 14, 10, 0)\nnow = datetime(2026, 11, 23, 15, 20)\nleft = exam - now\nhours, rest = divmod(left.seconds, 3600)\nprint(f\&quot;{left.days} days, {hours} hours, {rest // 60} minutes to go\&quot;)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define age_on&quot;, &quot;say&quot;: &quot;Python records a function called <code>age_on<\/code> that takes <code>dob, today<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Store a result in dob&quot;, &quot;say&quot;: &quot;Python works out <code>date(2004, 12, 15)<\/code> first, then stores the result under the name <code>dob<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Inside age_on: store a result in years&quot;, &quot;say&quot;: &quot;Python works out <code>today.year - dob.year<\/code> first, then stores the result under the name <code>years<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;age_on()&quot;], [&quot;years&quot;, &quot;22&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>(today.month, today.day) < (dob.month, dob.day)<\/code>. The answer is <b>True<\/b>, so Python runs the indented block below.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;age_on()&quot;], [&quot;years&quot;, &quot;22&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Update years&quot;, &quot;say&quot;: &quot;Takes the current value of <code>years<\/code>, subtracts <code>1<\/code>, and stores the new value back under the same name.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;age_on()&quot;], [&quot;years&quot;, &quot;21&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>years<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;age_on()&quot;], [&quot;years&quot;, &quot;21&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>21<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 15)&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;21\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in years&quot;, &quot;say&quot;: &quot;Python works out <code>today.year - dob.year<\/code> first, then stores the result under the name <code>years<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;years&quot;, &quot;22&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;21\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>(today.month, today.day) < (dob.month, dob.day)<\/code>. The answer is <b>False<\/b>, so Python skips the indented block and jumps to the next branch (or past it).&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;years&quot;, &quot;22&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;21\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>years<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;today&quot;, &quot;datetime.date(2026, 12, 15)&quot;, 0, &quot;age_on()&quot;], [&quot;years&quot;, &quot;22&quot;, 0, &quot;age_on()&quot;]], &quot;out&quot;: &quot;21\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Store a result in exam&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 12, 14, 10, 0)<\/code> first, then stores the result under the name <code>exam<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;exam&quot;, &quot;datetime.datetime(2026, 12, 14, 10, 0)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;21\n22\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Store a result in now&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 23, 15, 20)<\/code> first, then stores the result under the name <code>now<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;exam&quot;, &quot;datetime.datetime(2026, 12, 14, 10, 0)&quot;, 0, &quot;&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 23, 15, 20)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;21\n22\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Store a result in left&quot;, &quot;say&quot;: &quot;Python works out <code>exam - now<\/code> first, then stores the result under the name <code>left<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;exam&quot;, &quot;datetime.datetime(2026, 12, 14, 10, 0)&quot;, 0, &quot;&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 23, 15, 20)&quot;, 0, &quot;&quot;], [&quot;left&quot;, &quot;datetime.timedelta(days=20, seconds=67200)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;21\n22\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Unpack into (hours, rest)&quot;, &quot;say&quot;: &quot;Python works out <code>divmod(left.seconds, 3600)<\/code>, then splits the result so each name on the left gets its own part.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;exam&quot;, &quot;datetime.datetime(2026, 12, 14, 10, 0)&quot;, 0, &quot;&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 23, 15, 20)&quot;, 0, &quot;&quot;], [&quot;left&quot;, &quot;datetime.timedelta(days=20, seconds=67200)&quot;, 0, &quot;&quot;], [&quot;hours&quot;, &quot;18&quot;, 0, &quot;&quot;], [&quot;rest&quot;, &quot;2400&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;21\n22\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>20 days, 18 hours, 40 minutes to go<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;age_on&quot;, &quot;function age_on&quot;, 0, &quot;&quot;], [&quot;dob&quot;, &quot;datetime.date(2004, 12, 15)&quot;, 0, &quot;&quot;], [&quot;exam&quot;, &quot;datetime.datetime(2026, 12, 14, 10, 0)&quot;, 0, &quot;&quot;], [&quot;now&quot;, &quot;datetime.datetime(2026, 11, 23, 15, 20)&quot;, 0, &quot;&quot;], [&quot;left&quot;, &quot;datetime.timedelta(days=20, seconds=67200)&quot;, 0, &quot;&quot;], [&quot;hours&quot;, &quot;18&quot;, 0, &quot;&quot;], [&quot;rest&quot;, &quot;2400&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;21\n22\n20 days, 18 hours, 40 minutes to go\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 456, &quot;hs&quot;: 100, &quot;H&quot;: 712};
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

Subtracting the years is not enough for age, because the birthday may not have arrived yet this year. Comparing the (month, day) tuples answers that, which is why the student is 21 the day before their birthday and 22 on it. For the countdown, `divmod(n, 3600)` returns the whole hours and the remaining seconds in one step.

## A note on time zones

The datetimes above are naive: they carry no time zone, so 18:45 simply means 18:45 wherever the program runs. That is fine for a program used in one place. A web server, however, may run in a data centre set to UTC (Coordinated Universal Time, the world reference time) while its users are in India, which is five and a half hours ahead. Django therefore stores times in UTC and converts them to the user's local time for display. Python supports this with time-zone-aware datetimes, which attach a zone to the value:

<!-- widget: fsd-03-02-12 -->
<iframe title="from datetime import timezone" width="100%" height="566" style="border:0;width:100%;height:566px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;from datetime import timezone&quot;, &quot;code&quot;: &quot;from datetime import timezone\nfrom zoneinfo import ZoneInfo\n\nutc_time = datetime(2026, 11, 28, 13, 15, tzinfo=timezone.utc)\nist_time = utc_time.astimezone(ZoneInfo(\&quot;Asia/Kolkata\&quot;))\nprint(utc_time)\nprint(ist_time)\nprint(ist_time.strftime(\&quot;%d %b %Y, %I:%M %p %Z\&quot;))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;ImportFrom&quot;, &quot;say&quot;: &quot;<code>from datetime import timezone<\/code> loads named tools from a module.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timezone&quot;, &quot;class timezone&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;ImportFrom&quot;, &quot;say&quot;: &quot;<code>from zoneinfo import ZoneInfo<\/code> loads named tools from a module.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timezone&quot;, &quot;class timezone&quot;, 0, &quot;&quot;], [&quot;ZoneInfo&quot;, &quot;class ZoneInfo&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store a result in utc_time&quot;, &quot;say&quot;: &quot;Python works out <code>datetime(2026, 11, 28, 13, 15, tzinfo=timezone.utc)<\/code> first, then stores the result under the name <code>utc_time<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timezone&quot;, &quot;class timezone&quot;, 0, &quot;&quot;], [&quot;ZoneInfo&quot;, &quot;class ZoneInfo&quot;, 0, &quot;&quot;], [&quot;utc_time&quot;, &quot;datetime.datetime(2026, 11, 28, 13, 15, tzinfo=datetime.timezone.utc)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in ist_time&quot;, &quot;say&quot;: &quot;Python works out <code>utc_time.astimezone(ZoneInfo('Asia/Kolkata'))<\/code> first, then stores the result under the name <code>ist_time<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timezone&quot;, &quot;class timezone&quot;, 0, &quot;&quot;], [&quot;ZoneInfo&quot;, &quot;class ZoneInfo&quot;, 0, &quot;&quot;], [&quot;utc_time&quot;, &quot;datetime.datetime(2026, 11, 28, 13, 15, tzinfo=datetime.timezone.utc)&quot;, 0, &quot;&quot;], [&quot;ist_time&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45, tzinfo=zoneinfo.ZoneInfo(key=\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-11-28 13:15:00+00:00<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timezone&quot;, &quot;class timezone&quot;, 0, &quot;&quot;], [&quot;ZoneInfo&quot;, &quot;class ZoneInfo&quot;, 0, &quot;&quot;], [&quot;utc_time&quot;, &quot;datetime.datetime(2026, 11, 28, 13, 15, tzinfo=datetime.timezone.utc)&quot;, 0, &quot;&quot;], [&quot;ist_time&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45, tzinfo=zoneinfo.ZoneInfo(key=\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-28 13:15:00+00:00\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>2026-11-28 18:45:00+05:30<\/code>.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timezone&quot;, &quot;class timezone&quot;, 0, &quot;&quot;], [&quot;ZoneInfo&quot;, &quot;class ZoneInfo&quot;, 0, &quot;&quot;], [&quot;utc_time&quot;, &quot;datetime.datetime(2026, 11, 28, 13, 15, tzinfo=datetime.timezone.utc)&quot;, 0, &quot;&quot;], [&quot;ist_time&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45, tzinfo=zoneinfo.ZoneInfo(key=\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-28 13:15:00+00:00\n2026-11-28 18:45:00+05:30\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>28 Nov 2026, 06:45 PM IST<\/code>. <code>strftime<\/code> turns a date into text with the given format.&quot;, &quot;vars&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;], [&quot;timezone&quot;, &quot;class timezone&quot;, 0, &quot;&quot;], [&quot;ZoneInfo&quot;, &quot;class ZoneInfo&quot;, 0, &quot;&quot;], [&quot;utc_time&quot;, &quot;datetime.datetime(2026, 11, 28, 13, 15, tzinfo=datetime.timezone.utc)&quot;, 0, &quot;&quot;], [&quot;ist_time&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45, tzinfo=zoneinfo.ZoneInfo(key=\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;2026-11-28 13:15:00+00:00\n2026-11-28 18:45:00+05:30\n28 Nov 2026, 06:45 PM IST\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;date&quot;, &quot;class date&quot;, 0, &quot;&quot;], [&quot;time&quot;, &quot;class time&quot;, 0, &quot;&quot;], [&quot;datetime&quot;, &quot;class datetime&quot;, 0, &quot;&quot;], [&quot;exam_day&quot;, &quot;datetime.date(2026, 12, 14)&quot;, 0, &quot;&quot;], [&quot;show_time&quot;, &quot;datetime.time(18, 45)&quot;, 0, &quot;&quot;], [&quot;show&quot;, &quot;datetime.datetime(2026, 11, 28, 18, 45)&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;from datetime import date, time, datetime\n\nexam_day = date(2026, 12, 14)\nshow_time = time(18, 45)\nshow = datetime(2026, 11, 28, 18, 45)\n\nprint(exam_day)\nprint(show_time)\nprint(show)\nprint(show.year, show.month, show.day, show.hour, show.minute)\nprint(show.strftime(\&quot;%A\&quot;))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>exam_day<\/code>, <code>show<\/code>, <code>show_time<\/code>.&quot;, &quot;hm&quot;: 310, &quot;hs&quot;: 100, &quot;H&quot;: 566};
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

13:15 in UTC is 18:45 in India. On Windows, `ZoneInfo` needs time-zone data that the operating system does not supply, so install it once with `pip install tzdata`. The `+00:00` and `+05:30` at the end of each value are the offsets from UTC. When you work with Django, keeping its time-zone setting on and letting it handle conversions saves a great deal of confusion about times that appear five and a half hours off.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-03-02-revise -->
<iframe title="Practice: Dates and Times with datetime" width="100%" height="674" style="border:0;width:100%;height:674px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Dates and Times with datetime&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Parse a date&quot;, &quot;story&quot;: &quot;A form gives a date as `23/11/2026`.&quot;, &quot;ask&quot;: &quot;Write `parse_date(text)` returning a `datetime.date` object, using `datetime.strptime` with `%d/%m/%Y`. Return `None` if the text is not a valid date.&quot;, &quot;starter&quot;: &quot;from datetime import datetime\n\ndef parse_date(text):\n    pass&quot;, &quot;solution&quot;: &quot;from datetime import datetime\n\ndef parse_date(text):\n    try:\n        return datetime.strptime(text, '%d/%m/%Y').date()\n    except ValueError:\n        return None&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;str(parse_date('23/11/2026'))&quot;, &quot;expect&quot;: &quot;2026-11-23&quot;}, {&quot;call&quot;: &quot;parse_date('31/02/2026')&quot;, &quot;expect&quot;: null}], &quot;hint&quot;: &quot;`strptime` raises `ValueError` for dates that cannot exist.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Days until the show&quot;, &quot;story&quot;: &quot;A movie app must say how many days remain until a show.&quot;, &quot;ask&quot;: &quot;Write `days_until(today, show)` where both arguments are `YYYY-MM-DD` texts; return the number of days (an int, negative if past).&quot;, &quot;starter&quot;: &quot;from datetime import date\n\ndef days_until(today, show):\n    pass&quot;, &quot;solution&quot;: &quot;from datetime import date\n\ndef days_until(today, show):\n    return (date.fromisoformat(show) - date.fromisoformat(today)).days&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;days_until('2026-11-23','2026-11-30')&quot;, &quot;expect&quot;: 7}, {&quot;call&quot;: &quot;days_until('2026-11-23','2026-11-20')&quot;, &quot;expect&quot;: -3}], &quot;hint&quot;: &quot;Subtracting two dates gives a `timedelta`, which has `.days`.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Add a duration&quot;, &quot;story&quot;: &quot;A ticket is valid for 90 minutes after purchase.&quot;, &quot;ask&quot;: &quot;Write `expires(start, minutes)` taking a `YYYY-MM-DD HH:MM` text and returning the expiry in the same format, using `timedelta`.&quot;, &quot;starter&quot;: &quot;from datetime import datetime, timedelta\n\ndef expires(start, minutes):\n    pass&quot;, &quot;solution&quot;: &quot;from datetime import datetime, timedelta\n\ndef expires(start, minutes):\n    t = datetime.strptime(start, '%Y-%m-%d %H:%M') + timedelta(minutes=minutes)\n    return t.strftime('%Y-%m-%d %H:%M')&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;expires('2026-11-23 10:30',90)&quot;, &quot;expect&quot;: &quot;2026-11-23 12:00&quot;}, {&quot;call&quot;: &quot;expires('2026-11-23 23:30',60)&quot;, &quot;expect&quot;: &quot;2026-11-24 00:30&quot;}], &quot;hint&quot;: &quot;`strftime` turns a datetime back into text.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
