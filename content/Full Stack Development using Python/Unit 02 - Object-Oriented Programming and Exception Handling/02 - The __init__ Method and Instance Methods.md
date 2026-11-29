## Objects that are born complete

Creating an empty object and then setting its attributes one line at a time has an obvious weakness: nothing forces those lines to run. A food-delivery app that creates an order object and forgets to set its `customer` attribute will not find out until some later line tries to read it, possibly while a delivery partner is waiting. What we want is for every order to have its customer, restaurant and item list from the moment it exists.

A class becomes useful when its objects start with sensible values and know how to do things with them. The `__init__` method sets an object up the moment it is created, and instance methods let it read and change its own data safely. Django models and forms rely on this exact pattern, so it is worth getting comfortable with it now.

![__init__ fills in an object's details at the moment it is created](images/u02-02-init-fills-the-form.png)

> __init__ fills in an object's details at the moment it is created

Python's answer is a special method named `__init__` (pronounced "dunder init", for the double underscores on each side). If a class defines `__init__`, Python calls it automatically every time a new object is created, passing along the arguments you gave to the class call. Its job is to set the object's starting attributes. In other languages this is called a constructor; in Python it is more precisely an initialiser, because the object already exists when `__init__` runs and the method fills it in.

<!-- widget: fsd-02-02-00 -->
<iframe title="class FoodOrder:" width="100%" height="552" style="border:0;width:100%;height:552px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    def __init__(self, customer, restaurant):\n        self.customer = customer\n        self.restaurant = restaurant\n        self.items = []\n        self.status = \&quot;placed\&quot;\n\norder = FoodOrder(\&quot;Meera\&quot;, \&quot;Paradise Biryani\&quot;)\nprint(order.customer, \&quot;|\&quot;, order.restaurant, \&quot;|\&quot;, order.items, \&quot;|\&quot;, order.status)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, customer, restaurant<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Store a result in order&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('Meera', 'Paradise Biryani')<\/code> first, then stores the result under the name <code>order<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.restaurant&quot;, &quot;say&quot;: &quot;Python works out <code>restaurant<\/code> and stores it in the attribute <code>self.restaurant<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.items&quot;, &quot;say&quot;: &quot;Python works out <code>[]<\/code> and stores it in the attribute <code>self.items<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Set self.status&quot;, &quot;say&quot;: &quot;Python works out <code>'placed'<\/code> and stores it in the attribute <code>self.status<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Meera | Paradise Biryani | [] | placed<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Meera | Paradise Biryani | [] | placed\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 294, &quot;hs&quot;: 122, &quot;H&quot;: 552};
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

The call `FoodOrder("Meera", "Paradise Biryani")` does two things. Python creates a new, empty `FoodOrder` object, then calls `__init__(that_object, "Meera", "Paradise Biryani")`. Inside, `self` is the new object, so `self.customer = customer` stores the argument as an attribute on it. Finally the object is returned and assigned to `order`. `__init__` itself must not return anything; the class call returns the object.

The restaurant name here is just a string used as example data; nothing in the code talks to any real business.

## Why self matters

Inside a method, a plain name such as `customer` is a local variable that disappears when the method ends. `self.customer` is an attribute on the object, and it stays for as long as the object exists. Forgetting `self.` is one of the most common OOP bugs:

![Inside a method, self is the object the method was called on](images/u02-02-self-points-to-me.png)

> Inside a method, self is the object the method was called on

<!-- widget: fsd-02-02-01 -->
<iframe title="class FoodOrder:" width="100%" height="544" style="border:0;width:100%;height:544px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    def __init__(self, customer):\n        customer = customer\n\no = FoodOrder(\&quot;Kiran\&quot;)\nprint(vars(o))\nprint(o.customer)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, customer<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in o&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('Kiran')<\/code> first, then stores the result under the name <code>o<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: store a result in customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> first, then stores the result under the name <code>customer<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>{}<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Traceback (most recent call last):<\/code> / <code>  ...<\/code> / <code>AttributeError: 'FoodOrder' object has no attribute 'customer'<\/code>. This line raises an error, so the program stops here and Python prints the error message.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{}\nTraceback (most recent call last):\n  ...\nAttributeError: 'FoodOrder' object has no attribute 'customer'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null, &quot;error&quot;: true}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 308, &quot;hs&quot;: 100, &quot;H&quot;: 544};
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

The line `customer = customer` assigned the parameter to itself and stored nothing on the object, so `vars(o)` shows an empty dictionary. The parameter and the attribute often share a name, as in `self.customer = customer`; the `self.` prefix is what tells them apart.

## Required arguments, defaults and validation

`__init__` is an ordinary function in every other respect: it can have default values, keyword arguments and any logic you like. Required parameters make it impossible to create an incomplete object.

```python norun
class FoodOrder:
    def __init__(self, customer, restaurant, delivery_fee=30):
        self.customer = customer
        self.restaurant = restaurant
        self.delivery_fee = delivery_fee
        self.items = []
        self.status = "placed"

a = FoodOrder("Meera", "Paradise Biryani")
b = FoodOrder("Kiran", "Chutneys", delivery_fee=0)
print(a.delivery_fee, b.delivery_fee)
c = FoodOrder("Sana")
```

```text
30 0
Traceback (most recent call last):
  ...
TypeError: FoodOrder.__init__() missing 1 required positional argument: 'restaurant'
```

The error names exactly what is missing. Compare this with a dictionary, where a missing key surfaces only when something reads it.

Notice that `self.items = []` is created inside `__init__`. Because `__init__` runs separately for every object, each order gets its own new list. Had `items = []` been written in the class body as a class attribute, every order would share one list and one customer's biryani would appear in another customer's order.

`__init__` is also the natural place to check that the starting values make sense, so that an invalid object is never created at all.

<!-- widget: fsd-02-02-03 -->
<iframe title="class FoodOrder:" width="100%" height="669" style="border:0;width:100%;height:669px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    def __init__(self, customer, restaurant, delivery_fee=30):\n        if not customer.strip():\n            raise ValueError(\&quot;customer name cannot be empty\&quot;)\n        if delivery_fee < 0:\n            raise ValueError(\&quot;delivery fee cannot be negative\&quot;)\n        self.customer = customer.strip()\n        self.restaurant = restaurant\n        self.delivery_fee = delivery_fee\n        self.items = []\n        self.status = \&quot;placed\&quot;\n\nFoodOrder(\&quot;Meera\&quot;, \&quot;Chutneys\&quot;, delivery_fee=-10)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, customer, restaurant, delivery_fee<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>FoodOrder('Meera', 'Chutneys', delivery_fee=-10)<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Chutneys'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;-10&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>not customer.strip()<\/code>. The answer is <b>False<\/b>, so Python skips the indented block and jumps to the next branch (or past it).&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Chutneys'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;-10&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>delivery_fee < 0<\/code>. The answer is <b>True<\/b>, so Python runs the indented block below.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Chutneys'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;-10&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Raise an exception&quot;, &quot;say&quot;: &quot;<code>raise<\/code> stops the normal flow and signals a problem: <code>ValueError('delivery fee cannot be negative')<\/code>. Python looks for an <code>except<\/code> that handles it. This line raises an error, so the program stops here and Python prints the error message.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Traceback (most recent call last):\n  ...\nValueError: delivery fee cannot be negative\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null, &quot;error&quot;: true}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 414, &quot;hs&quot;: 119, &quot;H&quot;: 669};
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

`raise ValueError(...)` stops `__init__` with an error and a message. Because `__init__` never finishes, the object is never handed back, so the rest of the program never sees an order with a negative fee.

## Instance methods change and report state

An instance method is any method that works on one object through `self`. The values of an object's attributes at a given moment are called its state. Instance methods fall roughly into two groups: those that change state (adding an item, moving an order to the next status) and those that compute something from it (the total, a summary line). Here is the order class with a few of each:

<!-- widget: fsd-02-02-04 -->
<iframe title="class FoodOrder:" width="100%" height="827" style="border:0;width:100%;height:827px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    def __init__(self, customer, restaurant, delivery_fee=30):\n        self.customer = customer\n        self.restaurant = restaurant\n        self.delivery_fee = delivery_fee\n        self.items = []\n        self.status = \&quot;placed\&quot;\n\n    def add_item(self, name, price, qty=1):\n        self.items.append({\&quot;name\&quot;: name, \&quot;price\&quot;: price, \&quot;qty\&quot;: qty})\n\n    def subtotal(self):\n        return sum(i[\&quot;price\&quot;] * i[\&quot;qty\&quot;] for i in self.items)\n\n    def total(self):\n        return self.subtotal() + self.delivery_fee\n\n    def summary(self):\n        return f\&quot;{self.customer} | {len(self.items)} items | Rs {self.total()} | {self.status}\&quot;\n\norder = FoodOrder(\&quot;Meera\&quot;, \&quot;Paradise Biryani\&quot;)\norder.add_item(\&quot;Chicken biryani\&quot;, 320)\norder.add_item(\&quot;Double ka meetha\&quot;, 90, qty=2)\nprint(order.subtotal())\nprint(order.total())\nprint(order.summary())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, customer, restaurant, delivery_fee<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Define add_item&quot;, &quot;say&quot;: &quot;Python records a function called <code>add_item<\/code> that takes <code>self, name, price, qty<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;add_item&quot;, &quot;function add_item&quot;, 0, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Define subtotal&quot;, &quot;say&quot;: &quot;Python records a function called <code>subtotal<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;add_item&quot;, &quot;function add_item&quot;, 0, &quot;FoodOrder()&quot;], [&quot;subtotal&quot;, &quot;function subtotal&quot;, 0, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Define total&quot;, &quot;say&quot;: &quot;Python records a function called <code>total<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;add_item&quot;, &quot;function add_item&quot;, 0, &quot;FoodOrder()&quot;], [&quot;subtotal&quot;, &quot;function subtotal&quot;, 0, &quot;FoodOrder()&quot;], [&quot;total&quot;, &quot;function total&quot;, 0, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Define summary&quot;, &quot;say&quot;: &quot;Python records a function called <code>summary<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;add_item&quot;, &quot;function add_item&quot;, 0, &quot;FoodOrder()&quot;], [&quot;subtotal&quot;, &quot;function subtotal&quot;, 0, &quot;FoodOrder()&quot;], [&quot;total&quot;, &quot;function total&quot;, 0, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Store a result in order&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('Meera', 'Paradise Biryani')<\/code> first, then stores the result under the name <code>order<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;30&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;30&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.restaurant&quot;, &quot;say&quot;: &quot;Python works out <code>restaurant<\/code> and stores it in the attribute <code>self.restaurant<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;30&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.delivery_fee&quot;, &quot;say&quot;: &quot;Python works out <code>delivery_fee<\/code> and stores it in the attribute <code>self.delivery_fee<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;30&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Set self.items&quot;, &quot;say&quot;: &quot;Python works out <code>[]<\/code> and stores it in the attribute <code>self.items<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;30&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Set self.status&quot;, &quot;say&quot;: &quot;Python works out <code>'placed'<\/code> and stores it in the attribute <code>self.status<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;restaurant&quot;, &quot;'Paradise Biryani'&quot;, 0, &quot;__init__()&quot;], [&quot;delivery_fee&quot;, &quot;30&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 22, &quot;end&quot;: 22, &quot;title&quot;: &quot;Run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>order.add_item('Chicken biryani', 320)<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;add_item()&quot;], [&quot;name&quot;, &quot;'Chicken biryani'&quot;, 0, &quot;add_item()&quot;], [&quot;price&quot;, &quot;320&quot;, 0, &quot;add_item()&quot;], [&quot;qty&quot;, &quot;1&quot;, 0, &quot;add_item()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Inside add_item: call append&quot;, &quot;say&quot;: &quot;Calls <code>append<\/code> on <code>self.items<\/code>, which adds one value at the end of the list. The call is <code>self.items.append({'name': name, 'price': price, 'qty': qty})<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;add_item()&quot;], [&quot;name&quot;, &quot;'Chicken biryani'&quot;, 0, &quot;add_item()&quot;], [&quot;price&quot;, &quot;320&quot;, 0, &quot;add_item()&quot;], [&quot;qty&quot;, &quot;1&quot;, 0, &quot;add_item()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 23, &quot;end&quot;: 23, &quot;title&quot;: &quot;Run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>order.add_item('Double ka meetha', 90, qty=2)<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;add_item()&quot;], [&quot;name&quot;, &quot;'Double ka meetha'&quot;, 0, &quot;add_item()&quot;], [&quot;price&quot;, &quot;90&quot;, 0, &quot;add_item()&quot;], [&quot;qty&quot;, &quot;2&quot;, 0, &quot;add_item()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Call append&quot;, &quot;say&quot;: &quot;Calls <code>append<\/code> on <code>self.items<\/code>, which adds one value at the end of the list. The call is <code>self.items.append({'name': name, 'price': price, 'qty': qty})<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;add_item()&quot;], [&quot;name&quot;, &quot;'Double ka meetha'&quot;, 0, &quot;add_item()&quot;], [&quot;price&quot;, &quot;90&quot;, 0, &quot;add_item()&quot;], [&quot;qty&quot;, &quot;2&quot;, 0, &quot;add_item()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 24, &quot;end&quot;: 24, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;subtotal()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Inside subtotal: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>sum((i['price'] * i['qty'] for i in self.items))<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<genexpr>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>sum((i['price'] * i['qty'] for i in self.items))<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<genexpr>()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 25, &quot;end&quot;: 25, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>500<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;total()&quot;]], &quot;out&quot;: &quot;500\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 16, &quot;end&quot;: 16, &quot;title&quot;: &quot;Inside total: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>self.subtotal() + self.delivery_fee<\/code> back to whoever called it. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;subtotal()&quot;]], &quot;out&quot;: &quot;500\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>sum((i['price'] * i['qty'] for i in self.items))<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;subtotal()&quot;]], &quot;out&quot;: &quot;500\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>sum((i['price'] * i['qty'] for i in self.items))<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;.0&quot;, &quot;list_iterator object&quot;, 0, &quot;<genexpr>()&quot;]], &quot;out&quot;: &quot;500\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 26, &quot;end&quot;: 26, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>530<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;summary()&quot;]], &quot;out&quot;: &quot;500\n530\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 19, &quot;end&quot;: 19, &quot;title&quot;: &quot;Inside summary: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>f'{self.customer} | {len(self.items)} items | Rs {self.total()} | {...<\/code> back to whoever called it. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;total()&quot;]], &quot;out&quot;: &quot;500\n530\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 16, &quot;end&quot;: 16, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>self.subtotal() + self.delivery_fee<\/code> back to whoever called it. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;subtotal()&quot;]], &quot;out&quot;: &quot;500\n530\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>sum((i['price'] * i['qty'] for i in self.items))<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;subtotal()&quot;]], &quot;out&quot;: &quot;500\n530\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>sum((i['price'] * i['qty'] for i in self.items))<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;500\n530\nMeera | 2 items | Rs 530 | placed\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 549, &quot;hs&quot;: 142, &quot;H&quot;: 827};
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

Two details are worth noticing. First, `total()` calls `self.subtotal()`: methods call each other through `self`, exactly like reading an attribute. Second, `subtotal()` and `total()` compute their answer every time they are called instead of storing it. If the total were stored as an attribute and updated by hand, adding an item and forgetting to update it would leave the object contradicting itself. Computing from the items guarantees they always agree.

<!-- widget: fsd-02-02-05 -->
<iframe title="order.add_item(&quot;Mirchi ka salan&quot;, 60)" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;order.add_item(\&quot;Mirchi ka salan\&quot;, 60)&quot;, &quot;code&quot;: &quot;order.add_item(\&quot;Mirchi ka salan\&quot;, 60)\nprint(order.summary())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>order.add_item('Mirchi ka salan', 60)<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Meera | 3 items | Rs 590 | placed<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Meera | 3 items | Rs 590 | placed\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;order&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;class FoodOrder:\n    def __init__(self, customer, restaurant, delivery_fee=30):\n        self.customer = customer\n        self.restaurant = restaurant\n        self.delivery_fee = delivery_fee\n        self.items = []\n        self.status = \&quot;placed\&quot;\n\n    def add_item(self, name, price, qty=1):\n        self.items.append({\&quot;name\&quot;: name, \&quot;price\&quot;: price, \&quot;qty\&quot;: qty})\n\n    def subtotal(self):\n        return sum(i[\&quot;price\&quot;] * i[\&quot;qty\&quot;] for i in self.items)\n\n    def total(self):\n        return self.subtotal() + self.delivery_fee\n\n    def summary(self):\n        return f\&quot;{self.customer} | {len(self.items)} items | Rs {self.total()} | {self.status}\&quot;\n\norder = FoodOrder(\&quot;Meera\&quot;, \&quot;Paradise Biryani\&quot;)\norder.add_item(\&quot;Chicken biryani\&quot;, 320)\norder.add_item(\&quot;Double ka meetha\&quot;, 90, qty=2)\nprint(order.subtotal())\nprint(order.total())\nprint(order.summary())&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>order<\/code>.&quot;, &quot;hm&quot;: 148, &quot;hs&quot;: 77, &quot;H&quot;: 458};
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

## Methods that protect the rules

The real value of methods is that they enforce rules about how the state may change. An order moves through a fixed sequence of statuses: placed, preparing, out for delivery, delivered. It should never jump from placed to delivered, and a delivered order should not move at all. If any code could write `order.status = "delivered"` directly, those rules would exist only in people's heads. A method can hold them in one place.

![A method can check a rule before it changes the data](images/u02-02-guarded-setter.png)

> A method can check a rule before it changes the data

<!-- widget: fsd-02-02-06 -->
<iframe title="class FoodOrder:" width="100%" height="804" style="border:0;width:100%;height:804px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    STAGES = [\&quot;placed\&quot;, \&quot;preparing\&quot;, \&quot;out_for_delivery\&quot;, \&quot;delivered\&quot;]\n\n    def __init__(self, customer):\n        self.customer = customer\n        self.status = \&quot;placed\&quot;\n        self.history = [\&quot;placed\&quot;]\n\n    def advance(self):\n        position = self.STAGES.index(self.status)\n        if position == len(self.STAGES) - 1:\n            return False\n        self.status = self.STAGES[position + 1]\n        self.history.append(self.status)\n        return True\n\n    def cancel(self):\n        if self.status != \&quot;placed\&quot;:\n            return False\n        self.status = \&quot;cancelled\&quot;\n        self.history.append(\&quot;cancelled\&quot;)\n        return True\n\no = FoodOrder(\&quot;Kiran\&quot;)\nprint(o.advance(), o.status)\nprint(o.cancel(), o.status)\nprint(o.advance(), o.advance(), o.advance(), o.status)\nprint(o.history)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Create STAGES&quot;, &quot;say&quot;: &quot;Python builds a list of 4 values and stores it under the name <code>STAGES<\/code>.&quot;, &quot;vars&quot;: [[&quot;STAGES&quot;, &quot;['placed', 'preparing', 'out_for_delivery', 'delivered']&quot;, 4395308352, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, customer<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;STAGES&quot;, &quot;['placed', 'preparing', 'out_for_delivery', 'delivered']&quot;, 4395308352, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Define advance&quot;, &quot;say&quot;: &quot;Python records a function called <code>advance<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;STAGES&quot;, &quot;['placed', 'preparing', 'out_for_delivery', 'delivered']&quot;, 4395308352, &quot;FoodOrder()&quot;], [&quot;advance&quot;, &quot;function advance&quot;, 0, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 17, &quot;end&quot;: 17, &quot;title&quot;: &quot;Define cancel&quot;, &quot;say&quot;: &quot;Python records a function called <code>cancel<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;STAGES&quot;, &quot;['placed', 'preparing', 'out_for_delivery', 'delivered']&quot;, 4395308352, &quot;FoodOrder()&quot;], [&quot;advance&quot;, &quot;function advance&quot;, 0, &quot;FoodOrder()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 24, &quot;end&quot;: 24, &quot;title&quot;: &quot;Store a result in o&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('Kiran')<\/code> first, then stores the result under the name <code>o<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Inside __init__: set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Set self.status&quot;, &quot;say&quot;: &quot;Python works out <code>'placed'<\/code> and stores it in the attribute <code>self.status<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Set self.history&quot;, &quot;say&quot;: &quot;Python works out <code>['placed']<\/code> and stores it in the attribute <code>self.history<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 25, &quot;end&quot;: 25, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Inside advance: store a result in position&quot;, &quot;say&quot;: &quot;Python works out <code>self.STAGES.index(self.status)<\/code> first, then stores the result under the name <code>position<\/code>. <code>index<\/code> finds the position of a value.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;0&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>position == len(self.STAGES) - 1<\/code>. The answer is <b>False<\/b>, so Python skips the indented block and jumps to the next branch (or past it).&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;0&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Set self.status&quot;, &quot;say&quot;: &quot;Python works out <code>self.STAGES[position + 1]<\/code> and stores it in the attribute <code>self.status<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;0&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Call append&quot;, &quot;say&quot;: &quot;Calls <code>append<\/code> on <code>self.history<\/code>, which adds one value at the end of the list. The call is <code>self.history.append(self.status)<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;0&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>True<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;0&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 26, &quot;end&quot;: 26, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True preparing<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;cancel()&quot;]], &quot;out&quot;: &quot;True preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Inside cancel: check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>self.status != 'placed'<\/code>. The answer is <b>True<\/b>, so Python runs the indented block below.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;cancel()&quot;]], &quot;out&quot;: &quot;True preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 19, &quot;end&quot;: 19, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>False<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;cancel()&quot;]], &quot;out&quot;: &quot;True preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 27, &quot;end&quot;: 27, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>False preparing<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Store a result in position&quot;, &quot;say&quot;: &quot;Python works out <code>self.STAGES.index(self.status)<\/code> first, then stores the result under the name <code>position<\/code>. <code>index<\/code> finds the position of a value.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;1&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>position == len(self.STAGES) - 1<\/code>. The answer is <b>False<\/b>, so Python skips the indented block and jumps to the next branch (or past it).&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;1&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Set self.status&quot;, &quot;say&quot;: &quot;Python works out <code>self.STAGES[position + 1]<\/code> and stores it in the attribute <code>self.status<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;1&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Call append&quot;, &quot;say&quot;: &quot;Calls <code>append<\/code> on <code>self.history<\/code>, which adds one value at the end of the list. The call is <code>self.history.append(self.status)<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;1&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>True<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Store a result in position&quot;, &quot;say&quot;: &quot;Python works out <code>self.STAGES.index(self.status)<\/code> first, then stores the result under the name <code>position<\/code>. <code>index<\/code> finds the position of a value.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;2&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>position == len(self.STAGES) - 1<\/code>. The answer is <b>False<\/b>, so Python skips the indented block and jumps to the next branch (or past it).&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;2&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Set self.status&quot;, &quot;say&quot;: &quot;Python works out <code>self.STAGES[position + 1]<\/code> and stores it in the attribute <code>self.status<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;2&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Call append&quot;, &quot;say&quot;: &quot;Calls <code>append<\/code> on <code>self.history<\/code>, which adds one value at the end of the list. The call is <code>self.history.append(self.status)<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;2&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>True<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Store a result in position&quot;, &quot;say&quot;: &quot;Python works out <code>self.STAGES.index(self.status)<\/code> first, then stores the result under the name <code>position<\/code>. <code>index<\/code> finds the position of a value.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;3&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Python tests <code>position == len(self.STAGES) - 1<\/code>. The answer is <b>True<\/b>, so Python runs the indented block below.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;3&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>False<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;advance()&quot;], [&quot;position&quot;, &quot;3&quot;, 0, &quot;advance()&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 28, &quot;end&quot;: 28, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True True False delivered<\/code> / <code>['placed', 'preparing', 'out_for_delivery', 'delivered']<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True preparing\nFalse preparing\nTrue True False delivered\n['placed', 'preparing', 'out_for_delivery', 'delivered']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 568, &quot;hs&quot;: 100, &quot;H&quot;: 804};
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

The cancellation was refused because the order was already being prepared, and the third `advance()` call in the last line returned `False` because a delivered order has nowhere to go. `STAGES` is a class attribute because the sequence is the same for every order; `status` and `history` are instance attributes because each order has its own.

Python does not stop other code from writing `o.status = "delivered"` directly; it trusts programmers. The convention is that code outside the class uses the methods, and many teams mark attributes that outsiders should not touch with a leading underscore, such as `self._status`, as a signal of "internal, please use the methods".

## Readable objects with __str__

Printing an object normally shows its class and a memory address, which tells a reader nothing. Defining a method named `__str__` controls what `print()` and `str()` show. It must return a string.

<!-- widget: fsd-02-02-07 -->
<iframe title="class FoodOrder:" width="100%" height="672" style="border:0;width:100%;height:672px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    def __init__(self, order_id, customer, amount):\n        self.order_id = order_id\n        self.customer = customer\n        self.amount = amount\n\n    def __str__(self):\n        return f\&quot;Order {self.order_id} for {self.customer}: Rs {self.amount}\&quot;\n\no = FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410)\nprint(o)\nprint(str(o))\nprint([o])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, order_id, customer, amount<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Define __str__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__str__<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Store a result in o&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('ORD-1042', 'Sana', 410)<\/code> first, then stores the result under the name <code>o<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.order_id&quot;, &quot;say&quot;: &quot;Python works out <code>order_id<\/code> and stores it in the attribute <code>self.order_id<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.amount&quot;, &quot;say&quot;: &quot;Python works out <code>amount<\/code> and stores it in the attribute <code>self.amount<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__str__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Inside __str__: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>f'Order {self.order_id} for {self.customer}: Rs {self.amount}'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__str__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Order ORD-1042 for Sana: Rs 410<\/code>. <code>str<\/code> turns something into text. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__str__()&quot;]], &quot;out&quot;: &quot;Order ORD-1042 for Sana: Rs 410\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>f'Order {self.order_id} for {self.customer}: Rs {self.amount}'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__str__()&quot;]], &quot;out&quot;: &quot;Order ORD-1042 for Sana: Rs 410\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Order ORD-1042 for Sana: Rs 410<\/code> / <code>[&amp;lt;__main__.FoodOrder object at 0x105e1f4f0>]<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;o&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Order ORD-1042 for Sana: Rs 410\nOrder ORD-1042 for Sana: Rs 410\n[<__main__.FoodOrder object at 0x105e1f4f0>]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 414, &quot;hs&quot;: 122, &quot;H&quot;: 672};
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

The last line shows a catch: a list displays its elements using a different method, `__repr__`, which is meant for developers rather than end users. Defining `__repr__` as well gives a useful display inside lists, in the interactive shell and in debugging output. A good `__repr__` looks like the code that would recreate the object.

<!-- widget: fsd-02-02-08 -->
<iframe title="class FoodOrder:" width="100%" height="715" style="border:0;width:100%;height:715px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    def __init__(self, order_id, customer, amount):\n        self.order_id = order_id\n        self.customer = customer\n        self.amount = amount\n\n    def __str__(self):\n        return f\&quot;Order {self.order_id} for {self.customer}: Rs {self.amount}\&quot;\n\n    def __repr__(self):\n        return f\&quot;FoodOrder({self.order_id!r}, {self.customer!r}, {self.amount})\&quot;\n\norders = [FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410), FoodOrder(\&quot;ORD-1043\&quot;, \&quot;Dev\&quot;, 155)]\nprint(orders)\nprint(orders[0])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, order_id, customer, amount<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Define __str__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__str__<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Define __repr__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__repr__<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Create orders&quot;, &quot;say&quot;: &quot;Python builds a list of 2 values and stores it under the name <code>orders<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;<?>&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.order_id&quot;, &quot;say&quot;: &quot;Python works out <code>order_id<\/code> and stores it in the attribute <code>self.order_id<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;<?>&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;<?>&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.amount&quot;, &quot;say&quot;: &quot;Python works out <code>amount<\/code> and stores it in the attribute <code>self.amount<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;<?>&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1043'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Dev'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;155&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Set self.order_id&quot;, &quot;say&quot;: &quot;Python works out <code>order_id<\/code> and stores it in the attribute <code>self.order_id<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;<?>&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1043'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Dev'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;155&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;<?>&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1043'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Dev'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;155&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.amount&quot;, &quot;say&quot;: &quot;Python works out <code>amount<\/code> and stores it in the attribute <code>self.amount<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;<?>&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1043'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Dev'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;155&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[...]&quot;, 4395156096, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder('ORD-1042', 'Sana', 410)&quot;, 0, &quot;__repr__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Inside __repr__: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>f'FoodOrder({self.order_id!r}, {self.customer!r}, {self.amount})'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[...]&quot;, 4395156096, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder('ORD-1043', 'Dev', 155)&quot;, 0, &quot;__repr__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>f'FoodOrder({self.order_id!r}, {self.customer!r}, {self.amount})'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[...]&quot;, 4395156096, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder('ORD-1043', 'Dev', 155)&quot;, 0, &quot;__repr__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155)]<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155\u2026&quot;, 4395156096, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder('ORD-1042', 'Sana', 410)&quot;, 0, &quot;__str__()&quot;]], &quot;out&quot;: &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155)]\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Inside __str__: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>f'Order {self.order_id} for {self.customer}: Rs {self.amount}'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155\u2026&quot;, 4395156096, &quot;&quot;]], &quot;out&quot;: &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155)]\nOrder ORD-1042 for Sana: Rs 410\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 437, &quot;hs&quot;: 142, &quot;H&quot;: 715};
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

`!r` inside an f-string uses the value's `repr()`, which puts quotes around strings. Django uses exactly this idea: a model class defines `__str__`, and the admin site uses it to label every record, so "Order ORD-1042 for Sana" appears instead of "FoodOrder object (1)".

## Comparing objects

By default, two separate objects are never equal, even if all their attributes match, because `==` falls back to checking whether they are the same object.

<!-- widget: fsd-02-02-09 -->
<iframe title="a = FoodOrder(&quot;ORD-1042&quot;, &quot;Sana&quot;, 410)" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;a = FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410)&quot;, &quot;code&quot;: &quot;a = FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410)\nb = FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410)\nprint(a == b, a is a)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Store a result in a&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('ORD-1042', 'Sana', 410)<\/code> first, then stores the result under the name <code>a<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155\u2026&quot;, 4395308096, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder('ORD-1042', 'Sana', 410)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store a result in b&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('ORD-1042', 'Sana', 410)<\/code> first, then stores the result under the name <code>b<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155\u2026&quot;, 4395308096, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder('ORD-1042', 'Sana', 410)&quot;, 0, &quot;&quot;], [&quot;b&quot;, &quot;FoodOrder('ORD-1042', 'Sana', 410)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>False True<\/code>.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155\u2026&quot;, 4395308096, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder('ORD-1042', 'Sana', 410)&quot;, 0, &quot;&quot;], [&quot;b&quot;, &quot;FoodOrder('ORD-1042', 'Sana', 410)&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;False True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;orders&quot;, &quot;[FoodOrder('ORD-1042', 'Sana', 410), FoodOrder('ORD-1043', 'Dev', 155\u2026&quot;, 4395308096, &quot;&quot;]], &quot;setup&quot;: &quot;class FoodOrder:\n    def __init__(self, order_id, customer, amount):\n        self.order_id = order_id\n        self.customer = customer\n        self.amount = amount\n\n    def __str__(self):\n        return f\&quot;Order {self.order_id} for {self.customer}: Rs {self.amount}\&quot;\n\n    def __repr__(self):\n        return f\&quot;FoodOrder({self.order_id!r}, {self.customer!r}, {self.amount})\&quot;\n\norders = [FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410), FoodOrder(\&quot;ORD-1043\&quot;, \&quot;Dev\&quot;, 155)]\nprint(orders)\nprint(orders[0])&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>orders<\/code>.&quot;, &quot;hm&quot;: 193, &quot;hs&quot;: 99, &quot;H&quot;: 458};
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

Defining `__eq__` lets you say what equality means for your class. For orders, two objects with the same order ID describe the same order:

<!-- widget: fsd-02-02-10 -->
<iframe title="class FoodOrder:" width="100%" height="653" style="border:0;width:100%;height:653px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class FoodOrder:&quot;, &quot;code&quot;: &quot;class FoodOrder:\n    def __init__(self, order_id, customer, amount):\n        self.order_id = order_id\n        self.customer = customer\n        self.amount = amount\n\n    def __eq__(self, other):\n        return isinstance(other, FoodOrder) and self.order_id == other.order_id\n\na = FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410)\nb = FoodOrder(\&quot;ORD-1042\&quot;, \&quot;Sana\&quot;, 410)\nprint(a == b)\nprint(a == \&quot;ORD-1042\&quot;)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class FoodOrder&quot;, &quot;say&quot;: &quot;Python records a class called <code>FoodOrder<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, order_id, customer, amount<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Define __eq__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__eq__<\/code> that takes <code>self, other<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Store a result in a&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('ORD-1042', 'Sana', 410)<\/code> first, then stores the result under the name <code>a<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.order_id&quot;, &quot;say&quot;: &quot;Python works out <code>order_id<\/code> and stores it in the attribute <code>self.order_id<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.amount&quot;, &quot;say&quot;: &quot;Python works out <code>amount<\/code> and stores it in the attribute <code>self.amount<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Store a result in b&quot;, &quot;say&quot;: &quot;Python works out <code>FoodOrder('ORD-1042', 'Sana', 410)<\/code> first, then stores the result under the name <code>b<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Set self.order_id&quot;, &quot;say&quot;: &quot;Python works out <code>order_id<\/code> and stores it in the attribute <code>self.order_id<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.customer&quot;, &quot;say&quot;: &quot;Python works out <code>customer<\/code> and stores it in the attribute <code>self.customer<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.amount&quot;, &quot;say&quot;: &quot;Python works out <code>amount<\/code> and stores it in the attribute <code>self.amount<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__init__()&quot;], [&quot;order_id&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__init__()&quot;], [&quot;customer&quot;, &quot;'Sana'&quot;, 0, &quot;__init__()&quot;], [&quot;amount&quot;, &quot;410&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;b&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__eq__()&quot;], [&quot;other&quot;, &quot;FoodOrder object&quot;, 0, &quot;__eq__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Inside __eq__: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>isinstance(other, FoodOrder) and self.order_id == other.order_id<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;b&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__eq__()&quot;], [&quot;other&quot;, &quot;FoodOrder object&quot;, 0, &quot;__eq__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;b&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;FoodOrder object&quot;, 0, &quot;__eq__()&quot;], [&quot;other&quot;, &quot;'ORD-1042'&quot;, 0, &quot;__eq__()&quot;]], &quot;out&quot;: &quot;True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>isinstance(other, FoodOrder) and self.order_id == other.order_id<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;FoodOrder&quot;, &quot;class FoodOrder&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;], [&quot;b&quot;, &quot;FoodOrder object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\nFalse\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 395, &quot;hs&quot;: 122, &quot;H&quot;: 653};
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

Methods with double underscores on both sides, such as `__init__`, `__str__`, `__repr__` and `__eq__`, are called special or magic methods. You rarely call them yourself; Python calls them when you create, print or compare objects. Defining them is how your own classes plug into the language's built-in behaviour.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-02-02-revise -->
<iframe title="Practice: The __init__ Method and Instance Methods" width="100%" height="752" style="border:0;width:100%;height:752px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: The __init__ Method and Instance Methods&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Objects born complete&quot;, &quot;story&quot;: &quot;An order object must never exist without a customer and a restaurant.&quot;, &quot;ask&quot;: &quot;Write `class Order` whose `__init__(self, customer, restaurant)` stores both and starts an empty `items` list. Add `add(item)` and `count()` methods.&quot;, &quot;starter&quot;: &quot;class Order:\n    pass&quot;, &quot;solution&quot;: &quot;class Order:\n    def __init__(self, customer, restaurant):\n        self.customer = customer\n        self.restaurant = restaurant\n        self.items = []\n\n    def add(self, item):\n        self.items.append(item)\n\n    def count(self):\n        return len(self.items)&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;(lambda o: (o.add('dosa'), o.add('tea'), o.count())[-1])(Order('Meera','Paradise'))&quot;, &quot;expect&quot;: 2}, {&quot;call&quot;: &quot;Order('Meera','Paradise').items&quot;, &quot;expect&quot;: []}, {&quot;call&quot;: &quot;Order('A','B').restaurant&quot;, &quot;expect&quot;: &quot;B&quot;}], &quot;hint&quot;: &quot;Create the empty list inside `__init__` so every order gets its own.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;A rule-keeping method&quot;, &quot;story&quot;: &quot;A bank account must refuse to go below zero.&quot;, &quot;ask&quot;: &quot;Write `class Account` with `balance` (start 0) and `withdraw(amount)` that returns `True` and reduces the balance when funds are enough, otherwise returns `False` and changes nothing.&quot;, &quot;starter&quot;: &quot;class Account:\n    pass&quot;, &quot;solution&quot;: &quot;class Account:\n    def __init__(self, balance=0):\n        self.balance = balance\n\n    def withdraw(self, amount):\n        if amount > self.balance:\n            return False\n        self.balance -= amount\n        return True&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;(lambda a: (a.withdraw(30), a.balance))(Account(100))&quot;, &quot;expect&quot;: [true, 70]}, {&quot;call&quot;: &quot;(lambda a: (a.withdraw(300), a.balance))(Account(100))&quot;, &quot;expect&quot;: [false, 100]}], &quot;hint&quot;: &quot;Check the rule first, and only then change the state.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Readable objects&quot;, &quot;story&quot;: &quot;Printing a book shows an unhelpful address like `<Book object at 0x...>`.&quot;, &quot;ask&quot;: &quot;Write `class Book` with `title` and `year`, and add `__str__` so `str(Book('Wings of Fire', 1999))` gives `'Wings of Fire (1999)'`.&quot;, &quot;starter&quot;: &quot;class Book:\n    pass&quot;, &quot;solution&quot;: &quot;class Book:\n    def __init__(self, title, year):\n        self.title = title\n        self.year = year\n\n    def __str__(self):\n        return f'{self.title} ({self.year})'&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;str(Book('Wings of Fire',1999))&quot;, &quot;expect&quot;: &quot;Wings of Fire (1999)&quot;}], &quot;hint&quot;: &quot;`__str__` returns the text that `str()` and `print()` use.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
