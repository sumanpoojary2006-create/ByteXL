## The brief from the fest help desk

At the college fest's help desk, volunteers print name badges for visitors. They want a small web app: type a visitor's name and see the badge preview update as they type, clear the field with one click, and get a clear prompt when the field is empty. Once a name is confirmed, it should be added to a list of today's badges, which the volunteers can also clear item by item.

![The app shows a message when empty, a preview while typing and resets on clear](images/u11-07-name-form-states.png)

> The app shows a message when empty, a preview while typing and resets on clear

You will build it as a React app with Vite, split into components that share state through their common parent. Plan for about three hours.

## Part 1: Project and structure

Create a Vite React project named `badge-desk`. Remove the starter content and the import of `index.css` from `main.jsx`. Build the app from these components, each in its own file in `src/components/`:

| Component | Responsibility | Props |
|---|---|---|
| `NameForm` | The text input, the Add and Clear buttons, and the empty-input message | `name`, `onNameChange`, `onAdd`, `onClear` |
| `BadgePreview` | Shows how the badge will look for the current name | `name` |
| `BadgeList` | Lists the confirmed badges with a Remove button on each | `badges`, `onRemove` |

`App` owns all the state and passes it down: the current name being typed, and the list of confirmed badges. None of the three components may call `useState`.

## Part 2: The form

`NameForm` renders a `<form>` containing a controlled text input (label `Visitor name`), an `Add badge` submit button and a `Clear` button.

- The input's value always comes from the `name` prop; each keystroke calls `onNameChange` with the new text.
- `Clear` empties the input and puts the cursor back in it. It is a normal button (`type="button"`), so it must not submit the form.
- Submitting the form (by clicking `Add badge` or pressing Enter) calls `onAdd`. The page must not reload.
- When the trimmed name is empty, the form shows the message `Please type a visitor's name.` in a paragraph with class `hint`, and `Add badge` is disabled. When there is text, the message is not rendered at all.
- The input accepts at most 30 characters. Below it, a small counter shows `N / 30`.

## Part 3: The badge preview

`BadgePreview` shows a card with the heading `TechFest 2026`, the text `VISITOR`, and the name formatted for a badge:

- surrounding spaces removed and inner runs of spaces collapsed to one;
- each word capitalised, the rest of the word in lower case (`  mEERA   rao ` becomes `Meera Rao`);
- when the formatted name is empty, the preview shows `Your name here` in a grey, italic style instead.

Write the formatting as a separate function, `formatName(raw)`, in `src/formatName.js`, exported so it can be reused, and use it both in the preview and when adding a badge.

## Part 4: The badge list

When a badge is added, `App` appends the formatted name to the list, with a unique id (`crypto.randomUUID()` or an increasing number), and clears the input.

- Adding a name already in the list (compared after formatting, ignoring case) does not add it again; instead the form shows `<Name> already has a badge.` in the `hint` paragraph until the input changes.
- `BadgeList` shows `Badges printed today: N` and the names in an ordered list, each with a `Remove` button. Use the id as the `key`.
- With no badges, it shows `No badges yet.` instead of an empty list.

## Part 5: Styling

Use a CSS Module per component. The preview should look like a badge (a bordered card with the fest name at the top and the visitor name large and bold). The `hint` paragraph uses a warning colour. Keep the layout simple: form and preview side by side on wide screens is a bonus, not a requirement.

## Checkpoints

| Action | Expected |
|---|---|
| Open the page | Empty input, `Please type a visitor's name.`, `Add badge` disabled, preview shows `Your name here`, `No badges yet.` |
| Type `  mEERA   rao ` | Preview shows `Meera Rao`, counter shows `14 / 30`, no hint |
| Press Enter | `Meera Rao` added; input cleared; `Badges printed today: 1` |
| Type `meera RAO` and press Enter | Not added; hint reads `Meera Rao already has a badge.` |
| Click `Clear` | Input empty, cursor in the input, hint back to the empty-name message |
| Add `Ravi Teja` and `Sana Fatima`, then remove `Ravi Teja` | List shows Meera Rao and Sana Fatima, `Badges printed today: 2` |
| Type 35 characters | The input stops at 30 |

## Reference solution

Try the project yourself first. When you want to check your work, or you are stuck, open the tabs below: each tab is one file of a working solution.

<!-- widget: sol-p07 -->
<iframe title="Reference solution: Name Form App" width="100%" height="640" style="border:0;width:100%;height:640px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;en&quot;&gt;&lt;head&gt;&lt;meta charset=&quot;utf-8&quot;&gt;&lt;meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;&gt;
&lt;style&gt;
*{box-sizing:border-box}html,body{margin:0;height:100%;overflow:hidden}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:8px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;height:100%;display:flex;flex-direction:column}
.top{padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3;display:flex;gap:10px;align-items:center}
.top b{font-size:15px}.top .sp{flex:1}.top button{font:inherit;font-size:13px;border-radius:8px;border:1px solid #2a78d6;background:#fff;color:#2a78d6;padding:2px 12px;cursor:pointer}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:8px 12px;border-bottom:1px solid #e3eefa;flex:none}
.tab{border:1px solid #b9d3f0;background:#fff;border-radius:8px;padding:2px 10px;font:12.5px Consolas,Menlo,monospace;cursor:pointer;color:#2a5d94;white-space:nowrap}
.tab.on{background:#2a78d6;color:#fff;border-color:#2a78d6}.tab.out{font-family:Calibri,sans-serif;border-style:dashed}
.note{flex:none;padding:6px 14px;background:#fff8e6;border-bottom:1px solid #f2e3b3;font-size:13.5px}
.body{flex:1;min-height:0;overflow:auto;background:#f7fafd}
pre{margin:0;padding:10px 14px;font:13px/1.55 Consolas,Menlo,monospace;white-space:pre;tab-size:4}
.ln{display:flex}.ln i{color:#8aa3bd;font-style:normal;width:34px;flex:none;text-align:right;padding-right:10px;user-select:none}
&lt;/style&gt;&lt;/head&gt;&lt;body&gt;
&lt;div class=&quot;card&quot;&gt;&lt;div class=&quot;top&quot;&gt;&lt;b id=&quot;ttl&quot;&gt;&lt;/b&gt;&lt;span class=&quot;sp&quot;&gt;&lt;/span&gt;&lt;button id=&quot;cp&quot;&gt;Copy file&lt;/button&gt;&lt;/div&gt;
&lt;div class=&quot;note&quot; id=&quot;note&quot;&gt;&lt;/div&gt;&lt;div class=&quot;tabs&quot; id=&quot;tabs&quot;&gt;&lt;/div&gt;&lt;div class=&quot;body&quot; id=&quot;body&quot;&gt;&lt;/div&gt;&lt;/div&gt;
&lt;script&gt;
const D={&quot;title&quot;: &quot;Reference solution: Name Form App&quot;, &quot;note&quot;: &quot;Build it yourself first. Use these files to check your work, or to get unstuck, then compare them with your own code line by line.&quot;, &quot;files&quot;: [{&quot;name&quot;: &quot;src/App.jsx&quot;, &quot;code&quot;: &quot;import { useState } from \&quot;react\&quot;;\nimport { formatName } from \&quot;./formatName\&quot;;\nimport NameForm from \&quot;./components/NameForm\&quot;;\nimport BadgePreview from \&quot;./components/BadgePreview\&quot;;\nimport BadgeList from \&quot;./components/BadgeList\&quot;;\n\nlet nextId = 1;\n\nexport default function App() {\n  const [name, setName] = useState(\&quot;\&quot;);\n  const [badges, setBadges] = useState([]);\n  const [duplicate, setDuplicate] = useState(\&quot;\&quot;);\n\n  function handleNameChange(value) {\n    setName(value);\n    setDuplicate(\&quot;\&quot;);\n  }\n\n  function handleAdd() {\n    const formatted = formatName(name);\n    if (!formatted) return;\n    const exists = badges.some((b) =&gt; b.name.toLowerCase() === formatted.toLowerCase());\n    if (exists) {\n      setDuplicate(`${formatted} already has a badge.`);\n      return;\n    }\n    setBadges([...badges, { id: nextId++, name: formatted }]);\n    setName(\&quot;\&quot;);\n  }\n\n  function handleClear() {\n    setName(\&quot;\&quot;);\n    setDuplicate(\&quot;\&quot;);\n  }\n\n  function handleRemove(id) {\n    setBadges(badges.filter((b) =&gt; b.id !== id));\n  }\n\n  return (\n    &lt;main&gt;\n      &lt;NameForm\n        name={name}\n        message={duplicate}\n        onNameChange={handleNameChange}\n        onAdd={handleAdd}\n        onClear={handleClear}\n      /&gt;\n      &lt;BadgePreview name={name} /&gt;\n      &lt;BadgeList badges={badges} onRemove={handleRemove} /&gt;\n    &lt;\/main&gt;\n  );\n}&quot;}, {&quot;name&quot;: &quot;src/formatName.js&quot;, &quot;code&quot;: &quot;export function formatName(raw) {\n  return raw\n    .trim()\n    .split(/\\s+/)\n    .filter(Boolean)\n    .map((word) =&gt; word[0].toUpperCase() + word.slice(1).toLowerCase())\n    .join(\&quot; \&quot;);\n}&quot;}, {&quot;name&quot;: &quot;src/main.jsx&quot;, &quot;code&quot;: &quot;import { StrictMode } from \&quot;react\&quot;;\nimport { createRoot } from \&quot;react-dom/client\&quot;;\nimport App from \&quot;./App.jsx\&quot;;\n\ncreateRoot(document.getElementById(\&quot;root\&quot;)).render(\n  &lt;StrictMode&gt;\n    &lt;App /&gt;\n  &lt;\/StrictMode&gt;\n);&quot;}, {&quot;name&quot;: &quot;src/components/BadgeList.jsx&quot;, &quot;code&quot;: &quot;import styles from \&quot;./BadgeList.module.css\&quot;;\n\nexport default function BadgeList({ badges, onRemove }) {\n  if (badges.length === 0) return &lt;p&gt;No badges yet.&lt;\/p&gt;;\n  return (\n    &lt;section&gt;\n      &lt;h3&gt;Badges printed today: {badges.length}&lt;\/h3&gt;\n      &lt;ol className={styles.list}&gt;\n        {badges.map((b) =&gt; (\n          &lt;li key={b.id}&gt;\n            {b.name} &lt;button onClick={() =&gt; onRemove(b.id)}&gt;Remove&lt;\/button&gt;\n          &lt;\/li&gt;\n        ))}\n      &lt;\/ol&gt;\n    &lt;\/section&gt;\n  );\n}&quot;}, {&quot;name&quot;: &quot;src/components/BadgeList.module.css&quot;, &quot;code&quot;: &quot;.list li {\n  margin: 4px 0;\n}&quot;}, {&quot;name&quot;: &quot;src/components/BadgePreview.jsx&quot;, &quot;code&quot;: &quot;import { formatName } from \&quot;../formatName\&quot;;\nimport styles from \&quot;./BadgePreview.module.css\&quot;;\n\nexport default function BadgePreview({ name }) {\n  const formatted = formatName(name);\n  return (\n    &lt;section className={styles.badge}&gt;\n      &lt;h2&gt;TechFest 2026&lt;\/h2&gt;\n      &lt;p&gt;VISITOR&lt;\/p&gt;\n      {formatted ? (\n        &lt;p className={styles.name}&gt;{formatted}&lt;\/p&gt;\n      ) : (\n        &lt;p className={styles.empty}&gt;Your name here&lt;\/p&gt;\n      )}\n    &lt;\/section&gt;\n  );\n}&quot;}, {&quot;name&quot;: &quot;src/components/BadgePreview.module.css&quot;, &quot;code&quot;: &quot;.badge {\n  border: 2px solid #1e3a5f;\n  border-radius: 12px;\n  padding: 12px 20px;\n  width: 260px;\n  text-align: center;\n}\n.name {\n  font-size: 1.6rem;\n  font-weight: 700;\n}\n.empty {\n  color: #888;\n  font-style: italic;\n}&quot;}, {&quot;name&quot;: &quot;src/components/NameForm.jsx&quot;, &quot;code&quot;: &quot;import { useRef } from \&quot;react\&quot;;\nimport styles from \&quot;./NameForm.module.css\&quot;;\n\nexport default function NameForm({ name, message, onNameChange, onAdd, onClear }) {\n  const inputRef = useRef(null);\n  const empty = name.trim() === \&quot;\&quot;;\n\n  function handleSubmit(event) {\n    event.preventDefault();\n    onAdd();\n  }\n\n  function handleClear() {\n    onClear();\n    inputRef.current.focus();\n  }\n\n  return (\n    &lt;form onSubmit={handleSubmit}&gt;\n      &lt;label htmlFor=\&quot;visitor\&quot;&gt;Visitor name&lt;\/label&gt;\n      &lt;input\n        id=\&quot;visitor\&quot;\n        ref={inputRef}\n        value={name}\n        maxLength={30}\n        onChange={(e) =&gt; onNameChange(e.target.value)}\n      /&gt;\n      &lt;small&gt;{name.length} / 30&lt;\/small&gt;\n      {empty &amp;&amp; &lt;p className={styles.hint}&gt;Please type a visitor&#x27;s name.&lt;\/p&gt;}\n      {!empty &amp;&amp; message &amp;&amp; &lt;p className={styles.hint}&gt;{message}&lt;\/p&gt;}\n      &lt;button type=\&quot;submit\&quot; disabled={empty}&gt;Add badge&lt;\/button&gt;\n      &lt;button type=\&quot;button\&quot; onClick={handleClear}&gt;Clear&lt;\/button&gt;\n    &lt;\/form&gt;\n  );\n}&quot;}, {&quot;name&quot;: &quot;src/components/NameForm.module.css&quot;, &quot;code&quot;: &quot;.hint {\n  color: #b45309;\n  margin: 6px 0;\n}&quot;}]};const $=i=&gt;document.getElementById(i);
const esc=s=&gt;s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/&lt;/g,&quot;&amp;lt;&quot;).replace(/&gt;/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;$(&quot;note&quot;).textContent=D.note;
let i=0;
function render(){
 $(&quot;tabs&quot;).innerHTML=D.files.map((f,k)=&gt;`&lt;span class=&quot;tab ${f.out?&quot;out&quot;:&quot;&quot;} ${k===i?&quot;on&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;&gt;${esc(f.name)}&lt;/span&gt;`).join(&quot;&quot;);
 $(&quot;tabs&quot;).querySelectorAll(&quot;.tab&quot;).forEach(t=&gt;t.onclick=()=&gt;{i=+t.dataset.k;render();$(&quot;body&quot;).scrollTop=0});
 const f=D.files[i];$(&quot;body&quot;).innerHTML=&quot;&lt;pre&gt;&quot;+(f.out?esc(f.code):f.code.split(&quot;\n&quot;).map((l,n)=&gt;`&lt;div class=&quot;ln&quot;&gt;&lt;i&gt;${n+1}&lt;/i&gt;${esc(l)||&quot; &quot;}&lt;/div&gt;`).join(&quot;&quot;))+&quot;&lt;/pre&gt;&quot;;
}
$(&quot;cp&quot;).onclick=()=&gt;{const ta=document.createElement(&quot;textarea&quot;);ta.value=D.files[i].code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;);$(&quot;cp&quot;).textContent=&quot;Copied&quot;}catch(e){}ta.remove();setTimeout(()=&gt;$(&quot;cp&quot;).textContent=&quot;Copy file&quot;,1500)};
render();
&lt;/script&gt;&lt;/body&gt;&lt;/html&gt;
"></iframe>

## Where to Build This Project

Build this project in a ByteXL Nimbus workspace, a ready-made coding environment that opens in your browser, so nothing needs to be installed on your computer.

1. Go to [bytexl.app/nimbus](https://bytexl.app/nimbus).
2. Click **Create new workspace**.

![The Nimbus dashboard with the Create new workspace button highlighted](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/01_create_new_workspace.png)

3. In the template window, type **React** in the search box, click the **React** card, then click **Next**.

![Search for React, select the React card and click Next](images/nimbus-react-pick-template.png)

4. Enter a workspace name, for example `name-form-app`, and click **Launch Workspace**.

![Enter a workspace name and launch the React workspace](images/nimbus-react-launch.png)

5. Wait for the workspace to open. The editor is on the left and the terminal is at the bottom. Run the project commands from the terminal and edit your components in the editor.
