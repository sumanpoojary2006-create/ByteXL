## The round trip of a form

A librarian fills in an "Add a book" form in the React app and presses Save. Several things must happen in order. The form's values are collected from state and sent to the API as JSON. While the request is in progress, the Save button is disabled so the book is not added twice. If Django REST Framework accepts the data, it answers 201 with the new book, and the form clears and confirms. If it rejects the data, it answers 400 with a JSON object of field errors, and each message must appear beside the right input, with everything the librarian typed still in place.

Sending a form to an API involves several steps in a row: collecting the values, sending them, handling success and showing any errors the server returns. Each step can fail, and a good form handles every one. This is the pattern behind sign-up, add and edit screens throughout the application.

![A form's data goes to the API and its answer returns as success or field errors](images/u09-03-form-round-trip.png)

> A form's data goes to the API and its answer returns as success or field errors

Getting this round trip right is most of the work in a full-stack form. The validation rules live in one place, the API's serializer and model, and the React form's job is to send the data faithfully and display what the server says.

The examples use the library's API on `http://127.0.0.1:8000/api/`, where `GET /api/authors/` lists authors and `POST /api/books/` creates a book with a title, an author ID, a genre code, a published year and a number of copies. The API's book serializer rejects an empty title, a missing year, an unknown author and an invalid genre. The React form ran in a simulated browser against that live API; the results are shown below the code.

<!-- widget: fsd-09-03-j00 -->
<iframe title="The round trip of a form" width="100%" height="352" style="border:0;width:100%;height:352px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;The round trip of a form&quot;, &quot;code&quot;: &quot;import axios from \&quot;axios\&quot;;\n\nconst api = axios.create({ baseURL: \&quot;http://127.0.0.1:8000/api\&quot; });\n\nexport default api;&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Import axios&quot;, &quot;say&quot;: &quot;Brings in <code>axios<\/code> from <code>\&quot;axios\&quot;<\/code> so this file can use it.&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;], [&quot;axios&quot;, &quot;a library for sending requests to an API&quot;]]}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Store api&quot;, &quot;say&quot;: &quot;Works out the value and stores it in <code>api<\/code>, a name that is never reassigned.&quot;, &quot;terms&quot;: [[&quot;axios&quot;, &quot;a library for sending requests to an API&quot;]]}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Export&quot;, &quot;say&quot;: &quot;Makes <code>api<\/code> the main thing this file shares with other files.&quot;, &quot;terms&quot;: [[&quot;export&quot;, &quot;makes this available to other files&quot;], [&quot;default&quot;, &quot;the main thing a file exports&quot;]]}], &quot;static&quot;: true, &quot;output&quot;: &quot;&quot;, &quot;hm&quot;: 139, &quot;hs&quot;: 77, &quot;H&quot;: 352};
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

## The form component

The form keeps its values in one state object, as any controlled form does, plus three more pieces of state for the round trip: the field errors from the server, whether a request is in progress, and a success message. A small effect loads the authors for the drop-down.

<!-- widget: fsd-09-03-j01 -->
<iframe title="The form component" width="100%" height="676" style="border:0;width:100%;height:676px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;The form component&quot;, &quot;code&quot;: &quot;import { useEffect, useState } from \&quot;react\&quot;;\nimport api from \&quot;./api.js\&quot;;\n\nconst EMPTY = { title: \&quot;\&quot;, author: \&quot;\&quot;, genre: \&quot;FIC\&quot;, published_year: \&quot;\&quot;, copies: \&quot;1\&quot; };\n\nfunction AddBookForm() {\n  const [form, setForm] = useState(EMPTY);\n  const [authors, setAuthors] = useState([]);\n  const [errors, setErrors] = useState({});\n  const [saving, setSaving] = useState(false);\n  const [saved, setSaved] = useState(\&quot;\&quot;);\n\n  useEffect(() => {\n    api.get(\&quot;/authors/\&quot;).then((r) => setAuthors(r.data));\n  }, []);\n\n  function handleChange(e) {\n    setForm({ ...form, [e.target.name]: e.target.value });\n    setErrors({ ...errors, [e.target.name]: undefined });\n  }\n\n  async function handleSubmit(e) {\n    e.preventDefault();\n    setSaving(true);\n    setSaved(\&quot;\&quot;);\n    try {\n      const payload = {\n        ...form,\n        author: form.author ? Number(form.author) : null,\n        published_year: form.published_year === \&quot;\&quot; ? null : Number(form.published_year),\n        copies: Number(form.copies),\n      };\n      const response = await api.post(\&quot;/books/\&quot;, payload);\n      setSaved(`Saved \&quot;${response.data.title}\&quot; with ID ${response.data.id}.`);\n      setForm(EMPTY);\n      setErrors({});\n    } catch (err) {\n      if (err.response &amp;&amp; err.response.status === 400) {\n        setErrors(err.response.data);\n      } else {\n        setErrors({ non_field_errors: [\&quot;Could not reach the server. Please try again.\&quot;] });\n      }\n    } finally {\n      setSaving(false);\n    }\n  }\n\n  const fieldError = (name) => errors[name] &amp;&amp; <span className=\&quot;error\&quot;>{errors[name][0]}<\/span>;\n\n  return (\n    <form onSubmit={handleSubmit} noValidate>\n      {errors.non_field_errors &amp;&amp; <p className=\&quot;error\&quot;>{errors.non_field_errors[0]}<\/p>}\n      <label>Title <input name=\&quot;title\&quot; value={form.title} onChange={handleChange} /><\/label> {fieldError(\&quot;title\&quot;)}\n      <label>Author\n        <select name=\&quot;author\&quot; value={form.author} onChange={handleChange}>\n          <option value=\&quot;\&quot;>Choose an author<\/option>\n          {authors.map((a) => <option key={a.id} value={a.id}>{a.name}<\/option>)}\n        <\/select>\n      <\/label> {fieldError(\&quot;author\&quot;)}\n      <label>Genre\n        <select name=\&quot;genre\&quot; value={form.genre} onChange={handleChange}>\n          <option value=\&quot;FIC\&quot;>Fiction<\/option>\n          <option value=\&quot;BIO\&quot;>Biography<\/option>\n          <option value=\&quot;HIS\&quot;>History<\/option>\n        <\/select>\n      <\/label>\n      <label>Year <input name=\&quot;published_year\&quot; type=\&quot;number\&quot; value={form.published_year} onChange={handleChange} /><\/label> {fieldError(\&quot;published_year\&quot;)}\n      <label>Copies <input name=\&quot;copies\&quot; type=\&quot;number\&quot; value={form.copies} onChange={handleChange} /><\/label> {fieldError(\&quot;copies\&quot;)}\n      <button type=\&quot;submit\&quot; disabled={saving}>{saving ? \&quot;Saving...\&quot; : \&quot;Save\&quot;}<\/button>\n      {saved &amp;&amp; <p className=\&quot;saved\&quot;>{saved}<\/p>}\n    <\/form>\n  );\n}\n\nexport default AddBookForm;&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Import useEffect, useState&quot;, &quot;say&quot;: &quot;Brings in <code>useEffect, useState<\/code> from <code>\&quot;react\&quot;<\/code> so this file can use it.&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;], [&quot;useEffect&quot;, &quot;runs code after the screen is drawn, for work like fetching data or setting a timer&quot;], [&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Import api&quot;, &quot;say&quot;: &quot;Brings in <code>api<\/code> from <code>\&quot;./api.js\&quot;<\/code> so this file can use it.&quot;, &quot;terms&quot;: [[&quot;import&quot;, &quot;brings something in from another file&quot;]]}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store EMPTY&quot;, &quot;say&quot;: &quot;Works out the value (an object with 5 properties) and stores it in <code>EMPTY<\/code>, a name that is never reassigned.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Component AddBookForm&quot;, &quot;say&quot;: &quot;<code>AddBookForm<\/code> is a <b>component<\/b>: a function whose name starts with a capital letter and that returns JSX, a description of what to draw. It takes no props.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;State: form&quot;, &quot;say&quot;: &quot;<code>useState<\/code> creates a piece of memory called <code>form<\/code>, starting at <code>EMPTY<\/code>. <code>setForm<\/code> is the only correct way to change it; calling it makes React redraw the component.&quot;, &quot;terms&quot;: [[&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;State: authors&quot;, &quot;say&quot;: &quot;<code>useState<\/code> creates a piece of memory called <code>authors<\/code>, starting at <code>[]<\/code>. <code>setAuthors<\/code> is the only correct way to change it; calling it makes React redraw the component.&quot;, &quot;terms&quot;: [[&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;State: errors&quot;, &quot;say&quot;: &quot;<code>useState<\/code> creates a piece of memory called <code>errors<\/code>, starting at <code>{}<\/code>. <code>setErrors<\/code> is the only correct way to change it; calling it makes React redraw the component.&quot;, &quot;terms&quot;: [[&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;State: saving&quot;, &quot;say&quot;: &quot;<code>useState<\/code> creates a piece of memory called <code>saving<\/code>, starting at <code>false<\/code>. <code>setSaving<\/code> is the only correct way to change it; calling it makes React redraw the component.&quot;, &quot;terms&quot;: [[&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;State: saved&quot;, &quot;say&quot;: &quot;<code>useState<\/code> creates a piece of memory called <code>saved<\/code>, starting at <code>\&quot;\&quot;<\/code>. <code>setSaved<\/code> is the only correct way to change it; calling it makes React redraw the component.&quot;, &quot;terms&quot;: [[&quot;useState&quot;, &quot;gives a component a memory: it returns the current value and a function to change it&quot;]]}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;useEffect&quot;, &quot;say&quot;: &quot;<code>useEffect<\/code> runs code <em>after<\/em> the screen is drawn. The empty list <code>[]<\/code> means it runs once, after the first draw.&quot;, &quot;terms&quot;: [[&quot;useEffect&quot;, &quot;runs code after the screen is drawn, for work like fetching data or setting a timer&quot;]]}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Call api.get(\&quot;/authors/\&quot;).then&quot;, &quot;say&quot;: &quot;Runs <code>api.get(\&quot;/authors/\&quot;).then((r) =&amp;gt; setAuthors(r.data))<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 17, &quot;end&quot;: 17, &quot;title&quot;: &quot;Function handleChange&quot;, &quot;say&quot;: &quot;Defines <code>handleChange<\/code>, which takes <code>e<\/code>. It runs only when called.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setForm<\/code> stores the new value and tells React to draw the component again with it. <code>{ ...form, [e.target.name]: e.target.value }<\/code> is the new value.&quot;, &quot;terms&quot;: [[&quot;e.target.value&quot;, &quot;the text currently in the input that fired the event&quot;]]}, {&quot;line&quot;: 19, &quot;end&quot;: 19, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setErrors<\/code> stores the new value and tells React to draw the component again with it. <code>{ ...errors, [e.target.name]: undefined }<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 22, &quot;end&quot;: 22, &quot;title&quot;: &quot;Function handleSubmit&quot;, &quot;say&quot;: &quot;Defines <code>handleSubmit<\/code>, which takes <code>e<\/code> and can wait for slow work with <code>await<\/code>. It runs only when called.&quot;, &quot;terms&quot;: [[&quot;async&quot;, &quot;marks a function that waits for slow work&quot;]]}, {&quot;line&quot;: 23, &quot;end&quot;: 23, &quot;title&quot;: &quot;Stop the page reload&quot;, &quot;say&quot;: &quot;A form normally reloads the whole page when submitted. <code>preventDefault()<\/code> stops that, so React can handle the submit itself.&quot;, &quot;terms&quot;: [[&quot;e.preventDefault&quot;, &quot;stops the browser's default action, such as reloading the page on form submit&quot;]]}, {&quot;line&quot;: 24, &quot;end&quot;: 24, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setSaving<\/code> stores the new value and tells React to draw the component again with it. <code>true<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 25, &quot;end&quot;: 25, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setSaved<\/code> stores the new value and tells React to draw the component again with it. <code>\&quot;\&quot;<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 26, &quot;end&quot;: 26, &quot;title&quot;: &quot;try&quot;, &quot;say&quot;: &quot;Tries the lines inside. If something fails, the <code>catch<\/code> block runs instead of crashing.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 27, &quot;end&quot;: 32, &quot;title&quot;: &quot;Store payload&quot;, &quot;say&quot;: &quot;Works out the value (an object with 4 properties) and stores it in <code>payload<\/code>, a name that is never reassigned.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 33, &quot;end&quot;: 33, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Works out the value (waits for ) and stores it in <code>response<\/code>, a name that is never reassigned.&quot;, &quot;terms&quot;: [[&quot;response&quot;, &quot;what the server sent back&quot;], [&quot;await&quot;, &quot;pauses this function until the slow work has finished, without freezing the page&quot;]]}, {&quot;line&quot;: 34, &quot;end&quot;: 34, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setSaved<\/code> stores the new value and tells React to draw the component again with it. <code>`Saved \&quot;${response.data.title}\&quot; with ID ${respo...<\/code> is the new value.&quot;, &quot;terms&quot;: [[&quot;response.data&quot;, &quot;the JSON body of the reply, already turned into data&quot;]]}, {&quot;line&quot;: 35, &quot;end&quot;: 35, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setForm<\/code> stores the new value and tells React to draw the component again with it. <code>EMPTY<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 36, &quot;end&quot;: 36, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setErrors<\/code> stores the new value and tells React to draw the component again with it. <code>{}<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 37, &quot;end&quot;: 37, &quot;title&quot;: &quot;catch&quot;, &quot;say&quot;: &quot;If anything above fails, the error lands here as <code>err<\/code>.&quot;, &quot;terms&quot;: [[&quot;catch&quot;, &quot;runs when the work fails&quot;], [&quot;error&quot;, &quot;what went wrong&quot;]]}, {&quot;line&quot;: 38, &quot;end&quot;: 38, &quot;title&quot;: &quot;Check a condition&quot;, &quot;say&quot;: &quot;Tests <code>err.response &amp;amp;&amp;amp; err.response.status === 400<\/code>. The block below runs only when it is true.&quot;, &quot;terms&quot;: [[&quot;&amp;&amp;&quot;, &quot;shows the right side only when the left side is true&quot;]]}, {&quot;line&quot;: 39, &quot;end&quot;: 39, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setErrors<\/code> stores the new value and tells React to draw the component again with it. <code>err.response.data<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 41, &quot;end&quot;: 41, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setErrors<\/code> stores the new value and tells React to draw the component again with it. <code>{ non_field_errors: [\&quot;Could not reach the serve...<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 43, &quot;end&quot;: 43, &quot;title&quot;: &quot;finally&quot;, &quot;say&quot;: &quot;Runs at the end whether the work succeeded or failed.&quot;, &quot;terms&quot;: [[&quot;finally&quot;, &quot;runs at the end whether it worked or not&quot;]]}, {&quot;line&quot;: 44, &quot;end&quot;: 44, &quot;title&quot;: &quot;Change state&quot;, &quot;say&quot;: &quot;<code>setSaving<\/code> stores the new value and tells React to draw the component again with it. <code>false<\/code> is the new value.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 48, &quot;end&quot;: 48, &quot;title&quot;: &quot;Function fieldError&quot;, &quot;say&quot;: &quot;Defines the function <code>fieldError<\/code>, which takes <code>name<\/code>. It runs when something calls it, for example an event.&quot;, &quot;terms&quot;: [[&quot;error&quot;, &quot;what went wrong&quot;], [&quot;&amp;&amp;&quot;, &quot;shows the right side only when the left side is true&quot;], [&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 50, &quot;end&quot;: 51, &quot;title&quot;: &quot;Return the JSX&quot;, &quot;say&quot;: &quot;<code>return<\/code> hands back JSX: a description of what this component should look like. React turns it into real page elements.&quot;, &quot;terms&quot;: [[&quot;onSubmit&quot;, &quot;runs a function when the form is submitted&quot;]]}, {&quot;line&quot;: 51, &quot;end&quot;: 51, &quot;title&quot;: &quot;Draw form&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;form&amp;gt;<\/code> element. <code>onSubmit<\/code> runs <code>handleSubmit<\/code> when the user does it.&quot;, &quot;terms&quot;: [[&quot;onSubmit&quot;, &quot;runs a function when the form is submitted&quot;]]}, {&quot;line&quot;: 52, &quot;end&quot;: 52, &quot;title&quot;: &quot;Show only if true&quot;, &quot;say&quot;: &quot;The right side is drawn only when <code>errors.non_field_errors<\/code> is true; otherwise nothing is drawn.&quot;, &quot;terms&quot;: [[&quot;error&quot;, &quot;what went wrong&quot;], [&quot;&amp;&amp;&quot;, &quot;shows the right side only when the left side is true&quot;], [&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 53, &quot;end&quot;: 53, &quot;title&quot;: &quot;Element input&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;input&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>form.title<\/code> in the field, so the screen always matches the state. <code>onChange<\/code> runs <code>handleChange<\/code> when the user does it.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 53, &quot;end&quot;: 53, &quot;title&quot;: &quot;Insert a value&quot;, &quot;say&quot;: &quot;The curly braces drop the value of <code>fieldError(\&quot;title\&quot;)<\/code> into the page at this spot.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 55, &quot;end&quot;: 55, &quot;title&quot;: &quot;Element select&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;select&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>form.author<\/code> in the field, so the screen always matches the state. <code>onChange<\/code> runs <code>handleChange<\/code> when the user does it.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 56, &quot;end&quot;: 56, &quot;title&quot;: &quot;Element option&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;option&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>\&quot;\&quot;<\/code> in the field, so the screen always matches the state.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;]]}, {&quot;line&quot;: 57, &quot;end&quot;: 57, &quot;title&quot;: &quot;Build a list&quot;, &quot;say&quot;: &quot;<code>authors.map<\/code> runs a function for every item and returns one element per item. React draws them all. Each element needs a <code>key<\/code> so React can tell the items apart.&quot;, &quot;terms&quot;: [[&quot;key&quot;, &quot;a stable label that lets React tell list items apart&quot;], [&quot;value&quot;, &quot;the text shown in an input&quot;]]}, {&quot;line&quot;: 59, &quot;end&quot;: 59, &quot;title&quot;: &quot;Insert a value&quot;, &quot;say&quot;: &quot;The curly braces drop the value of <code>fieldError(\&quot;author\&quot;)<\/code> into the page at this spot.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 61, &quot;end&quot;: 61, &quot;title&quot;: &quot;Element select&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;select&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>form.genre<\/code> in the field, so the screen always matches the state. <code>onChange<\/code> runs <code>handleChange<\/code> when the user does it.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 62, &quot;end&quot;: 62, &quot;title&quot;: &quot;Element option&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;option&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>\&quot;FIC\&quot;<\/code> in the field, so the screen always matches the state.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;]]}, {&quot;line&quot;: 63, &quot;end&quot;: 63, &quot;title&quot;: &quot;Element option&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;option&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>\&quot;BIO\&quot;<\/code> in the field, so the screen always matches the state.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;]]}, {&quot;line&quot;: 64, &quot;end&quot;: 64, &quot;title&quot;: &quot;Element option&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;option&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>\&quot;HIS\&quot;<\/code> in the field, so the screen always matches the state.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;]]}, {&quot;line&quot;: 67, &quot;end&quot;: 67, &quot;title&quot;: &quot;Element input&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;input&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>form.published_year<\/code> in the field, so the screen always matches the state. <code>onChange<\/code> runs <code>handleChange<\/code> when the user does it.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 67, &quot;end&quot;: 67, &quot;title&quot;: &quot;Insert a value&quot;, &quot;say&quot;: &quot;The curly braces drop the value of <code>fieldError(\&quot;published_year\&quot;)<\/code> into the page at this spot.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 68, &quot;end&quot;: 68, &quot;title&quot;: &quot;Element input&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;input&amp;gt;<\/code> element inside its parent. <code>value<\/code> shows <code>form.copies<\/code> in the field, so the screen always matches the state. <code>onChange<\/code> runs <code>handleChange<\/code> when the user does it.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 68, &quot;end&quot;: 68, &quot;title&quot;: &quot;Insert a value&quot;, &quot;say&quot;: &quot;The curly braces drop the value of <code>fieldError(\&quot;copies\&quot;)<\/code> into the page at this spot.&quot;, &quot;terms&quot;: [[&quot;value&quot;, &quot;the text shown in an input&quot;], [&quot;onChange&quot;, &quot;runs a function every time the input's value changes&quot;]]}, {&quot;line&quot;: 69, &quot;end&quot;: 69, &quot;title&quot;: &quot;Element button&quot;, &quot;say&quot;: &quot;Draws a <code>&amp;lt;button&amp;gt;<\/code> element inside its parent.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 69, &quot;end&quot;: 69, &quot;title&quot;: &quot;Choose what to draw&quot;, &quot;say&quot;: &quot;If <code>saving<\/code> is true the first option is drawn, otherwise the second.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 70, &quot;end&quot;: 70, &quot;title&quot;: &quot;Show only if true&quot;, &quot;say&quot;: &quot;The right side is drawn only when <code>saved<\/code> is true; otherwise nothing is drawn.&quot;, &quot;terms&quot;: [[&quot;&amp;&amp;&quot;, &quot;shows the right side only when the left side is true&quot;], [&quot;className&quot;, &quot;the CSS class names of an element (class is a reserved word in JavaScript)&quot;]]}, {&quot;line&quot;: 75, &quot;end&quot;: 75, &quot;title&quot;: &quot;Export&quot;, &quot;say&quot;: &quot;Makes <code>AddBookForm<\/code> the main thing this file shares with other files.&quot;, &quot;terms&quot;: [[&quot;export&quot;, &quot;makes this available to other files&quot;], [&quot;default&quot;, &quot;the main thing a file exports&quot;]]}], &quot;static&quot;: true, &quot;output&quot;: &quot;&quot;, &quot;hm&quot;: 440, &quot;hs&quot;: 100, &quot;H&quot;: 676};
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

Three parts of `handleSubmit` deserve attention.

The payload converts types. HTML inputs always produce strings, even `type="number"` ones, so `"1958"` is converted with `Number(...)` before sending, and an empty year becomes `null`. DRF would accept the string `"1958"` for an integer field, but being explicit avoids surprises with values like `""`, which DRF rejects with a less obvious message.

A 400 response's body is stored directly as `errors`. DRF's error format, an object mapping each field name to a list of messages, is exactly what the form needs, so no translation is required. `fieldError("title")` then shows the first message for that field, or nothing.

Errors that are not field errors, such as the server being unreachable, are stored under `non_field_errors`, the same key DRF uses for errors that belong to no single field, so one piece of code displays both.

## Watching the round trip

The form was filled and submitted three times against the running API. First with nothing filled in, then with a title and an impossible year but no author, then with R. K. Narayan chosen and the year corrected:

![The API's error for a field appears beneath that field on the form](images/u09-03-field-errors-shape.png)

> The API's error for a field appears beneath that field on the form

```text
authors in drop-down: A. P. J. Abdul Kalam, R. K. Narayan, Ramachandra Guha
1. submitted empty form:
   errors: This field may not be blank. | This field may not be null. | This field may not be null.
   title box: ""
2. title and year 2049, no author:
   errors: This field may not be null. | Published year cannot be in the future.
   title box: "Mr. Sampath"
3. author chosen, year 1949:
   errors: none
   Saved "Mr. Sampath" with ID 6.
   title box: ""
```

The drop-down was filled from the API. The first submission came back with an error for every required field, phrased by Django REST Framework. The second shows the server's custom year rule and the missing author, while the typed title stayed in its box, so the librarian only fixed what was wrong. The third was accepted, the form cleared itself, and the confirmation used the ID the server assigned. Every rule came from the back end; the form never had to repeat them.

In the third submission, choosing R. K. Narayan sent his ID, 1, which is stored in that option's `value`. He is second in the alphabetical drop-down, but the position does not matter: the API receives the ID, never the label.

## Clearing errors as the user types

`handleChange` removes the error for a field as soon as that field is edited: `setErrors({ ...errors, [e.target.name]: undefined })`. Without that, a corrected field would keep showing its old error until the next submission, which makes users think their correction did not work. Errors for fields the user has not touched remain until the form is submitted again.

## Avoiding double submissions

`saving` is true from the moment the request starts until it finishes, success or failure. The button is disabled and reads "Saving..." during that time. On a slow mobile connection, users often tap a button again when nothing seems to happen; without this guard, each tap would create another identical book. Setting `saving` back to `false` in `finally` guarantees the button comes back even when the request fails.

## Forms that edit existing data

Editing follows the same pattern with two differences: the form starts with the record's current values, fetched with a `GET` when the component appears, and it submits with `PATCH` to the record's URL instead of `POST` to the collection.

| Step | Create form | Edit form |
|---|---|---|
| Initial state | Empty values | Values from `GET /api/books/<id>/` |
| Submit | `api.post("/books/", payload)` | `api.patch(\`/books/${id}/\`, payload)` |
| Success status | 201 Created | 200 OK |
| After success | Clear the form | Show the saved values, or go back to the detail page |
| On 400 | Show field errors | Show field errors |

Sending only the fields that changed with `PATCH` is a good habit for edit forms, because it avoids overwriting a field that someone else changed in the meantime.

## A checklist for API-backed forms

- Convert input strings to the types the API expects before sending.
- Disable the submit button while a request is in progress.
- Show field errors from a 400 response beside their fields, and general errors at the top.
- Keep the user's input after an error; clear it only after success.
- Clear a field's error when the user edits that field.
- Treat the server as the authority on validation; front-end checks are only a convenience.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-09-03-revise -->
<iframe title="Practice: Sending Forms to an API" width="100%" height="605" style="border:0;width:100%;height:605px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Sending Forms to an API&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Convert form values&quot;, &quot;story&quot;: &quot;Form fields arrive as text, but the API expects numbers.&quot;, &quot;ask&quot;: &quot;Write `toPayload(form)` returning `{title, year: Number(year), copies: Number(copies)}` from the text form values.&quot;, &quot;starter&quot;: &quot;function toPayload(form) {\n  \n}&quot;, &quot;solution&quot;: &quot;function toPayload(form) {\n  return { title: form.title.trim(), year: Number(form.year), copies: Number(form.copies) };\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;toPayload({title:' Dosa ',year:'1999',copies:'3'})&quot;, &quot;expect&quot;: {&quot;title&quot;: &quot;Dosa&quot;, &quot;year&quot;: 1999, &quot;copies&quot;: 3}}], &quot;hint&quot;: &quot;`'1999'` and `1999` are different types.&quot;, &quot;lang&quot;: &quot;js&quot;}, {&quot;title&quot;: &quot;Show server errors per field&quot;, &quot;story&quot;: &quot;DRF returns errors like `{title: ['This field is required.']}`.&quot;, &quot;ask&quot;: &quot;Write `fieldErrors(errors)` returning an object with the FIRST message of each field.&quot;, &quot;starter&quot;: &quot;function fieldErrors(errors) {\n  \n}&quot;, &quot;solution&quot;: &quot;function fieldErrors(errors) {\n  const out = {};\n  for (const [k, v] of Object.entries(errors)) out[k] = v[0];\n  return out;\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;fieldErrors({title:['This field is required.','x'],year:['Invalid']})&quot;, &quot;expect&quot;: {&quot;title&quot;: &quot;This field is required.&quot;, &quot;year&quot;: &quot;Invalid&quot;}}], &quot;hint&quot;: &quot;Each value is a list; take the first item.&quot;, &quot;lang&quot;: &quot;js&quot;}, {&quot;title&quot;: &quot;Disable double submit&quot;, &quot;story&quot;: &quot;A Save button must be disabled while a request is in flight.&quot;, &quot;ask&quot;: &quot;Write `canSubmit(form, submitting)` returning `true` only when `submitting` is false and `form.title` is not empty.&quot;, &quot;starter&quot;: &quot;function canSubmit(form, submitting) {\n  \n}&quot;, &quot;solution&quot;: &quot;function canSubmit(form, submitting) {\n  return !submitting &amp;&amp; form.title.trim() !== '';\n}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;canSubmit({title:'A'},false)&quot;, &quot;expect&quot;: true}, {&quot;call&quot;: &quot;canSubmit({title:'A'},true)&quot;, &quot;expect&quot;: false}, {&quot;call&quot;: &quot;canSubmit({title:' '},false)&quot;, &quot;expect&quot;: false}], &quot;hint&quot;: &quot;Two conditions must both hold.&quot;, &quot;lang&quot;: &quot;js&quot;}]};const $=i=>document.getElementById(i);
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
