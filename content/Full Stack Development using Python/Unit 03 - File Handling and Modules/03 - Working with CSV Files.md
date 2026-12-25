## The format every spreadsheet can speak

An electronics shop that sells online keeps its product list in a spreadsheet. The web team wants to load that list into the website, and the accounts team wants a daily export of orders to open in Excel. The common language between spreadsheets and programs is CSV, short for comma-separated values.

A great deal of real-world data lives in spreadsheets, and CSV is the simple format every spreadsheet program can export. Being able to read a CSV file into Python, and write results back out, lets your programs work with data that someone else prepared. It is also a common way to load starting data into a web application.

![A CSV file is a table written as lines of comma-separated text](images/u03-03-csv-is-a-table.png)

> A CSV file is a table written as lines of comma-separated text

A CSV file is a plain text file in which each line is one row of a table and the values in a row are separated by commas. The first line usually holds the column names, called the header. Here is the shop's product file, `products.csv`:

```text
sku,name,category,price,stock
EL-101,USB-C Cable 1m,Accessories,199,140
EL-102,Power Bank 10000mAh,Power,1299,35
EL-103,"Earphones, Wired",Audio,549,0
EL-104,Wireless Mouse,Accessories,449,62
EL-105,Bluetooth Speaker,Audio,1899,12
EL-106,Laptop Stand,Accessories,899,8
```

The product data is invented for the example. Every spreadsheet program can open and save this format, and so can every database and data tool. That universality is why CSV is still the usual way to move tabular data between systems, and why web applications so often have "Import CSV" and "Export CSV" buttons.

## Why not just split on commas?

Since each value is separated by a comma, it is tempting to read the file line by line and call `split(",")`. Look at the third product: its name, `Earphones, Wired`, contains a comma. The CSV format handles this by wrapping the value in double quotes, but a plain `split` does not understand quotes.

![The csv module respects quotes, a plain split does not](images/u03-03-quoted-comma.png)

> The csv module respects quotes, a plain split does not

```python norun
with open("products.csv", encoding="utf-8") as f:
    lines = f.read().splitlines()
print(lines[3].split(","))
print(len(lines[3].split(",")))
```

```text
['EL-103', '"Earphones', ' Wired"', 'Audio', '549', '0']
6
```

The row broke into six pieces instead of five, and the quote marks are left in the text. Values can also contain quote marks and even line breaks, each with its own escaping rule. Python's built-in `csv` module knows all of these rules, so it is the right tool for reading and writing CSV.

## Reading rows with csv.reader

`csv.reader` takes an open file and gives back each row as a list of strings, with quoting handled correctly. Open the file with `newline=""`; the `csv` module does its own handling of line endings, and this setting stops Python from interfering with it.

```python norun
import csv

with open("products.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    rows = list(reader)

print(header)
print(rows[2])
print(len(rows[2]))
print(len(rows))
```

```text
['sku', 'name', 'category', 'price', 'stock']
['EL-103', 'Earphones, Wired', 'Audio', '549', '0']
5
6
```

The earphones row now has exactly five values, and the comma stayed inside the name. `next(reader)` reads one row, which is the usual way to take the header off before processing the data rows.

Every value comes back as a string, including the prices and stock counts. CSV has no notion of types; it is all text. Converting numbers is your job:

```python norun
total_stock_value = 0
for sku, name, category, price, stock in rows:
    total_stock_value += int(price) * int(stock)
print(f"Stock value: Rs {total_stock_value:,}")
```

```text
Stock value: Rs 131,143
```

Unpacking each row into named variables works because every row has the same five columns.

## Reading rows as dictionaries with csv.DictReader

Unpacking by position breaks as soon as someone adds or reorders a column in the spreadsheet. `csv.DictReader` avoids this by reading the header and returning each row as a dictionary keyed by column name.

![DictReader gives each row as a dictionary keyed by the header names](images/u03-03-reader-vs-dictreader.png)

> DictReader gives each row as a dictionary keyed by the header names

```python norun
with open("products.csv", newline="", encoding="utf-8") as f:
    products = list(csv.DictReader(f))

print(products[0])
print(products[1]["name"], products[1]["price"])
print(list(products[0].keys()))
```

```text
{'sku': 'EL-101', 'name': 'USB-C Cable 1m', 'category': 'Accessories', 'price': '199', 'stock': '140'}
Power Bank 10000mAh 1299
['sku', 'name', 'category', 'price', 'stock']
```

Code that reads `row["price"]` keeps working if a new column is inserted in the middle, and it says what it means. For most tasks, `DictReader` is the better choice.

A common next step is to convert the text values to proper types once, right after reading, so the rest of the program can treat prices and stock as numbers:

```python norun
for p in products:
    p["price"] = int(p["price"])
    p["stock"] = int(p["stock"])

out_of_stock = [p["name"] for p in products if p["stock"] == 0]
low_stock = [p["name"] for p in products if 0 < p["stock"] < 15]
print("Out of stock:", out_of_stock)
print("Low stock:", low_stock)

by_category = {}
for p in products:
    by_category[p["category"]] = by_category.get(p["category"], 0) + 1
print(by_category)
```

```text
Out of stock: ['Earphones, Wired']
Low stock: ['Bluetooth Speaker', 'Laptop Stand']
{'Accessories': 3, 'Power': 1, 'Audio': 2}
```

Once loaded, the data is an ordinary list of dictionaries, and everything you know about lists, dictionaries and comprehensions applies.

## Writing rows with csv.writer

`csv.writer` does the reverse: you give it lists, and it writes correctly formatted lines, adding quotes where a value needs them. The file must again be opened with `newline=""`; on Windows, leaving it out produces a blank line between every row.

The shop wants a reorder list of products with fewer than 15 units:

```python norun
reorder = [p for p in products if p["stock"] < 15]
with open("reorder.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["sku", "name", "stock", "order_qty"])
    for p in reorder:
        writer.writerow([p["sku"], p["name"], p["stock"], 50 - p["stock"]])

with open("reorder.csv", encoding="utf-8") as f:
    print(f.read())
```

```text
sku,name,stock,order_qty
EL-103,"Earphones, Wired",0,50
EL-105,Bluetooth Speaker,12,38
EL-106,Laptop Stand,8,42
```

`writerow()` writes one row, and numbers are converted to text automatically. The writer put quotes around `Earphones, Wired` without being asked, because the value contains a comma; values without commas are left unquoted. `writerows()` writes a whole list of rows in one call.

## Writing dictionaries with csv.DictWriter

When the data is already a list of dictionaries, `csv.DictWriter` writes it directly. You tell it the column order with `fieldnames`, call `writeheader()` once, then write the rows.

```python norun
orders = [
    {"order_id": "ORD-5001", "sku": "EL-104", "qty": 2, "city": "Hyderabad"},
    {"order_id": "ORD-5002", "sku": "EL-101", "qty": 5, "city": "Vijayawada"},
    {"order_id": "ORD-5003", "sku": "EL-105", "qty": 1, "city": "Hyderabad"},
]
with open("orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["order_id", "city", "sku", "qty"])
    writer.writeheader()
    writer.writerows(orders)

with open("orders.csv", encoding="utf-8") as f:
    print(f.read())
```

```text
order_id,city,sku,qty
ORD-5001,Hyderabad,EL-104,2
ORD-5002,Vijayawada,EL-101,5
ORD-5003,Hyderabad,EL-105,1
```

The columns appear in the order given by `fieldnames`, not the order of the keys in the dictionaries. If a dictionary has a key that is not in `fieldnames`, `DictWriter` raises a `ValueError` rather than silently dropping data:

```python norun
with open("bad.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["order_id", "qty"])
    writer.writeheader()
    writer.writerow({"order_id": "ORD-5004", "qty": 1, "coupon": "FEST50"})
```

```text
Traceback (most recent call last):
  ...
ValueError: dict contains fields not in fieldnames: 'coupon'
```

Passing `extrasaction="ignore"` tells it to skip unknown keys deliberately, when that is really what you want.

## Appending rows to an existing CSV

Opening a CSV in append mode adds new rows at the end, which suits files that grow over time, such as a daily order export. The header should be written only once, when the file is first created, so check whether the file exists before writing:

```python norun
from pathlib import Path

def append_order(path, order):
    fields = ["order_id", "city", "sku", "qty"]
    is_new = not Path(path).exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow(order)

append_order("daily.csv", {"order_id": "ORD-6001", "city": "Warangal", "sku": "EL-102", "qty": 1})
append_order("daily.csv", {"order_id": "ORD-6002", "city": "Guntur", "sku": "EL-106", "qty": 2})
with open("daily.csv", encoding="utf-8") as f:
    print(f.read())
```

```text
order_id,city,sku,qty
ORD-6001,Warangal,EL-102,1
ORD-6002,Guntur,EL-106,2
```

The header appears once, at the top, even though the function was called twice.

## Handling messy real-world files

CSV files exported by people and other systems are rarely perfect. Three problems come up again and again.

Different separators. In many European countries a comma is the decimal mark, so spreadsheets there export with semicolons between values. `csv.reader(f, delimiter=";")` reads them; the same argument works for tab-separated files with `delimiter="\t"`.

Bad values in a few rows. One row with `"N/A"` in the price column should not stop an import of ten thousand rows. Converting inside `try` lets a program skip and report the bad rows:

```text
sku,name,price
EL-201,HDMI Cable,349
EL-202,Webcam,N/A
EL-203,Keyboard,1199
EL-204,Monitor Arm,
```

```python norun
good, bad = [], []
with open("import.csv", newline="", encoding="utf-8") as f:
    for line_no, row in enumerate(csv.DictReader(f), start=2):
        try:
            row["price"] = int(row["price"])
            good.append(row)
        except ValueError:
            bad.append((line_no, row["sku"], row["price"]))
print(len(good), "rows imported")
print("skipped:", bad)
```

```text
2 rows imported
skipped: [(3, 'EL-202', 'N/A'), (5, 'EL-204', '')]
```

Starting the line count at 2 makes the reported numbers match what a person sees when they open the file, since line 1 is the header. Reporting the line number, the identifier and the bad value tells whoever fixes the spreadsheet exactly where to look.

Excel and encodings. Excel on Windows sometimes mangles non-English characters in a UTF-8 CSV. Writing with `encoding="utf-8-sig"` adds a small marker at the start of the file that tells Excel the file is UTF-8, and Python's reader with the same encoding removes the marker again when reading.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-03-03-revise -->
<iframe title="Practice: Working with CSV Files" width="100%" height="713" style="border:0;width:100%;height:713px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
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
const D={&quot;title&quot;: &quot;Practice: Working with CSV Files&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Read CSV rows&quot;, &quot;story&quot;: &quot;A shop exports its products as CSV text.&quot;, &quot;ask&quot;: &quot;Write `parse_products(text)` that uses `csv.DictReader` and returns a list of dictionaries. Convert `price` to a float.&quot;, &quot;starter&quot;: &quot;import csv\nimport io\n\ndef parse_products(text):\n    pass&quot;, &quot;solution&quot;: &quot;import csv\nimport io\n\ndef parse_products(text):\n    rows = list(csv.DictReader(io.StringIO(text)))\n    for r in rows:\n        r['price'] = float(r['price'])\n    return rows&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;parse_products('name,price\\nPen,10\\nBook,45.5')&quot;, &quot;expect&quot;: [{&quot;name&quot;: &quot;Pen&quot;, &quot;price&quot;: 10.0}, {&quot;name&quot;: &quot;Book&quot;, &quot;price&quot;: 45.5}]}], &quot;hint&quot;: &quot;Every CSV value is text until you convert it.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Total of a column&quot;, &quot;story&quot;: &quot;Add up the price column of the CSV text.&quot;, &quot;ask&quot;: &quot;Write `total_price(text)` returning the sum of the `price` column.&quot;, &quot;starter&quot;: &quot;import csv\nimport io\n\ndef total_price(text):\n    pass&quot;, &quot;solution&quot;: &quot;import csv\nimport io\n\ndef total_price(text):\n    return sum(float(r['price']) for r in csv.DictReader(io.StringIO(text)))&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;total_price('name,price\\nPen,10\\nBook,45.5')&quot;, &quot;expect&quot;: 55.5}, {&quot;call&quot;: &quot;total_price('name,price\\n')&quot;, &quot;expect&quot;: 0}], &quot;hint&quot;: &quot;A generator expression inside `sum` keeps it short.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Write CSV text&quot;, &quot;story&quot;: &quot;Turn a list of dictionaries back into CSV text.&quot;, &quot;ask&quot;: &quot;Write `to_csv(rows)` returning CSV text (with header `name,price` and `\\n` line ends) using `csv.DictWriter` and `io.StringIO`.&quot;, &quot;starter&quot;: &quot;import csv\nimport io\n\ndef to_csv(rows):\n    pass&quot;, &quot;solution&quot;: &quot;import csv\nimport io\n\ndef to_csv(rows):\n    out = io.StringIO()\n    w = csv.DictWriter(out, fieldnames=['name', 'price'], lineterminator='\\n')\n    w.writeheader()\n    w.writerows(rows)\n    return out.getvalue()&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;to_csv([{'name':'Pen','price':10}])&quot;, &quot;expect&quot;: &quot;name,price\nPen,10\n&quot;}], &quot;hint&quot;: &quot;Write the header first, then the rows.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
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
