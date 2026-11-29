## Where the CSS goes in a component world

A React app is built from dozens of components, and each needs to look right: the dish card has a border and a shadow, a sold-out card is greyed out, the veg mark is green and the non-veg mark brown, the "Add" button changes colour on hover. In a traditional website, all of this lives in one or two large stylesheets. In a component-based app, it is more natural for each component's styles to sit next to the component, and for styles to change with the component's props and state, such as greying out a card when its `available` prop is false.

An application is made of many components, and each needs to look right without its styles affecting the rest of the page. React gives you several ways to style components, each with different trade-offs. Choosing a method early keeps your styles manageable as the project grows.

![CSS Modules keep a class name local to one component](images/u08-09-css-scope-global-vs-module.png)

> CSS Modules keep a class name local to one component

React does not impose one way of styling. The three approaches below are built into every Vite React project and cover most needs: plain CSS files, CSS Modules, and class names chosen by JavaScript. Inline styles complete the set for values that are computed at run time.

The examples style a canteen dish card in a Vite React project.

## Plain CSS files

A component can import a CSS file directly. Vite includes the file in the page, and the class names inside it work exactly as in ordinary HTML. In JSX, the attribute is `className`, because `class` is a reserved word in JavaScript.

```css norun
.card {
  border: 1px solid #d0d7e2;
  border-radius: 10px;
  padding: 12px 16px;
  margin: 8px 0;
  background: white;
}

.card h3 {
  margin: 0 0 4px;
}

.price {
  font-weight: 600;
  color: #2a78d6;
}
```

<!-- widget: fsd-08-09-j00 -->
<iframe title="Plain CSS files" width="100%" height="521" style="border:0;width:100%;height:521px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Plain CSS files&quot;, &quot;code&quot;: &quot;import \&quot;./DishCard.css\&quot;;\n\nfunction DishCard({ name, price }) {\n  return (\n    <article className=\&quot;card\&quot;>\n      <h3>{name}<\/h3>\n      <p className=\&quot;price\&quot;>Rs {price}<\/p>\n    <\/article>\n  );\n}\n\nexport default DishCard;&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Import \&quot;./DishCard.css\&quot;&quot;, &quot;say&quot;: &quot;Loads <code>\&quot;./DishCard.css\&quot;<\/code> for its effect (for example a stylesheet).&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;]]}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Component DishCard&quot;, &quot;say&quot;: &quot;<code>DishCard<\/code> is a <b>component<\/b>: a function whose name starts with a capital letter and that returns JSX, a description of what to draw. It receives <code>{ name, price }<\/code> as its input (props).&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 4, &quot;end&quot;: 5, &quot;title&quot;: &quot;Return the JSX&quot;, &quot;say&quot;: &quot;<code>return<\/code> hands back JSX: a description of what this component should look like. React turns it into real page elements.&quot;, &quot;terms&quot;: [[&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Draw article&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;article&amp;gt;<\/code> element. <code>className<\/code> picks the CSS class <code>\&quot;card\&quot;<\/code>.&quot;, &quot;terms&quot;: [[&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Insert a value&quot;, &quot;say&quot;: &quot;The curly braces drop the value of <code>name<\/code> into the page at this spot.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Insert a value&quot;, &quot;say&quot;: &quot;The curly braces drop the value of <code>price<\/code> into the page at this spot.&quot;, &quot;terms&quot;: [[&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Export&quot;, &quot;say&quot;: &quot;Makes <code>DishCard<\/code> the main thing this file shares with other files.&quot;, &quot;terms&quot;: [[&quot;export&quot;, &quot;makes this available to other files&quot;], [&quot;default&quot;, &quot;the main thing a file exports&quot;]]}], &quot;static&quot;: true, &quot;output&quot;: &quot;&quot;, &quot;hm&quot;: 285, &quot;hs&quot;: 100, &quot;H&quot;: 521};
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

Plain CSS is simple and familiar, but every class name is global: it applies to the whole page, whichever component imported the file. If another component's stylesheet also defines `.card`, perhaps for a profile card, the two rules collide, and whichever loads last wins. In a large app, this leads to long, defensive class names such as `dish-card__price` and occasional surprises when one change affects an unrelated screen.

## CSS Modules: class names scoped to one component

A CSS file whose name ends in `.module.css` is a CSS Module. Vite rewrites every class name in it to a unique name, and importing the file gives you an object that maps the names you wrote to the unique names it generated. Two components can then both use a class called `card` without any clash.

```css norun
.card {
  border: 1px solid #d0d7e2;
  border-radius: 10px;
  padding: 12px 16px;
}

.soldOut {
  opacity: 0.5;
}

.veg {
  color: green;
}

.nonVeg {
  color: brown;
}
```

<!-- widget: fsd-08-09-j01 -->
<iframe title="CSS Modules: class names scoped to one component" width="100%" height="521" style="border:0;width:100%;height:521px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;CSS Modules: class names scoped to one component&quot;, &quot;code&quot;: &quot;import styles from \&quot;./DishTile.module.css\&quot;;\n\nfunction DishTile({ name, veg }) {\n  return (\n    <article className={styles.card}>\n      <h3>{name}<\/h3>\n      <span className={veg ? styles.veg : styles.nonVeg}>{veg ? \&quot;Veg\&quot; : \&quot;Non-veg\&quot;}<\/span>\n    <\/article>\n  );\n}\n\nexport default DishTile;&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Import styles&quot;, &quot;say&quot;: &quot;Brings in <code>styles<\/code> from <code>\&quot;./DishTile.module.css\&quot;<\/code> so this file can use it.&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;]]}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Component DishTile&quot;, &quot;say&quot;: &quot;<code>DishTile<\/code> is a <b>component<\/b>: a function whose name starts with a capital letter and that returns JSX, a description of what to draw. It receives <code>{ name, veg }<\/code> as its input (props).&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 4, &quot;end&quot;: 5, &quot;title&quot;: &quot;Return the JSX&quot;, &quot;say&quot;: &quot;<code>return<\/code> hands back JSX: a description of what this component should look like. React turns it into real page elements.&quot;, &quot;terms&quot;: [[&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Draw article&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;article&amp;gt;<\/code> element. <code>className<\/code> picks the CSS class <code>styles.card<\/code>.&quot;, &quot;terms&quot;: [[&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Insert a value&quot;, &quot;say&quot;: &quot;The curly braces drop the value of <code>name<\/code> into the page at this spot.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Choose what to draw&quot;, &quot;say&quot;: &quot;If <code>veg<\/code> is true the first option is drawn, otherwise the second.&quot;, &quot;terms&quot;: [[&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Export&quot;, &quot;say&quot;: &quot;Makes <code>DishTile<\/code> the main thing this file shares with other files.&quot;, &quot;terms&quot;: [[&quot;export&quot;, &quot;makes this available to other files&quot;], [&quot;default&quot;, &quot;the main thing a file exports&quot;]]}], &quot;static&quot;: true, &quot;output&quot;: &quot;&quot;, &quot;hm&quot;: 285, &quot;hs&quot;: 100, &quot;H&quot;: 521};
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

<!-- widget: fsd-08-09-j02 -->
<iframe title="CSS Modules: class names scoped to one component" width="100%" height="519" style="border:0;width:100%;height:519px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;CSS Modules: class names scoped to one component&quot;, &quot;code&quot;: &quot;import DishCard from \&quot;./DishCard.jsx\&quot;;\nimport DishTile from \&quot;./DishTile.jsx\&quot;;\n\nfunction App() {\n  return (\n    <>\n      <DishCard name=\&quot;Masala Dosa\&quot; price={60} />\n      <DishTile name=\&quot;Chicken 65\&quot; veg={false} />\n    <\/>\n  );\n}\n\nexport default App;&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Import DishCard&quot;, &quot;say&quot;: &quot;Brings in <code>DishCard<\/code> from <code>\&quot;./DishCard.jsx\&quot;<\/code> so this file can use it.&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;]]}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Import DishTile&quot;, &quot;say&quot;: &quot;Brings in <code>DishTile<\/code> from <code>\&quot;./DishTile.jsx\&quot;<\/code> so this file can use it.&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;]]}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Component App&quot;, &quot;say&quot;: &quot;<code>App<\/code> is a <b>component<\/b>: a function whose name starts with a capital letter and that returns JSX, a description of what to draw. It takes no props.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 5, &quot;end&quot;: 6, &quot;title&quot;: &quot;Return the JSX&quot;, &quot;say&quot;: &quot;<code>return<\/code> hands back JSX: a description of what this component should look like. React turns it into real page elements.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Draw DishCard&quot;, &quot;say&quot;: &quot;Uses your component <code>DishCard<\/code>. It receives <code>name<\/code> = <code>\&quot;Masala Dosa\&quot;<\/code> as a prop. It receives <code>price<\/code> = <code>60<\/code> as a prop.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Draw DishTile&quot;, &quot;say&quot;: &quot;Uses your component <code>DishTile<\/code>. It receives <code>name<\/code> = <code>\&quot;Chicken 65\&quot;<\/code> as a prop. It receives <code>veg<\/code> = <code>false<\/code> as a prop.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Export&quot;, &quot;say&quot;: &quot;Makes <code>App<\/code> the main thing this file shares with other files.&quot;, &quot;terms&quot;: [[&quot;export&quot;, &quot;makes this available to other files&quot;], [&quot;default&quot;, &quot;the main thing a file exports&quot;]]}], &quot;static&quot;: true, &quot;output&quot;: &quot;&quot;, &quot;hm&quot;: 306, &quot;hs&quot;: 77, &quot;H&quot;: 519};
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

Building the project shows what Vite did with the two stylesheets. The plain CSS file's selectors are unchanged, while every class in the module has been renamed:

```bash norun
npx vite build > /dev/null 2>&1
cat dist/assets/*.css | tr '}' '\n' | grep -o -E '^\.[A-Za-z_0-9-]+( h3)?'
```

```text
.card
.card h3
.price
._card_oopqq_1
._soldOut_oopqq_7
._veg_oopqq_11
._nonVeg_oopqq_15
```

`.card` from `DishCard.css` stayed `.card`. The module's `card`, `veg` and `nonVeg` became new names made of the original name, a short hash calculated from the file, and a number, which no other file will ever produce. In the component, `styles.card` holds the renamed class, so the JSX does not change when the generated names do. Class names in CSS Modules are written in camelCase, such as `soldOut`, so that they can be read as properties of `styles`.

## Choosing classes with JavaScript

Styles usually depend on props or state: a sold-out dish looks faded, a selected category tab is highlighted. Since `className` is just a string, it can be built with any JavaScript expression. A template string or an array joined with spaces works for any number of conditional classes:

![A class name can be chosen from state so the style follows the data](images/u08-09-conditional-class.png)

> A class name can be chosen from state so the style follows the data

<!-- widget: fsd-08-09-j03 -->
<iframe title="Choosing classes with JavaScript" width="100%" height="676" style="border:0;width:100%;height:676px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Choosing classes with JavaScript&quot;, &quot;code&quot;: &quot;import { useState } from \&quot;react\&quot;;\nimport \&quot;./CategoryTabs.css\&quot;;\n\nconst CATEGORIES = [\&quot;Breakfast\&quot;, \&quot;Lunch\&quot;, \&quot;Snacks\&quot;];\n\nfunction CategoryTabs({ soldOut = [] }) {\n  const [active, setActive] = useState(\&quot;Breakfast\&quot;);\n  return (\n    <nav>\n      {CATEGORIES.map((c) => {\n        const classes = [\&quot;tab\&quot;, c === active &amp;&amp; \&quot;tab-active\&quot;, soldOut.includes(c) &amp;&amp; \&quot;tab-disabled\&quot;]\n          .filter(Boolean)\n          .join(\&quot; \&quot;);\n        return (\n          <button key={c} className={classes} onClick={() => setActive(c)} disabled={soldOut.includes(c)}>\n            {c}\n          <\/button>\n        );\n      })}\n    <\/nav>\n  );\n}\n\nexport default CategoryTabs;&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Import useState&quot;, &quot;say&quot;: &quot;Brings in <code>useState<\/code> from <code>\&quot;react\&quot;<\/code> so this file can use it.&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;], [&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Import \&quot;./CategoryTabs.css\&quot;&quot;, &quot;say&quot;: &quot;Loads <code>\&quot;./CategoryTabs.css\&quot;<\/code> for its effect (for example a stylesheet).&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;]]}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store CATEGORIES&quot;, &quot;say&quot;: &quot;Works out the value (an array of 3 items) and stores it in <code>CATEGORIES<\/code>, a name that is never reassigned.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Component CategoryTabs&quot;, &quot;say&quot;: &quot;<code>CategoryTabs<\/code> is a <b>component<\/b>: a function whose name starts with a capital letter and that returns JSX, a description of what to draw. It receives <code>{ soldOut }<\/code> as its input (props).&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;State: active&quot;, &quot;say&quot;: &quot;<code>useState<\/code> creates a piece of memory called <code>active<\/code>, starting at <code>\&quot;Breakfast\&quot;<\/code>. <code>setActive<\/code> is the only correct way to change it; calling it makes React redraw the component.&quot;, &quot;terms&quot;: [[&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 8, &quot;end&quot;: 9, &quot;title&quot;: &quot;Return the JSX&quot;, &quot;say&quot;: &quot;<code>return<\/code> hands back JSX: a description of what this component should look like. React turns it into real page elements.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Draw nav&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;nav&amp;gt;<\/code> element.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Build a list&quot;, &quot;say&quot;: &quot;<code>CATEGORIES.map<\/code> runs a function for every item and returns one element per item. React draws them all. Each element needs a <code>key<\/code> so React can tell the items apart.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 24, &quot;end&quot;: 24, &quot;title&quot;: &quot;Export&quot;, &quot;say&quot;: &quot;Makes <code>CategoryTabs<\/code> the main thing this file shares with other files.&quot;, &quot;terms&quot;: [[&quot;export&quot;, &quot;makes this available to other files&quot;], [&quot;default&quot;, &quot;the main thing a file exports&quot;]]}], &quot;static&quot;: true, &quot;output&quot;: &quot;&quot;, &quot;hm&quot;: 440, &quot;hs&quot;: 100, &quot;H&quot;: 676};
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

```css norun
.tab { border: none; padding: 6px 14px; border-radius: 16px; background: #eef2f7; }
.tab-active { background: #2a78d6; color: white; }
.tab-disabled { opacity: 0.4; }
```


Rendered with Snacks sold out, then after clicking Lunch:

```text
initially:
<nav>
  <button class="tab tab-active">Breakfast</button>
  <button class="tab">Lunch</button>
  <button class="tab tab-disabled" disabled="">Snacks</button>
</nav>
after clicking Lunch:
<nav>
  <button class="tab">Breakfast</button>
  <button class="tab tab-active">Lunch</button>
  <button class="tab tab-disabled" disabled="">Snacks</button>
</nav>
```

`c === active && "tab-active"` evaluates to either `false` or the class name, `filter(Boolean)` drops the `false` values, and `join(" ")` produces the final string. When the active tab changed, React re-rendered and only the class names on the two affected buttons changed. Many projects use a tiny library called `clsx` that does the same thing with a shorter syntax, `clsx("tab", { "tab-active": c === active })`.

With CSS Modules, the same technique works with the module's names: `[styles.card, !available && styles.soldOut].filter(Boolean).join(" ")`.

## Inline styles for computed values

The `style` prop takes a JavaScript object whose keys are CSS properties in camelCase and whose values are strings or numbers (numbers mean pixels for size properties). Inline styles suit values calculated at run time, such as the width of a progress bar:

<!-- widget: fsd-08-09-j04 -->
<iframe title="Inline styles for computed values" width="100%" height="667" style="border:0;width:100%;height:667px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Inline styles for computed values&quot;, &quot;code&quot;: &quot;function SpiceMeter({ level }) {\n  const percent = Math.min(level, 5) * 20;\n  return (\n    <div style={{ background: \&quot;#eee\&quot;, width: 150, borderRadius: 4 }}>\n      <div style={{ width: `${percent}%`, height: 8, background: level >= 4 ? \&quot;crimson\&quot; : \&quot;orange\&quot;, borderRadius: 4 }} />\n    <\/div>\n  );\n}\n\nexport default SpiceMeter;&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Component SpiceMeter&quot;, &quot;say&quot;: &quot;<code>SpiceMeter<\/code> is a <b>component<\/b>: a function whose name starts with a capital letter and that returns JSX, a description of what to draw. It receives <code>{ level }<\/code> as its input (props).&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Store percent&quot;, &quot;say&quot;: &quot;Works out the value and stores it in <code>percent<\/code>, a name that is never reassigned.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 3, &quot;end&quot;: 4, &quot;title&quot;: &quot;Return the JSX&quot;, &quot;say&quot;: &quot;<code>return<\/code> hands back JSX: a description of what this component should look like. React turns it into real page elements.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Draw div&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;div&amp;gt;<\/code> element.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Export&quot;, &quot;say&quot;: &quot;Makes <code>SpiceMeter<\/code> the main thing this file shares with other files.&quot;, &quot;terms&quot;: [[&quot;export&quot;, &quot;makes this available to other files&quot;], [&quot;default&quot;, &quot;the main thing a file exports&quot;]]}], &quot;static&quot;: true, &quot;output&quot;: &quot;<div style=\&quot;background: rgb(238, 238, 238); width: 150px; border-radius: 4px;\&quot;>\n  <div style=\&quot;width: 40%; height: 8px; background: orange; border-radius: 4px;\&quot;>\n  <\/div>\n<\/div>\n<div style=\&quot;background: rgb(238, 238, 238); width: 150px; border-radius: 4px;\&quot;>\n  <div style=\&quot;width: 100%; height: 8px; background: crimson; border-radius: 4px;\&quot;>\n  <\/div>\n<\/div>&quot;, &quot;hm&quot;: 431, &quot;hs&quot;: 100, &quot;H&quot;: 667};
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

React converted `borderRadius: 4` to `border-radius: 4px` and `width: 150` to `width: 150px`. Inline styles cannot express hover effects, media queries or animations, and repeating them on many elements is hard to maintain, so use them sparingly, for values that genuinely change with data.

## Choosing an approach

| Approach | Scope | Best for |
|---|---|---|
| Plain CSS file (`index.css`) | Whole page | Site-wide basics: fonts, colours, resets, layout of the page |
| Plain CSS imported by a component | Whole page, despite the import | Small apps, or carefully prefixed class names |
| CSS Module (`*.module.css`) | One component | Component styles in apps of any size |
| `className` built from props or state | Whatever the classes define | Visual states: active, disabled, error, sold out |
| `style={{ ... }}` | One element | Values computed at run time |

Many teams also use utility-class frameworks such as Tailwind CSS, or component libraries such as Material UI, which build on the same ideas. Whatever tool is chosen, the principle is the same: the component's props and state decide which styles apply, and the styles are kept close to the component they belong to.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-08-09-revise -->
<iframe title="Practice: Styling React Components" width="100%" height="635" style="border:0;width:100%;height:635px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Styling React Components&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Join class names&quot;, &quot;story&quot;: &quot;Conditional styling builds a class string from several parts.&quot;, &quot;ask&quot;: &quot;Write `cx(...parts)` returning the truthy parts joined by a space, e.g. `cx('card', false, 'active')` gives `'card active'`.&quot;, &quot;starter&quot;: &quot;function cx(...parts) {\n  \n}&quot;, &quot;solution&quot;: &quot;function cx(...parts) {\n  return parts.filter(Boolean).join(' ');\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;cx('card',false,'active')&quot;, &quot;expect&quot;: &quot;card active&quot;}, {&quot;call&quot;: &quot;cx()&quot;, &quot;expect&quot;: &quot;&quot;}], &quot;hint&quot;: &quot;`filter(Boolean)` drops false, empty and undefined.&quot;, &quot;lang&quot;: &quot;js&quot;}, {&quot;title&quot;: &quot;Inline style objects&quot;, &quot;story&quot;: &quot;Inline styles use camelCase keys in a JavaScript object, but CSS needs kebab-case text.&quot;, &quot;ask&quot;: &quot;Write `toCss(style)` converting `{fontSize: '12px', backgroundColor: 'red'}` to `'font-size:12px;background-color:red'`.&quot;, &quot;starter&quot;: &quot;function toCss(style) {\n  \n}&quot;, &quot;solution&quot;: &quot;function toCss(style) {\n  return Object.entries(style)\n    .map(([k, v]) => k.replace(/[A-Z]/g, c => '-' + c.toLowerCase()) + ':' + v)\n    .join(';');\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;toCss({fontSize:'12px',backgroundColor:'red'})&quot;, &quot;expect&quot;: &quot;font-size:12px;background-color:red&quot;}], &quot;hint&quot;: &quot;Insert a hyphen before each capital letter and lowercase it.&quot;, &quot;lang&quot;: &quot;js&quot;}, {&quot;title&quot;: &quot;A conditional style&quot;, &quot;story&quot;: &quot;A sold-out dish card turns grey.&quot;, &quot;ask&quot;: &quot;Write `cardStyle(soldOut)` returning `{ opacity: 0.5 }` when sold out and `{ opacity: 1 }` otherwise.&quot;, &quot;starter&quot;: &quot;function cardStyle(soldOut) {\n  \n}&quot;, &quot;solution&quot;: &quot;function cardStyle(soldOut) {\n  return { opacity: soldOut ? 0.5 : 1 };\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;cardStyle(true)&quot;, &quot;expect&quot;: {&quot;opacity&quot;: 0.5}}, {&quot;call&quot;: &quot;cardStyle(false)&quot;, &quot;expect&quot;: {&quot;opacity&quot;: 1}}], &quot;hint&quot;: &quot;Compute the style from the data.&quot;, &quot;lang&quot;: &quot;js&quot;}]};const $=i=>document.getElementById(i);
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
