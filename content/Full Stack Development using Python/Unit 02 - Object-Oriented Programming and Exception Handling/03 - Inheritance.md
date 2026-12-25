## Three classes that are mostly the same

A college portal has three kinds of users: students, faculty and administrators. All three have a name, an email address and a login status. All three can log in and log out. But students also have a roll number and a CGPA, faculty have a department and a list of courses they teach, and administrators have permissions to manage other accounts.

When several classes share most of their behaviour, copying code between them is a recipe for bugs. Inheritance lets one class build on another, adding or changing only what is different. You will use it directly in Django, where your models, forms and views start from classes the framework already provides.

![Three classes repeat the same attributes, which is the problem inheritance solves](images/u02-03-shared-parts.png)

> Three classes repeat the same attributes, which is the problem inheritance solves

Writing three separate classes would mean copying the name, email and login code three times. When the login rule changes (say, emails must be lower-cased before comparison), it has to be fixed in three places, and sooner or later one copy is missed. What the code really wants to say is: "a student is a user, plus some extra things".

Inheritance expresses exactly that. A class can be defined as a child of another class, and it automatically gets all of the parent's attributes and methods. The child then adds what is specific to it, or changes the parent's behaviour where it needs to. The parent is also called the base class or superclass; the child is the derived class or subclass.

## A parent class and a child class

The parent is an ordinary class. The child names its parent in parentheses after its own name.

![A child class inherits the parent's attributes and methods and can add its own](images/u02-03-parent-child-tree.png)

> A child class inherits the parent's attributes and methods and can add its own

<!-- widget: fsd-02-03-00 -->
<iframe title="class User:" width="100%" height="826" style="border:0;width:100%;height:826px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class User:&quot;, &quot;code&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email.strip().lower()\n        self.logged_in = False\n\n    def login(self):\n        self.logged_in = True\n        return f\&quot;{self.name} logged in\&quot;\n\n    def logout(self):\n        self.logged_in = False\n        return f\&quot;{self.name} logged out\&quot;\n\nclass Student(User):\n    pass\n\ns = Student(\&quot;Meera Rao\&quot;, \&quot; Meera.Rao@College.edu.in \&quot;)\nprint(s.email)\nprint(s.login())\nprint(s.logged_in)\nprint(isinstance(s, Student), isinstance(s, User))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class User&quot;, &quot;say&quot;: &quot;Python records a class called <code>User<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class User&quot;, &quot;say&quot;: &quot;Python records a class called <code>User<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Define login&quot;, &quot;say&quot;: &quot;Python records a function called <code>login<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;login&quot;, &quot;function login&quot;, 0, &quot;User()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Define logout&quot;, &quot;say&quot;: &quot;Python records a function called <code>logout<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;login&quot;, &quot;function login&quot;, 0, &quot;User()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 16, &quot;end&quot;: 16, &quot;title&quot;: &quot;Pass&quot;, &quot;say&quot;: &quot;<code>pass<\/code> does nothing; it only fills a place where a statement is required.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Store a result in s&quot;, &quot;say&quot;: &quot;Python works out <code>Student('Meera Rao', ' Meera.Rao@College.edu.in ')<\/code> first, then stores the result under the name <code>s<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;' Meera.Rao@College.edu.in '&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.name&quot;, &quot;say&quot;: &quot;Python works out <code>name<\/code> and stores it in the attribute <code>self.name<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;' Meera.Rao@College.edu.in '&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.email&quot;, &quot;say&quot;: &quot;Python works out <code>email.strip().lower()<\/code> and stores it in the attribute <code>self.email<\/code> of the object. <code>lower<\/code> makes every letter small. <code>strip<\/code> removes spaces (or given characters) from both ends.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;' Meera.Rao@College.edu.in '&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.logged_in&quot;, &quot;say&quot;: &quot;Python works out <code>False<\/code> and stores it in the attribute <code>self.logged_in<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;' Meera.Rao@College.edu.in '&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 19, &quot;end&quot;: 19, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>meera.rao@college.edu.in<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;meera.rao@college.edu.in\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 20, &quot;end&quot;: 20, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;login()&quot;]], &quot;out&quot;: &quot;meera.rao@college.edu.in\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Inside login: set self.logged_in&quot;, &quot;say&quot;: &quot;Python works out <code>True<\/code> and stores it in the attribute <code>self.logged_in<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;login()&quot;]], &quot;out&quot;: &quot;meera.rao@college.edu.in\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>f'{self.name} logged in'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;login()&quot;]], &quot;out&quot;: &quot;meera.rao@college.edu.in\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Meera Rao logged in<\/code> / <code>True<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;meera.rao@college.edu.in\nMeera Rao logged in\nTrue\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 22, &quot;end&quot;: 22, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True True<\/code>. <code>isinstance<\/code> checks whether a value is of a given type.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;meera.rao@college.edu.in\nMeera Rao logged in\nTrue\nTrue True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 568, &quot;hs&quot;: 122, &quot;H&quot;: 826};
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

`Student` has no code of its own, yet it has a working `__init__`, `login` and `logout`, all inherited from `User`. When Python looks up `s.login`, it checks the object, then the `Student` class, then the `User` class, and uses the first match it finds. That search order is why inheritance works.

`isinstance(s, User)` is `True`: a student is a user. This "is a" test is the right way to decide whether inheritance fits. A student is a user, so `Student(User)` makes sense. A student has a hostel room, but a student is not a hostel room, so that relationship belongs in an attribute, not in inheritance.

## Adding attributes with super()

A student needs extra attributes: a roll number and a CGPA. That means `Student` needs its own `__init__`. But the child's `__init__` replaces the parent's, so the name, email and login status would no longer be set unless the child arranges it. `super()` gives access to the parent class, and `super().__init__(...)` runs the parent's initialiser so the child only has to deal with what is new.

<!-- widget: fsd-02-03-01 -->
<iframe title="class Student(User):" width="100%" height="905" style="border:0;width:100%;height:905px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class Student(User):&quot;, &quot;code&quot;: &quot;class Student(User):\n    def __init__(self, name, email, roll_no, cgpa):\n        super().__init__(name, email)\n        self.roll_no = roll_no\n        self.cgpa = cgpa\n\nclass Faculty(User):\n    def __init__(self, name, email, department):\n        super().__init__(name, email)\n        self.department = department\n        self.courses = []\n\n    def assign_course(self, course):\n        self.courses.append(course)\n\ns = Student(\&quot;Meera Rao\&quot;, \&quot;meera@college.edu.in\&quot;, \&quot;22AG1A0517\&quot;, 8.7)\nf = Faculty(\&quot;Dr. Kiran Rao\&quot;, \&quot;kiran.rao@college.edu.in\&quot;, \&quot;CSE\&quot;)\nf.assign_course(\&quot;Full Stack Development\&quot;)\nprint(vars(s))\nprint(vars(f))\nprint(f.login())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email, roll_no, cgpa<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Define class Faculty&quot;, &quot;say&quot;: &quot;Python records a class called <code>Faculty<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Define class Faculty&quot;, &quot;say&quot;: &quot;Python records a class called <code>Faculty<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email, department<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Define assign_course&quot;, &quot;say&quot;: &quot;Python records a function called <code>assign_course<\/code> that takes <code>self, course<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 16, &quot;end&quot;: 16, &quot;title&quot;: &quot;Store a result in s&quot;, &quot;say&quot;: &quot;Python works out <code>Student('Meera Rao', 'meera@college.edu.in', '22AG1A0517', 8.7)<\/code> first, then stores the result under the name <code>s<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'22AG1A0517'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>super().__init__(name, email)<\/code>. <code>super<\/code> reaches the parent class.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'22AG1A0517'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.roll_no&quot;, &quot;say&quot;: &quot;Python works out <code>roll_no<\/code> and stores it in the attribute <code>self.roll_no<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'22AG1A0517'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Set self.cgpa&quot;, &quot;say&quot;: &quot;Python works out <code>cgpa<\/code> and stores it in the attribute <code>self.cgpa<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'22AG1A0517'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 17, &quot;end&quot;: 17, &quot;title&quot;: &quot;Store a result in f&quot;, &quot;say&quot;: &quot;Python works out <code>Faculty('Dr. Kiran Rao', 'kiran.rao@college.edu.in', 'CSE')<\/code> first, then stores the result under the name <code>f<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Dr. Kiran Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'kiran.rao@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;department&quot;, &quot;'CSE'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Inside __init__: run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>super().__init__(name, email)<\/code>. <code>super<\/code> reaches the parent class.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Dr. Kiran Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'kiran.rao@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;department&quot;, &quot;'CSE'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Set self.department&quot;, &quot;say&quot;: &quot;Python works out <code>department<\/code> and stores it in the attribute <code>self.department<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Dr. Kiran Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'kiran.rao@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;department&quot;, &quot;'CSE'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Set self.courses&quot;, &quot;say&quot;: &quot;Python works out <code>[]<\/code> and stores it in the attribute <code>self.courses<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Dr. Kiran Rao'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'kiran.rao@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;department&quot;, &quot;'CSE'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>f.assign_course('Full Stack Development')<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;f&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;assign_course()&quot;], [&quot;course&quot;, &quot;'Full Stack Development'&quot;, 0, &quot;assign_course()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Inside assign_course: call append&quot;, &quot;say&quot;: &quot;Calls <code>append<\/code> on <code>self.courses<\/code>, which adds one value at the end of the list. The call is <code>self.courses.append(course)<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;f&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;assign_course()&quot;], [&quot;course&quot;, &quot;'Full Stack Development'&quot;, 0, &quot;assign_course()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 19, &quot;end&quot;: 19, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>{'name': 'Meera Rao', 'email': 'meera@college.edu.in', 'logged_in': False, 'roll_no': '22AG1A0517', 'cgpa': 8.7}<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;f&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{'name': 'Meera Rao', 'email': 'meera@college.edu.in', 'logged_in': False, 'roll_no': '22AG1A0517', 'cgpa': 8.7}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 20, &quot;end&quot;: 20, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>{'name': 'Dr. Kiran Rao', 'email': 'kiran.rao@college.edu.in', 'logged_in': False, 'department': 'CSE', 'courses': ['Full Stack Development']}<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;f&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{'name': 'Meera Rao', 'email': 'meera@college.edu.in', 'logged_in': False, 'roll_no': '22AG1A0517', 'cgpa': 8.7}\n{'name': 'Dr. Kiran Rao', 'email': 'kiran.rao@college.edu.in', 'logged_in': False, 'department': 'CSE', 'courses': ['Full Stack Development']}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Dr. Kiran Rao logged in<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;f&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{'name': 'Meera Rao', 'email': 'meera@college.edu.in', 'logged_in': False, 'roll_no': '22AG1A0517', 'cgpa': 8.7}\n{'name': 'Dr. Kiran Rao', 'email': 'kiran.rao@college.edu.in', 'logged_in': False, 'department': 'CSE', 'courses': ['Full Stack Development']}\nDr. Kiran Rao logged in\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email.strip().lower()\n        self.logged_in = False\n\n    def login(self):\n        self.logged_in = True\n        return f\&quot;{self.name} logged in\&quot;\n\n    def logout(self):\n        self.logged_in = False\n        return f\&quot;{self.name} logged out\&quot;\n\nclass Student(User):\n    pass\n\ns = Student(\&quot;Meera Rao\&quot;, \&quot; Meera.Rao@College.edu.in \&quot;)\nprint(s.email)\nprint(s.login())\nprint(s.logged_in)\nprint(isinstance(s, Student), isinstance(s, User))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>s<\/code>.&quot;, &quot;hm&quot;: 607, &quot;hs&quot;: 142, &quot;H&quot;: 905};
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

Both children got `name`, `email` and `logged_in` from the parent's `__init__`, plus their own attributes. `Faculty` also added a method, `assign_course`, which students do not have:

<!-- widget: fsd-02-03-02 -->
<iframe title="s.assign_course(&quot;Full Stack Development&quot;)" width="100%" height="458" style="border:0;width:100%;height:458px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;s.assign_course(\&quot;Full Stack Development\&quot;)&quot;, &quot;code&quot;: &quot;s.assign_course(\&quot;Full Stack Development\&quot;)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>s.assign_course('Full Stack Development')<\/code>. This line raises an error, so the program stops here and Python prints the error message.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;f&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Traceback (most recent call last):\n  ...\nAttributeError: 'Student' object has no attribute 'assign_course'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null, &quot;error&quot;: true}], &quot;pre&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;f&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email.strip().lower()\n        self.logged_in = False\n\n    def login(self):\n        self.logged_in = True\n        return f\&quot;{self.name} logged in\&quot;\n\n    def logout(self):\n        self.logged_in = False\n        return f\&quot;{self.name} logged out\&quot;\n\nclass Student(User):\n    pass\n\ns = Student(\&quot;Meera Rao\&quot;, \&quot; Meera.Rao@College.edu.in \&quot;)\nprint(s.email)\nprint(s.login())\nprint(s.logged_in)\nprint(isinstance(s, Student), isinstance(s, User))\nclass Student(User):\n    def __init__(self, name, email, roll_no, cgpa):\n        super().__init__(name, email)\n        self.roll_no = roll_no\n        self.cgpa = cgpa\n\nclass Faculty(User):\n    def __init__(self, name, email, department):\n        super().__init__(name, email)\n        self.department = department\n        self.courses = []\n\n    def assign_course(self, course):\n        self.courses.append(course)\n\ns = Student(\&quot;Meera Rao\&quot;, \&quot;meera@college.edu.in\&quot;, \&quot;22AG1A0517\&quot;, 8.7)\nf = Faculty(\&quot;Dr. Kiran Rao\&quot;, \&quot;kiran.rao@college.edu.in\&quot;, \&quot;CSE\&quot;)\nf.assign_course(\&quot;Full Stack Development\&quot;)\nprint(vars(s))\nprint(vars(f))\nprint(f.login())&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>f<\/code>, <code>s<\/code>.&quot;, &quot;hm&quot;: 168, &quot;hs&quot;: 100, &quot;H&quot;: 458};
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

Inheritance flows in one direction only: children get everything from the parent, but the parent and its other children get nothing from a child.

Forgetting `super().__init__(...)` is a classic mistake. The child's `__init__` runs, the parent's does not, and the attributes the parent would have set simply never exist:

<!-- widget: fsd-02-03-03 -->
<iframe title="class Admin(User):" width="100%" height="606" style="border:0;width:100%;height:606px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class Admin(User):&quot;, &quot;code&quot;: &quot;class Admin(User):\n    def __init__(self, name, email, permissions):\n        self.permissions = permissions\n\na = Admin(\&quot;Sana Fatima\&quot;, \&quot;sana@college.edu.in\&quot;, {\&quot;manage_users\&quot;})\nprint(a.permissions)\nprint(a.login())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class Admin&quot;, &quot;say&quot;: &quot;Python records a class called <code>Admin<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class Admin&quot;, &quot;say&quot;: &quot;Python records a class called <code>Admin<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email, permissions<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Store a result in a&quot;, &quot;say&quot;: &quot;Python works out <code>Admin('Sana Fatima', 'sana@college.edu.in', {'manage_users'})<\/code> first, then stores the result under the name <code>a<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Admin&quot;, &quot;class Admin&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Admin object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Sana Fatima'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'sana@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;permissions&quot;, &quot;{'manage_users'}&quot;, 4395015520, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.permissions&quot;, &quot;say&quot;: &quot;Python works out <code>permissions<\/code> and stores it in the attribute <code>self.permissions<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Admin&quot;, &quot;class Admin&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Admin object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Sana Fatima'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'sana@college.edu.in'&quot;, 0, &quot;__init__()&quot;], [&quot;permissions&quot;, &quot;{'manage_users'}&quot;, 4395015520, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>{'manage_users'}<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Admin&quot;, &quot;class Admin&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;Admin object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{'manage_users'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Traceback (most recent call last):<\/code> / <code>  ...<\/code> / <code>AttributeError: 'Admin' object has no attribute 'name'<\/code>. This line raises an error, so the program stops here and Python prints the error message.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;Admin&quot;, &quot;class Admin&quot;, 0, &quot;&quot;], [&quot;a&quot;, &quot;Admin object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{'manage_users'}\nTraceback (most recent call last):\n  ...\nAttributeError: 'Admin' object has no attribute 'name'\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null, &quot;error&quot;: true}], &quot;pre&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;s&quot;, &quot;Student object&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email.strip().lower()\n        self.logged_in = False\n\n    def login(self):\n        self.logged_in = True\n        return f\&quot;{self.name} logged in\&quot;\n\n    def logout(self):\n        self.logged_in = False\n        return f\&quot;{self.name} logged out\&quot;\n\nclass Student(User):\n    pass\n\ns = Student(\&quot;Meera Rao\&quot;, \&quot; Meera.Rao@College.edu.in \&quot;)\nprint(s.email)\nprint(s.login())\nprint(s.logged_in)\nprint(isinstance(s, Student), isinstance(s, User))&quot;, &quot;note&quot;: &quot;Code from earlier in the reading has already run, so these names exist: <code>s<\/code>.&quot;, &quot;hm&quot;: 308, &quot;hs&quot;: 142, &quot;H&quot;: 606};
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

Creating the admin worked and `permissions` is there, but the inherited `login` method fails, because it reads `self.name`, and `name` was never set: the code that sets it lives in the parent's `__init__`, which was skipped. The error points at `login`, which is not where the mistake is; the real cause is the missing `super().__init__(name, email)` in `Admin`.

## Overriding methods

A child can define a method with the same name as one in the parent. The child's version then takes over for objects of the child class. This is called overriding, and it is how children change inherited behaviour.

![A child class can override a method so the same call gives its own behaviour](images/u02-03-override-greeting.png)

> A child class can override a method so the same call gives its own behaviour

Suppose every user has a `dashboard()` method that returns the page they land on after logging in. Students and faculty need different dashboards:

<!-- widget: fsd-02-03-04 -->
<iframe title="class User:" width="100%" height="807" style="border:0;width:100%;height:807px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class User:&quot;, &quot;code&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email.strip().lower()\n\n    def dashboard(self):\n        return \&quot;/home\&quot;\n\nclass Student(User):\n    def dashboard(self):\n        return \&quot;/student/courses\&quot;\n\nclass Faculty(User):\n    def dashboard(self):\n        return \&quot;/faculty/attendance\&quot;\n\nclass Guest(User):\n    pass\n\nfor u in [Student(\&quot;Meera\&quot;, \&quot;m@x.in\&quot;), Faculty(\&quot;Kiran\&quot;, \&quot;k@x.in\&quot;), Guest(\&quot;Visitor\&quot;, \&quot;v@x.in\&quot;)]:\n    print(type(u).__name__, \&quot;->\&quot;, u.dashboard())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class User&quot;, &quot;say&quot;: &quot;Python records a class called <code>User<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class User&quot;, &quot;say&quot;: &quot;Python records a class called <code>User<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Define dashboard&quot;, &quot;say&quot;: &quot;Python records a function called <code>dashboard<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Define dashboard&quot;, &quot;say&quot;: &quot;Python records a function called <code>dashboard<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Define class Faculty&quot;, &quot;say&quot;: &quot;Python records a class called <code>Faculty<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Define class Faculty&quot;, &quot;say&quot;: &quot;Python records a class called <code>Faculty<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Define dashboard&quot;, &quot;say&quot;: &quot;Python records a function called <code>dashboard<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 17, &quot;end&quot;: 17, &quot;title&quot;: &quot;Define class Guest&quot;, &quot;say&quot;: &quot;Python records a class called <code>Guest<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 17, &quot;end&quot;: 17, &quot;title&quot;: &quot;Define class Guest&quot;, &quot;say&quot;: &quot;Python records a class called <code>Guest<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Pass&quot;, &quot;say&quot;: &quot;<code>pass<\/code> does nothing; it only fills a place where a statement is required.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 20, &quot;end&quot;: 20, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'m@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.name&quot;, &quot;say&quot;: &quot;Python works out <code>name<\/code> and stores it in the attribute <code>self.name<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'m@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.email&quot;, &quot;say&quot;: &quot;Python works out <code>email.strip().lower()<\/code> and stores it in the attribute <code>self.email<\/code> of the object. <code>lower<\/code> makes every letter small. <code>strip<\/code> removes spaces (or given characters) from both ends.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'k@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Set self.name&quot;, &quot;say&quot;: &quot;Python works out <code>name<\/code> and stores it in the attribute <code>self.name<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'k@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.email&quot;, &quot;say&quot;: &quot;Python works out <code>email.strip().lower()<\/code> and stores it in the attribute <code>self.email<\/code> of the object. <code>lower<\/code> makes every letter small. <code>strip<\/code> removes spaces (or given characters) from both ends.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Guest object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Visitor'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'v@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Set self.name&quot;, &quot;say&quot;: &quot;Python works out <code>name<\/code> and stores it in the attribute <code>self.name<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Guest object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Visitor'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'v@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.email&quot;, &quot;say&quot;: &quot;Python works out <code>email.strip().lower()<\/code> and stores it in the attribute <code>self.email<\/code> of the object. <code>lower<\/code> makes every letter small. <code>strip<\/code> removes spaces (or given characters) from both ends.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Guest object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Visitor'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'v@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>type<\/code> tells you what kind of value something is. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;dashboard()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Inside dashboard: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>'/student/courses'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Student object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;dashboard()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 20, &quot;end&quot;: 20, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>u<\/code> again.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Student -> /student/courses\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>type<\/code> tells you what kind of value something is. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;dashboard()&quot;]], &quot;out&quot;: &quot;Student -> /student/courses\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Inside dashboard: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>'/faculty/attendance'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Faculty object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Faculty object&quot;, 0, &quot;dashboard()&quot;]], &quot;out&quot;: &quot;Student -> /student/courses\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 20, &quot;end&quot;: 20, &quot;title&quot;: &quot;Next value&quot;, &quot;say&quot;: &quot;The loop takes the next value and stores it in <code>u<\/code> again.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Guest object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Student -> /student/courses\nFaculty -> /faculty/attendance\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. <code>type<\/code> tells you what kind of value something is. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Guest object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Guest object&quot;, 0, &quot;dashboard()&quot;]], &quot;out&quot;: &quot;Student -> /student/courses\nFaculty -> /faculty/attendance\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Inside dashboard: hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>'/home'<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Guest object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Guest object&quot;, 0, &quot;dashboard()&quot;]], &quot;out&quot;: &quot;Student -> /student/courses\nFaculty -> /faculty/attendance\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 20, &quot;end&quot;: 20, &quot;title&quot;: &quot;The loop ends&quot;, &quot;say&quot;: &quot;No values are left, so the loop is finished and Python moves on to the first line after it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;Faculty&quot;, &quot;class Faculty&quot;, 0, &quot;&quot;], [&quot;Guest&quot;, &quot;class Guest&quot;, 0, &quot;&quot;], [&quot;u&quot;, &quot;Guest object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;Student -> /student/courses\nFaculty -> /faculty/attendance\nGuest -> /home\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 549, &quot;hs&quot;: 122, &quot;H&quot;: 807};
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

The loop calls `dashboard()` on each user without checking what kind of user it is, and each object answers in its own way. `Guest` did not override the method, so it falls back to the parent's `/home`. This ability to call the same method on different kinds of objects and get behaviour appropriate to each is called polymorphism. It removes long chains of `if user_type == "student": ... elif user_type == "faculty": ...` and lets you add a new kind of user without touching the loop.

### Extending instead of replacing

Often a child does not want to replace the parent's method entirely, but to do what the parent does and then something more. Calling `super().method()` inside the override runs the parent's version and lets the child build on its result.

<!-- widget: fsd-02-03-05 -->
<iframe title="class User:" width="100%" height="807" style="border:0;width:100%;height:807px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class User:&quot;, &quot;code&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email\n\n    def profile(self):\n        return {\&quot;name\&quot;: self.name, \&quot;email\&quot;: self.email}\n\nclass Student(User):\n    def __init__(self, name, email, roll_no, cgpa):\n        super().__init__(name, email)\n        self.roll_no = roll_no\n        self.cgpa = cgpa\n\n    def profile(self):\n        data = super().profile()\n        data[\&quot;roll_no\&quot;] = self.roll_no\n        data[\&quot;cgpa\&quot;] = self.cgpa\n        return data\n\nprint(User(\&quot;Kiran\&quot;, \&quot;kiran@x.in\&quot;).profile())\nprint(Student(\&quot;Meera\&quot;, \&quot;meera@x.in\&quot;, \&quot;22AG1A0517\&quot;, 8.7).profile())&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class User&quot;, &quot;say&quot;: &quot;Python records a class called <code>User<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class User&quot;, &quot;say&quot;: &quot;Python records a class called <code>User<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Define profile&quot;, &quot;say&quot;: &quot;Python records a function called <code>profile<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Define class Student&quot;, &quot;say&quot;: &quot;Python records a class called <code>Student<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email, roll_no, cgpa<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Define profile&quot;, &quot;say&quot;: &quot;Python records a function called <code>profile<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;User object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'kiran@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: set self.name&quot;, &quot;say&quot;: &quot;Python works out <code>name<\/code> and stores it in the attribute <code>self.name<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;User object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Kiran'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'kiran@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.email&quot;, &quot;say&quot;: &quot;Python works out <code>email<\/code> and stores it in the attribute <code>self.email<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;User object&quot;, 0, &quot;profile()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>{'name': self.name, 'email': self.email}<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;User object&quot;, 0, &quot;profile()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 22, &quot;end&quot;: 22, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>{'name': 'Kiran', 'email': 'kiran@x.in'}<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@x.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'22AG1A0517'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Inside __init__: run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>super().__init__(name, email)<\/code>. <code>super<\/code> reaches the parent class. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Set self.name&quot;, &quot;say&quot;: &quot;Python works out <code>name<\/code> and stores it in the attribute <code>self.name<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.email&quot;, &quot;say&quot;: &quot;Python works out <code>email<\/code> and stores it in the attribute <code>self.email<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@x.in'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Set self.roll_no&quot;, &quot;say&quot;: &quot;Python works out <code>roll_no<\/code> and stores it in the attribute <code>self.roll_no<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Meera'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'meera@x.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'22AG1A0517'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;8.7&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Set self.cgpa&quot;, &quot;say&quot;: &quot;Python works out <code>cgpa<\/code> and stores it in the attribute <code>self.cgpa<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;profile()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 16, &quot;end&quot;: 16, &quot;title&quot;: &quot;Store a result in data&quot;, &quot;say&quot;: &quot;Python works out <code>super().profile()<\/code> first, then stores the result under the name <code>data<\/code>. <code>super<\/code> reaches the parent class. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;profile()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>{'name': self.name, 'email': self.email}<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;profile()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 17, &quot;end&quot;: 17, &quot;title&quot;: &quot;Change a stored value&quot;, &quot;say&quot;: &quot;Python works out <code>self.roll_no<\/code> and stores it at <code>data['roll_no']<\/code>, replacing what was there.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;profile()&quot;], [&quot;data&quot;, &quot;{'name': 'Meera', 'email': 'meera@x.in', 'roll_no': '22AG1A0517'}&quot;, 4395138944, &quot;profile()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Change a stored value&quot;, &quot;say&quot;: &quot;Python works out <code>self.cgpa<\/code> and stores it at <code>data['cgpa']<\/code>, replacing what was there.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;Student object&quot;, 0, &quot;profile()&quot;], [&quot;data&quot;, &quot;{'name': 'Meera', 'email': 'meera@x.in', 'roll_no': '22AG1A0517', 'cg\u2026&quot;, 4395138944, &quot;profile()&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 19, &quot;end&quot;: 19, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>data<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{'name': 'Kiran', 'email': 'kiran@x.in'}\n{'name': 'Meera', 'email': 'meera@x.in', 'roll_no': '22AG1A0517', 'cgpa': 8.7}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 549, &quot;hs&quot;: 122, &quot;H&quot;: 807};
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

If the parent's profile later gains a field, such as a phone number, students get it automatically, because the child builds on whatever the parent returns rather than repeating it. This is the pattern Django uses constantly: you override one of its methods, call `super()` to keep the framework's behaviour, and add your own step.

## Several levels of inheritance

A child can itself be a parent. A teaching assistant is a student who also helps grade a course, so `TeachingAssistant` can inherit from `Student`, which inherits from `User`.

<!-- widget: fsd-02-03-06 -->
<iframe title="class TeachingAssistant(Student):" width="100%" height="692" style="border:0;width:100%;height:692px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class TeachingAssistant(Student):&quot;, &quot;code&quot;: &quot;class TeachingAssistant(Student):\n    def __init__(self, name, email, roll_no, cgpa, course):\n        super().__init__(name, email, roll_no, cgpa)\n        self.course = course\n\n    def profile(self):\n        data = super().profile()\n        data[\&quot;assists\&quot;] = self.course\n        return data\n\nta = TeachingAssistant(\&quot;Arjun\&quot;, \&quot;arjun@x.in\&quot;, \&quot;21AG1A0502\&quot;, 9.1, \&quot;Python Programming\&quot;)\nprint(ta.profile())\nprint([cls.__name__ for cls in TeachingAssistant.__mro__])&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class TeachingAssistant&quot;, &quot;say&quot;: &quot;Python records a class called <code>TeachingAssistant<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class TeachingAssistant&quot;, &quot;say&quot;: &quot;Python records a class called <code>TeachingAssistant<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Define __init__&quot;, &quot;say&quot;: &quot;Python records a function called <code>__init__<\/code> that takes <code>self, name, email, roll_no, cgpa, course<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Define profile&quot;, &quot;say&quot;: &quot;Python records a function called <code>profile<\/code> that takes <code>self<\/code>. Nothing inside it runs yet. The body runs only when the function is called.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Store a result in ta&quot;, &quot;say&quot;: &quot;Python works out <code>TeachingAssistant('Arjun', 'arjun@x.in', '21AG1A0502', 9.1, 'Python...<\/code> first, then stores the result under the name <code>ta<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Arjun'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'arjun@x.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'21AG1A0502'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;9.1&quot;, 0, &quot;__init__()&quot;], [&quot;course&quot;, &quot;'Python Programming'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Inside __init__: run an expression&quot;, &quot;say&quot;: &quot;Python runs <code>super().__init__(name, email, roll_no, cgpa)<\/code>. <code>super<\/code> reaches the parent class.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Arjun'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'arjun@x.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'21AG1A0502'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;9.1&quot;, 0, &quot;__init__()&quot;], [&quot;course&quot;, &quot;'Python Programming'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Set self.course&quot;, &quot;say&quot;: &quot;Python works out <code>course<\/code> and stores it in the attribute <code>self.course<\/code> of the object.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;__init__()&quot;], [&quot;name&quot;, &quot;'Arjun'&quot;, 0, &quot;__init__()&quot;], [&quot;email&quot;, &quot;'arjun@x.in'&quot;, 0, &quot;__init__()&quot;], [&quot;roll_no&quot;, &quot;'21AG1A0502'&quot;, 0, &quot;__init__()&quot;], [&quot;cgpa&quot;, &quot;9.1&quot;, 0, &quot;__init__()&quot;], [&quot;course&quot;, &quot;'Python Programming'&quot;, 0, &quot;__init__()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;ta&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;profile()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Inside profile: store a result in data&quot;, &quot;say&quot;: &quot;Python works out <code>super().profile()<\/code> first, then stores the result under the name <code>data<\/code>. <code>super<\/code> reaches the parent class.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;ta&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;profile()&quot;], [&quot;data&quot;, &quot;{'name': 'Arjun', 'email': 'arjun@x.in', 'roll_no': '21AG1A0502', 'cg\u2026&quot;, 4395156544, &quot;profile()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Change a stored value&quot;, &quot;say&quot;: &quot;Python works out <code>self.course<\/code> and stores it at <code>data['assists']<\/code>, replacing what was there.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;ta&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;profile()&quot;], [&quot;data&quot;, &quot;{'name': 'Arjun', 'email': 'arjun@x.in', 'roll_no': '21AG1A0502', 'cg\u2026&quot;, 4395156544, &quot;profile()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Hand back a result&quot;, &quot;say&quot;: &quot;<code>return<\/code> ends the function and hands <code>data<\/code> back to whoever called it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;ta&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;&quot;], [&quot;self&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;profile()&quot;], [&quot;data&quot;, &quot;{'name': 'Arjun', 'email': 'arjun@x.in', 'roll_no': '21AG1A0502', 'cg\u2026&quot;, 4395156544, &quot;profile()&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>{'name': 'Arjun', 'email': 'arjun@x.in', 'roll_no': '21AG1A0502', 'cgpa': 9.1, 'assists': 'Python Programming'}<\/code>. This line calls code you wrote, so the next steps go <b>inside<\/b> it.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;ta&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;&quot;], [&quot;.0&quot;, &quot;tuple_iterator object&quot;, 0, &quot;<listcomp>()&quot;]], &quot;out&quot;: &quot;{'name': 'Arjun', 'email': 'arjun@x.in', 'roll_no': '21AG1A0502', 'cgpa': 9.1, 'assists': 'Python Programming'}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>['TeachingAssistant', 'Student', 'User', 'object']<\/code>.&quot;, &quot;vars&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;], [&quot;TeachingAssistant&quot;, &quot;class TeachingAssistant&quot;, 0, &quot;&quot;], [&quot;ta&quot;, &quot;TeachingAssistant object&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;{'name': 'Arjun', 'email': 'arjun@x.in', 'roll_no': '21AG1A0502', 'cgpa': 9.1, 'assists': 'Python Programming'}\n['TeachingAssistant', 'Student', 'User', 'object']\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [[&quot;User&quot;, &quot;class User&quot;, 0, &quot;&quot;], [&quot;Student&quot;, &quot;class Student&quot;, 0, &quot;&quot;]], &quot;setup&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email\n\n    def profile(self):\n        return {\&quot;name\&quot;: self.name, \&quot;email\&quot;: self.email}\n\nclass Student(User):\n    def __init__(self, name, email, roll_no, cgpa):\n        super().__init__(name, email)\n        self.roll_no = roll_no\n        self.cgpa = cgpa\n\n    def profile(self):\n        data = super().profile()\n        data[\&quot;roll_no\&quot;] = self.roll_no\n        data[\&quot;cgpa\&quot;] = self.cgpa\n        return data\n\nprint(User(\&quot;Kiran\&quot;, \&quot;kiran@x.in\&quot;).profile())\nprint(Student(\&quot;Meera\&quot;, \&quot;meera@x.in\&quot;, \&quot;22AG1A0517\&quot;, 8.7).profile())&quot;, &quot;note&quot;: null, &quot;hm&quot;: 414, &quot;hs&quot;: 142, &quot;H&quot;: 692};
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

Each `super()` call goes one step up the chain, so the profile is assembled level by level. `__mro__` (method resolution order) is the list of classes Python searches, in order, when it looks up an attribute. Every class ultimately inherits from Python's built-in `object`, which is why it appears at the end.

Deep chains are hard to follow, because understanding one method can mean reading four classes. Two or three levels is usually the most that stays readable.

## Inheriting from built-in and library classes

Your classes can inherit from classes you did not write. This is the most common use of inheritance in practice, and it is how frameworks work: the framework provides a parent class full of machinery, and you write a small child class that fills in the details.

Python's own exception classes are an example. Inheriting from `Exception` creates a new kind of error that behaves like every other Python error:

<!-- widget: fsd-02-03-07 -->
<iframe title="class OrderNotFound(Exception):" width="100%" height="463" style="border:0;width:100%;height:463px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;class OrderNotFound(Exception):&quot;, &quot;code&quot;: &quot;class OrderNotFound(Exception):\n    pass\n\nprint(issubclass(OrderNotFound, Exception))\nprint(OrderNotFound.__mro__[1].__name__)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class OrderNotFound&quot;, &quot;say&quot;: &quot;Python records a class called <code>OrderNotFound<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Define class OrderNotFound&quot;, &quot;say&quot;: &quot;Python records a class called <code>OrderNotFound<\/code>, a plan for building objects. Its methods are stored but not run.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Pass&quot;, &quot;say&quot;: &quot;<code>pass<\/code> does nothing; it only fills a place where a statement is required.&quot;, &quot;vars&quot;: [], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>True<\/code>.&quot;, &quot;vars&quot;: [[&quot;OrderNotFound&quot;, &quot;class OrderNotFound&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>Exception<\/code>.&quot;, &quot;vars&quot;: [[&quot;OrderNotFound&quot;, &quot;class OrderNotFound&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;True\nException\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 228, &quot;hs&quot;: 99, &quot;H&quot;: 463};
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

In Django, a database table is described by a class that inherits from `models.Model`, and a page can be handled by a class that inherits from one of Django's view classes. The child might be five lines long; the hundreds of lines that make it work live in the parent.

## When not to inherit

Inheritance is powerful, and that makes it easy to overuse. Two warning signs suggest it is the wrong tool.

| Sign | Example | Better design |
|---|---|---|
| The relationship is "has a", not "is a" | `class Order(Customer)` because an order belongs to a customer | An attribute: `order.customer = customer` |
| The child has to switch off parent behaviour | A `ReadOnlyFile(File)` that overrides `write()` to raise an error | Separate classes, or a flag on one class |
| A child exists only to reuse one helper method | `class Report(StringUtils)` | Call a function, or keep a helper object as an attribute |

Using an attribute to hold another object, instead of inheriting from it, is called composition. An order has a customer, a list of items and a delivery address; none of those relationships is inheritance. A good rule of thumb is to reach for composition first and use inheritance only when the "is a" sentence reads naturally.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-02-03-revise -->
<iframe title="Practice: Inheritance" width="100%" height="810" style="border:0;width:100%;height:810px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Inheritance&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Shared base class&quot;, &quot;story&quot;: &quot;Students and faculty both have a name and an email.&quot;, &quot;ask&quot;: &quot;Write `class User` with `name`, `email` and `describe()` returning `'Name <email>'`, and `class Student(User)` that adds nothing new but can be created the same way.&quot;, &quot;starter&quot;: &quot;class User:\n    pass\n\nclass Student(User):\n    pass&quot;, &quot;solution&quot;: &quot;class User:\n    def __init__(self, name, email):\n        self.name = name\n        self.email = email\n\n    def describe(self):\n        return f'{self.name} <{self.email}>'\n\nclass Student(User):\n    pass&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;Student('Asha','a@x.edu').describe()&quot;, &quot;expect&quot;: &quot;Asha <a@x.edu>&quot;}, {&quot;call&quot;: &quot;isinstance(Student('A','b'), User)&quot;, &quot;expect&quot;: true}], &quot;hint&quot;: &quot;A child class inherits every method of its parent.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Extend with super()&quot;, &quot;story&quot;: &quot;A Faculty user has everything a User has, plus a department.&quot;, &quot;ask&quot;: &quot;Write `User(name)` and `Faculty(User)` whose `__init__(self, name, dept)` calls `super().__init__(name)` and stores `dept`.&quot;, &quot;starter&quot;: &quot;class User:\n    def __init__(self, name):\n        self.name = name\n\nclass Faculty(User):\n    pass&quot;, &quot;solution&quot;: &quot;class User:\n    def __init__(self, name):\n        self.name = name\n\nclass Faculty(User):\n    def __init__(self, name, dept):\n        super().__init__(name)\n        self.dept = dept&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;(lambda f: (f.name, f.dept))(Faculty('Dr Rao','CSE'))&quot;, &quot;expect&quot;: [&quot;Dr Rao&quot;, &quot;CSE&quot;]}], &quot;hint&quot;: &quot;`super().__init__(...)` runs the parent's setup first.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Override a method&quot;, &quot;story&quot;: &quot;Every user has `role()`, but each kind answers differently.&quot;, &quot;ask&quot;: &quot;Write `User.role()` returning `'user'`, `Student(User)` returning `'student'` and `Admin(User)` returning `'admin'`. Then write `roles(users)` returning the list of roles.&quot;, &quot;starter&quot;: &quot;class User:\n    pass\n\ndef roles(users):\n    pass&quot;, &quot;solution&quot;: &quot;class User:\n    def role(self):\n        return 'user'\n\nclass Student(User):\n    def role(self):\n        return 'student'\n\nclass Admin(User):\n    def role(self):\n        return 'admin'\n\ndef roles(users):\n    return [u.role() for u in users]&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;roles([Student(), Admin(), User()])&quot;, &quot;expect&quot;: [&quot;student&quot;, &quot;admin&quot;, &quot;user&quot;]}], &quot;hint&quot;: &quot;Python calls the version that belongs to each object's own class.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
