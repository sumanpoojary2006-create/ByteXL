# Unit 8: React Basics - Set 1

### Full Stack Development using Python - MCQ - 8.1.1

Difficulty: Easy

Topic: Single-page applications

A student adds a dish to the cart in a React canteen app, and only the cart badge changes while a half-typed comment stays in its box. What makes this possible?

A. JavaScript redraws only the changed parts

B. The browser caches every possible page in advance

C. Django templates re-render the cart badge

D. The server sends a new HTML page for every click

Answer: A

Explanation: A single-page application loads one HTML page and its JavaScript once. Afterwards, JavaScript in the browser updates the page itself, fetching JSON when it needs data, so the rest of the page, including typed text, is left untouched.

### Full Stack Development using Python - MCQ - 8.1.2

Difficulty: Easy

Topic: Vite project files

A teammate commits a React project with its `node_modules` folder. Why is this a mistake?

A. The app cannot run unless `node_modules` is renamed

B. `npm install` rebuilds it from `package.json`

C. `node_modules` holds the app's own components

D. Vite deletes `node_modules` during every build

Answer: B

Explanation: node_modules holds the installed packages, which npm install recreates from the list in package.json. It is large and machine-specific, so it is never committed, in the same way a Python .venv folder is left out of Git.

### Full Stack Development using Python - MCQ - 8.1.3

Difficulty: Medium

Topic: Building for production

After `npm run build`, what does the deployed front end need on the server?

A. Only a static host for `dist/`

B. Node.js running `npm run dev`

C. A Django view for every component

D. The `src/` folder and `node_modules`

Answer: A

Explanation: npm run build turns the app into plain HTML, CSS and JavaScript files in the dist folder. These are static files that any static host can serve; no Node.js process is needed on the server.

### Full Stack Development using Python - MCQ - 8.1.4

Difficulty: Easy

Topic: Component names

A developer writes `function dishCard() { ... }` and uses it as `<dishCard />`. Nothing appears where the card should be. Why?

A. It is read as an HTML tag

B. The component must be called `DishCard()`

C. Components must be written as classes

D. JSX cannot render functions

Answer: A

Explanation: JSX tells components apart from built-in HTML elements by the first letter. A lower-case name is treated as an unknown HTML tag, not as a call to the function, so components must start with a capital letter, such as DishCard.

### Full Stack Development using Python - MCQ - 8.1.5

Difficulty: Medium

Topic: One root element

A component returns two sibling `<p>` elements at the top level, and the build fails. Which fix avoids adding an extra element to the page?

A. Rename the second `<p>` to `<span>`

B. Wrap them in a fragment, `<>...</>`

C. Return them as a comma-separated list

D. Add `return` before each paragraph

Answer: B

Explanation: A component function can return only one value, so sibling elements must be wrapped. A fragment groups them without producing any element in the HTML output, so the page structure and styling stay unchanged.

### Full Stack Development using Python - MCQ - 8.1.6

Difficulty: Easy

Topic: JSX attribute names

Which JSX gives a paragraph the CSS class `price`?

A. `<p class="price">`

B. `<p class="price" className="price">`

C. `<p cssClass="price">`

D. `<p className="price">`

Answer: D

Explanation: JSX is turned into JavaScript, where class is a reserved word, so the attribute is written className. It becomes the ordinary class attribute in the HTML that reaches the browser.

### Full Stack Development using Python - MCQ - 8.1.7

Difficulty: Medium

Topic: Expressions in braces

A developer writes `{if (dish.veg) { "Veg" }}` inside JSX to show a label. The build fails. What is the correct way to write it?

A. `{if dish.veg: "Veg"}`

B. `{{ dish.veg|yesno:"Veg," }}`

C. `{dish.veg ? "Veg" : ""}`

D. `{for (dish.veg) "Veg"}`

Answer: C

Explanation: Curly braces in JSX accept only expressions, which produce a value. if is a statement, so it cannot go inside braces; a conditional expression with ? and : chooses between two values and works.

### Full Stack Development using Python - MCQ - 8.1.8

Difficulty: Medium

Topic: Passing props

`<DishCard name="Idli" price="40" />` makes the total show `4040` when two are added. What is wrong?

A. `DishCard` must read `props.price.value`

B. The price was passed as a string

C. Props cannot hold numbers

D. `name` and `price` were passed in the wrong order

Answer: B

Explanation: A prop written in quotes is passed as a string, and adding strings joins them. Non-string values go in braces, price={40}, so the component receives a number and arithmetic adds the prices instead of joining their text.

### Full Stack Development using Python - MCQ - 8.1.9

Difficulty: Hard

Topic: Props are read-only

A `QuantityPicker` component receives `qty` as a prop and writes `qty = qty + 1` when its button is clicked. Why is the screen not updating, and what is the fix?

A. Props must be changed with `setProps`

B. Props update only after a page reload

C. `qty` must be renamed to `quantity`

D. Props are read-only

Answer: D

Explanation: Props belong to the parent and must not be changed by the child; reassigning one does not tell React to re-render. A value that changes while the page is open belongs in state, owned by the component that changes it or by its parent.

### Full Stack Development using Python - MCQ - 8.1.10

Difficulty: Medium

Topic: children

```jsx
<Card title="Today's special">
  <p>Haleem, Rs 180</p>
</Card>
```

Where does the paragraph appear?

A. After the card, outside its frame

B. Where `Card` places `{children}`

C. Nowhere, unless passed as `content=`

D. Before the card's title, always

Answer: B

Explanation: Anything written between a component's opening and closing tags is passed as the special children prop. Card decides where it goes by placing {children} in its JSX, which suits layout components that wrap unknown content.

### Full Stack Development using Python - MCQ - 8.1.11

Difficulty: Easy

Topic: Why plain variables fail

A favourite button changes a local `let favourite = false` on click. The console shows the new value, but the heart icon never changes. Why?

A. Clicks do not run functions in React

B. React was never told to re-render

C. The console shows a different variable

D. The variable is read-only

Answer: B

Explanation: Changing an ordinary variable does not tell React that anything needs redrawing, and every render starts with a fresh local variable anyway. State set through useState's setter stores the value and triggers a re-render.

### Full Stack Development using Python - MCQ - 8.1.12

Difficulty: Hard

Topic: Function form of setState

```jsx
const [plates, setPlates] = useState(0);
function addTwo() {
  setPlates(plates + 1);
  setPlates(plates + 1);
}
```

`addTwo` runs once. What is `plates` afterwards?

A. `3`

B. `2`

C. `0`

D. `1`

Answer: D

Explanation: State updates are applied after the handler finishes, so plates is still 0 during both calls, and both ask for 0 + 1. Using setPlates(p => p + 1) applies each update to the latest value, giving 2.

### Full Stack Development using Python - MCQ - 8.1.13

Difficulty: Medium

Topic: Replacing arrays in state

A cart is stored with `useState([])`. A handler runs `cart.push(item)` and the cart on screen does not update. Which line fixes it?

A. `setCart([...cart, item])`

B. `cart = [...cart, item]`

C. `setCart(cart.push(item))`

D. `cart.push(item); setCart(cart)`

Answer: A

Explanation: React re-renders when the state value is a different value. push changes the same array, so React may not notice. Creating a new array with spread and passing it to the setter makes the change visible.

### Full Stack Development using Python - MCQ - 8.1.14

Difficulty: Medium

Topic: Controlled inputs

An input is written as `<input value={query} />` with no `onChange`. What does the user experience?

A. Typing does nothing

B. The input becomes a checkbox

C. React reads the value only on submit

D. Typing works, but the value is not saved

Answer: A

Explanation: With value set from state, React keeps forcing the input back to that value. Without onChange to update the state, the state never changes, so the input appears frozen, and React warns about it in the console.

### Full Stack Development using Python - MCQ - 8.1.15

Difficulty: Hard

Topic: preventDefault

A React feedback form's `onSubmit` handler saves the comment in state, but the page reloads and the thank-you message disappears. What is missing?

A. `onClick` on the submit button

B. `e.stopReload(true)`

C. `e.preventDefault()`

D. `method="post"` on the form

Answer: C

Explanation: A form's default behaviour is to submit and reload the page, which wipes out the React app's state. Calling e.preventDefault() at the start of the submit handler stops that, so React handles the submission itself.

### Full Stack Development using Python - MCQ - 8.1.16

Difficulty: Hard

Topic: Keys

A list uses array indexes as keys, and each item has its own note box. A user types a note beside Idli, then a new dish is added at the top. The note now appears beside the new dish. What fixes it?

A. Add new dishes only at the end

B. Use `Math.random()` as the key

C. Remove the keys to silence the warning

D. Use the dish's ID as the key

Answer: D

Explanation: React uses keys to match items between renders. With index keys, the item at position 0 is assumed to be the same item, so its input stays at position 0. A stable ID from the data lets React move each item's state with it.

### Full Stack Development using Python - MCQ - 8.1.17

Difficulty: Medium

Topic: The zero trap

`{count && <span>{count} items</span>}` shows a stray `0` when the cart is empty. Which condition fixes it?

A. `{!count && <span>...</span>}`

B. `{count || <span>...</span>}`

C. `{count > 0 && <span>...</span>}`

D. `{count === 0 && <span>...</span>}`

Answer: C

Explanation: && returns its left side when that side is falsy. false and null render nothing, but the number 0 renders as text. Writing a true comparison, count > 0, gives false instead of 0.

### Full Stack Development using Python - MCQ - 8.1.18

Difficulty: Medium

Topic: Lifting state up

A `Menu` and a `CartSummary` are siblings, and adding a dish in the menu must update the summary. Where should the cart state live?

A. In `Menu`, passed sideways

B. In a global variable

C. In their closest common parent

D. In `CartSummary`, read by `Menu`

Answer: C

Explanation: Props flow only from parent to child, so siblings cannot share state directly. Moving the cart into their closest common parent lets it pass the cart down to the summary and an add function down to the menu.

### Full Stack Development using Python - MCQ - 8.1.19

Difficulty: Easy

Topic: useEffect dependencies

An effect fetches the menu with `useEffect(() => { ... }, [])`. When does it run?

A. Before the component first renders

B. Every time the user clicks

C. Once, after the first render

D. After every render

Answer: C

Explanation: An empty dependency array tells React to run the effect only once, after the component's first render, which suits loading data when a component appears. Leaving the array out would run it after every render instead.

### Full Stack Development using Python - MCQ - 8.1.20

Difficulty: Hard

Topic: Clean-up functions

A timer component starts `setInterval` in an effect but returns no clean-up. The component is hidden and shown five times. What happens?

A. Only one interval ever runs

B. React throws an error on hiding

C. The interval stops when hidden

D. Several intervals keep running

Answer: D

Explanation: Without a clean-up, nothing stops an interval when the component is removed, and each new mount starts another one. Returning () => clearInterval(id) from the effect lets React stop it on removal and before re-running.
