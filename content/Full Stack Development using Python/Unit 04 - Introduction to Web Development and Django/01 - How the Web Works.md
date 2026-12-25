## What happens when you press Enter

You type the address of your college's results page into a browser and press Enter. Half a second later the page appears. In between, your browser found a computer somewhere on the internet, sent it a short text message asking for a page, and received a text message back containing the page. Every website, every web app and every API works through this same exchange of messages, and a Django application is, at its heart, a program that receives those messages and writes the replies.

Before writing a web application it helps to know what a web application actually does: it receives a request from a browser and sends back a response. Every Django feature you will meet, from URLs to templates to APIs, is a way of handling that exchange. A clear picture of the request and response makes the framework much easier to learn.

![Loading a page is a request from the browser and a response from the server](images/u04-01-press-enter-journey.png)

> Loading a page is a request from the browser and a response from the server

Understanding the exchange is the foundation for everything else in web development. When a page fails to load, a form refuses to submit or an API call returns an error, the cause is almost always visible in the messages, if you know how to read them.

## Clients and servers

The web is built on the client-server model. A client is a program that asks for something. A server is a program that waits for requests and answers them. Your browser is a client; so is a mobile app fetching data, and so is a Python script calling an API. The server is a program running on a machine that is always on and reachable over the network, such as the machine hosting your college's website.

The roles are about who asks and who answers, not about the hardware. A laptop running a Django development server is a server for the browser on that same laptop. A Django application that calls a payment gateway's API is a client of the gateway's server while it does so.

| | Client | Server |
|---|---|---|
| Starts the conversation | Yes, by sending a request | No, it waits |
| Examples | Browser, mobile app, `curl`, a Python script using `requests` | Django, a static file server, a payment gateway |
| How many at once | One user's program | Serves many clients simultaneously |
| Keeps the data | Rarely; it displays it | Usually, in files and databases |

The conversation always follows the same pattern: one request from the client, one response from the server. The server never sends anything the client did not ask for. This is why a web page does not update by itself; something on the page has to send a new request.

## HTTP: the language of requests and responses

Clients and servers on the web talk using HTTP, the Hypertext Transfer Protocol. A protocol is an agreed set of rules for a conversation, like the fixed format of a railway reservation form that every clerk and passenger understands. HTTPS is the same protocol with the messages encrypted, so that nobody between the client and server can read or alter them; every real website today uses HTTPS.

![A request and a response each have a first line, headers and a body](images/u04-01-http-message-anatomy.png)

> A request and a response each have a first line, headers and a body

HTTP messages are plain text, which makes them easy to inspect. To see real ones, the example below starts Python's built-in web server, which serves the files in a folder, and then uses `curl`, a command-line HTTP client available on Windows, macOS and Linux, to request a page from it. The folder holds one small HTML file named `index.html`:

```html norun
<!DOCTYPE html>
<html>
  <head><title>Campus Fest 2026</title></head>
  <body><h1>Campus Fest 2026</h1><p>Registrations open on 1 December.</p></body>
</html>
```

The `-v` option tells `curl` to show the whole conversation. Lines starting with `>` are what the client sent; lines starting with `<` are what the server replied.

```bash norun
cd site
python -m http.server 8000 > /dev/null 2>&1 &
sleep 1
curl -s -v http://localhost:8000/index.html 2>&1 | grep -E '^(> |< |>$|<$)' | grep -v -E '^< (Date|Server|Last-Modified)'
kill %1
```

```text
> GET /index.html HTTP/1.1
> Host: localhost:8000
> User-Agent: curl/8.5.0
> Accept: */*
> 
< HTTP/1.0 200 OK
< Content-type: text/html
< Content-Length: 159
< 
```

Three response headers that change from machine to machine (the date, the server's version and the file's modification time) have been filtered out to keep the output short.

### The request

The request is the block starting with `GET /index.html HTTP/1.1`. Its first line, the request line, holds three things:

- the method, `GET`, which says what the client wants to do;
- the path, `/index.html`, which says which resource it wants;
- the protocol version, `HTTP/1.1`.

The lines after it are headers: named pieces of extra information, one per line, in the form `Name: value`. `Host` names the server being asked (one machine can host many websites), `User-Agent` identifies the client program, and `Accept` says what kinds of content the client can handle. A blank line ends the headers. Some requests, such as a submitted form, then carry a body with the data being sent; this `GET` has none.

### The response

The response starts with a status line, `HTTP/1.0 200 OK`: the protocol version, a three-digit status code and a short phrase. After that come the response headers. `Content-type: text/html` tells the browser the body is an HTML page, and `Content-Length` says how many bytes it is. After a blank line, the body follows; here it is the HTML of the page itself, which `curl` would print if the output above were not limited to the `>` and `<` lines.

That is the whole conversation. A browser does exactly this, then reads the body and draws the page. If the HTML refers to a stylesheet or an image, the browser sends a separate request for each one, which is why loading one web page usually involves dozens of requests.

## HTTP methods

The method tells the server what kind of action the client wants. Four methods cover nearly all web development:

| Method | Meaning | Typical use |
|---|---|---|
| `GET` | Fetch a resource without changing anything | Opening a page, listing products, searching |
| `POST` | Send data to create something or trigger an action | Submitting a sign-up form, placing an order |
| `PUT` / `PATCH` | Replace / partly update an existing resource | Editing a profile through an API |
| `DELETE` | Remove a resource | Deleting a post through an API |

The rule that matters most is that `GET` must never change data. Browsers, search engines and caches all assume a `GET` is safe to repeat: they prefetch links, retry failed requests and store copies. A "delete this post" link implemented as a `GET` can be triggered by any of them. Anything that changes data on the server uses `POST`, `PUT`, `PATCH` or `DELETE`.

## URLs

Every resource on the web is identified by a URL (Uniform Resource Locator). A URL has several parts, and Python's `urllib.parse` module can split one apart to show them:

<!-- widget: fsd-04-01-00 -->
<iframe title="from urllib.parse import urlparse, parse_qs" width="100%" height="686" style="border:0;width:100%;height:686px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;from urllib.parse import urlparse, parse_qs&quot;, &quot;code&quot;: &quot;from urllib.parse import urlparse, parse_qs\n\nurl = \&quot;https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule\&quot;\nparts = urlparse(url)\nprint(\&quot;scheme:  \&quot;, parts.scheme)\nprint(\&quot;host:    \&quot;, parts.hostname)\nprint(\&quot;port:    \&quot;, parts.port)\nprint(\&quot;path:    \&quot;, parts.path)\nprint(\&quot;query:   \&quot;, parts.query)\nprint(\&quot;fragment:\&quot;, parts.fragment)\nprint(parse_qs(parts.query))&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;ImportFrom&quot;, &quot;say&quot;: &quot;<code>from urllib.parse import urlparse, parse_qs<\/code> loads named tools from a module.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Create url&quot;, &quot;say&quot;: &quot;Python builds a piece of text and stores it under the name <code>url<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 4, &quot;end&quot;: 4, &quot;title&quot;: &quot;Store a result in parts&quot;, &quot;say&quot;: &quot;Python works out <code>urlparse(url)<\/code> first, then stores the result under the name <code>parts<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>scheme:   https<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;scheme:   https\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 6, &quot;end&quot;: 6, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>host:     fest.example.edu<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;scheme:   https\nhost:     fest.example.edu\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 7, &quot;end&quot;: 7, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>port:     443<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;scheme:   https\nhost:     fest.example.edu\nport:     443\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>path:     /events/coding/<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;scheme:   https\nhost:     fest.example.edu\nport:     443\npath:     /events/coding/\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>query:    day=2&amp;sort=time<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;scheme:   https\nhost:     fest.example.edu\nport:     443\npath:     /events/coding/\nquery:    day=2&amp;sort=time\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>fragment: schedule<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;scheme:   https\nhost:     fest.example.edu\nport:     443\npath:     /events/coding/\nquery:    day=2&amp;sort=time\nfragment: schedule\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Print to the terminal&quot;, &quot;say&quot;: &quot;<code>print<\/code> sends the value to the terminal. The terminal now shows: <code>{'day': ['2'], 'sort': ['time']}<\/code>.&quot;, &quot;vars&quot;: [[&quot;urlparse&quot;, &quot;function urlparse&quot;, 0, &quot;&quot;], [&quot;parse_qs&quot;, &quot;function parse_qs&quot;, 0, &quot;&quot;], [&quot;url&quot;, &quot;'https://fest.example.edu:443/events/coding/?day=2&amp;sort=time#schedule'&quot;, 0, &quot;&quot;], [&quot;parts&quot;, &quot;ParseResult(scheme='https', netloc='fest.example.edu:443', path='/eve\u2026&quot;, 0, &quot;&quot;]], &quot;out&quot;: &quot;scheme:   https\nhost:     fest.example.edu\nport:     443\npath:     /events/coding/\nquery:    day=2&amp;sort=time\nfragment: schedule\n{'day': ['2'], 'sort': ['time']}\n&quot;, &quot;pic&quot;: null, &quot;ask&quot;: null}], &quot;pre&quot;: [], &quot;setup&quot;: &quot;&quot;, &quot;note&quot;: null, &quot;hm&quot;: 451, &quot;hs&quot;: 99, &quot;H&quot;: 686};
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

| Part | Example | Role |
|---|---|---|
| Scheme | `https` | The protocol to use |
| Host | `fest.example.edu` | Which server to contact |
| Port | `443` | Which "door" on that server; 443 is the default for HTTPS and 80 for HTTP, so they are usually left out |
| Path | `/events/coding/` | Which resource on the server |
| Query string | `?day=2&sort=time` | Extra parameters as `name=value` pairs joined by `&` |
| Fragment | `#schedule` | A position within the page; handled by the browser and never sent to the server |

The query string values come back as lists, because the same name can appear more than once in a URL. To a web framework, the path decides which code handles the request, and the query string carries options such as search terms, filters and page numbers.

During development, a Django site runs at `http://127.0.0.1:8000/`. `127.0.0.1`, also called `localhost`, is the special address that always means "this computer", and 8000 is the port the development server listens on.

## Status codes

The three-digit status code in the response is the server's one-glance summary of what happened. The first digit gives the category:

![The first digit of a status code tells you what kind of result it is](images/u04-01-status-code-families.png)

> The first digit of a status code tells you what kind of result it is

| Range | Category | Common codes |
|---|---|---|
| 2xx | Success | `200 OK`, `201 Created`, `204 No Content` |
| 3xx | Redirection: look elsewhere | `301 Moved Permanently`, `302 Found` |
| 4xx | Client error: the request was wrong | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `405 Method Not Allowed` |
| 5xx | Server error: the server failed | `500 Internal Server Error`, `503 Service Unavailable` |

The split between 4xx and 5xx is the most useful thing to remember when debugging. A 4xx code says the client asked for something wrong or forbidden, so look at the request: the URL, the method, the data, the login. A 5xx code says the server's own code crashed or is unavailable, so look at the server's logs and code.

Asking the same file server for things it does not have, or in ways it does not allow, produces different codes. `-o /dev/null -w "%{http_code}"` tells `curl` to print only the status code:

```bash norun
mkdir -p site/events
echo "<h1>Events</h1>" > site/events/index.html
cd site
python -m http.server 8000 > /dev/null 2>&1 &
sleep 1
echo "GET /index.html  -> $(curl -s -o /dev/null -w '%{http_code}' http://localhost:8000/index.html)"
echo "GET /results     -> $(curl -s -o /dev/null -w '%{http_code}' http://localhost:8000/results)"
echo "GET /events      -> $(curl -s -o /dev/null -w '%{http_code}' http://localhost:8000/events)"
echo "POST /index.html -> $(curl -s -o /dev/null -w '%{http_code}' -X POST http://localhost:8000/index.html)"
curl -s -I http://localhost:8000/events | grep -i '^location'
kill %1
```

```text
GET /index.html  -> 200
GET /results     -> 404
GET /events      -> 301
POST /index.html -> 501
Location: /events/
```

The missing page gave `404`. The simple file server does not accept `POST` at all, so it answered `501 Not Implemented`, a 5xx code meaning the server does not support the method. Asking for `/events` without a trailing slash produced `301`, a redirect: the `Location` header tells the client where to go instead (`/events/`), and browsers follow it automatically. Django adds the same trailing-slash redirect by default.

## Statelessness and cookies

HTTP is stateless: each request stands alone, and the server does not automatically remember anything about previous requests from the same client. From the server's point of view, your request for page 2 of the results has no connection to your request for page 1 a second earlier.

![The server forgets each request and uses a cookie to recognise a returning browser](images/u04-01-cookie-claim-ticket.png)

> The server forgets each request and uses a cookie to recognise a returning browser

That raises an obvious question: how does a site keep you logged in? The answer is cookies. When you log in, the server's response includes a `Set-Cookie` header holding a random session identifier. The browser stores it and automatically includes it, in a `Cookie` header, on every later request to the same site. The server looks up that identifier in its own records to find out who you are. Django manages this session cookie for you; it is the mechanism behind every login.

## Where Django fits

A browser understands HTML, CSS and JavaScript. A static file server, like the one used above, can only send back files that already exist. Most web applications need more: pages built from a database, different content for each logged-in user, forms that save data. That requires a program on the server that receives each request, runs code to decide the answer, and builds a response.

A web framework such as Django is the toolkit for writing that program. It reads the incoming HTTP request and hands your code a convenient Python object describing it: method, path, query parameters, headers, cookies and submitted data. Your code returns a response object, and Django turns it back into the HTTP text you saw above, with the right status line and headers. Everything you write in Django is, in the end, a way of answering one question: given this request, what response should go back?

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-04-01-revise -->
<iframe title="Practice: How the Web Works" width="100%" height="635" style="border:0;width:100%;height:635px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: How the Web Works&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Read a request line&quot;, &quot;story&quot;: &quot;Every HTTP request starts with a line such as `GET /index.html HTTP/1.1`.&quot;, &quot;ask&quot;: &quot;Write `parse_request_line(line)` returning a dictionary with the keys `method`, `path` and `version`.&quot;, &quot;starter&quot;: &quot;def parse_request_line(line):\n    pass&quot;, &quot;solution&quot;: &quot;def parse_request_line(line):\n    method, path, version = line.split()\n    return {'method': method, 'path': path, 'version': version}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;parse_request_line('GET /index.html HTTP/1.1')&quot;, &quot;expect&quot;: {&quot;method&quot;: &quot;GET&quot;, &quot;path&quot;: &quot;/index.html&quot;, &quot;version&quot;: &quot;HTTP/1.1&quot;}}, {&quot;call&quot;: &quot;parse_request_line('POST /login HTTP/1.1')['method']&quot;, &quot;expect&quot;: &quot;POST&quot;}], &quot;hint&quot;: &quot;The three parts are separated by single spaces.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;What kind of status is it?&quot;, &quot;story&quot;: &quot;Browsers and tools treat status codes by their first digit.&quot;, &quot;ask&quot;: &quot;Write `status_kind(code)` returning `'success'` for 2xx, `'redirect'` for 3xx, `'client error'` for 4xx, `'server error'` for 5xx and `'other'` for anything else.&quot;, &quot;starter&quot;: &quot;def status_kind(code):\n    pass&quot;, &quot;solution&quot;: &quot;def status_kind(code):\n    kinds = {2: 'success', 3: 'redirect', 4: 'client error', 5: 'server error'}\n    return kinds.get(code // 100, 'other')&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;status_kind(200)&quot;, &quot;expect&quot;: &quot;success&quot;}, {&quot;call&quot;: &quot;status_kind(404)&quot;, &quot;expect&quot;: &quot;client error&quot;}, {&quot;call&quot;: &quot;status_kind(503)&quot;, &quot;expect&quot;: &quot;server error&quot;}, {&quot;call&quot;: &quot;status_kind(301)&quot;, &quot;expect&quot;: &quot;redirect&quot;}, {&quot;call&quot;: &quot;status_kind(101)&quot;, &quot;expect&quot;: &quot;other&quot;}], &quot;hint&quot;: &quot;Integer division by 100 gives the first digit.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Pick the parts of a URL&quot;, &quot;story&quot;: &quot;A URL has a scheme, a host, a path and a query string.&quot;, &quot;ask&quot;: &quot;Write `url_parts(url)` using `urllib.parse.urlparse` and return `{'scheme', 'host', 'path', 'query'}`, where `query` is the raw text after `?`.&quot;, &quot;starter&quot;: &quot;from urllib.parse import urlparse\n\ndef url_parts(url):\n    pass&quot;, &quot;solution&quot;: &quot;from urllib.parse import urlparse\n\ndef url_parts(url):\n    u = urlparse(url)\n    return {'scheme': u.scheme, 'host': u.hostname, 'path': u.path, 'query': u.query}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;url_parts('https://results.example.edu/exam/42?sem=3')&quot;, &quot;expect&quot;: {&quot;scheme&quot;: &quot;https&quot;, &quot;host&quot;: &quot;results.example.edu&quot;, &quot;path&quot;: &quot;/exam/42&quot;, &quot;query&quot;: &quot;sem=3&quot;}}], &quot;hint&quot;: &quot;`urlparse` already splits the URL for you.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
