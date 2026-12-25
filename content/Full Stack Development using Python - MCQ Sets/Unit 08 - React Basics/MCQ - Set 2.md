# Unit 8: React Basics - Set 2

### Full Stack Development using Python - MCQ - 8.2.1

Difficulty: Easy

Topic: Declarative rendering

What does a React component describe?

A. The order in which CSS files load

B. The DOM steps to change one element

C. The SQL to load the page's data

D. The screen for the current data

Answer: D

Explanation: A component returns a description of what should appear for the current data. When the data changes, React calls it again and updates only the parts of the real page that differ.

### Full Stack Development using Python - MCQ - 8.2.2

Difficulty: Easy

Topic: Two development servers

During full-stack development, which ports do the two servers usually use?

A. Both on 5173

B. React on 5173, Django on 8000

C. Both on 8000, sharing one server

D. React on 8000, Django on 5173

Answer: B

Explanation: Vite's development server serves the React front end at port 5173, and Django's runserver serves the API at port 8000. Both run side by side while developing, each in its own terminal, and the front end calls the API across them.

### Full Stack Development using Python - MCQ - 8.2.3

Difficulty: Medium

Topic: Entry point

What does `createRoot(document.getElementById('root')).render(<App />)` in `main.jsx` do?

A. Creates the `index.html` file

B. Draws `App` inside the root `div`

C. Fetches `App` from the Django API

D. Starts the Vite development server

Answer: B

Explanation: index.html contains an empty element with id root. createRoot tells React to manage that element, and render draws the App component inside it; everything on screen comes from App and the components it uses.

### Full Stack Development using Python - MCQ - 8.2.4

Difficulty: Easy

Topic: Hot module replacement

With `npm run dev` running, a developer saves a change to `App.jsx`. What happens in the open browser tab?

A. Nothing until the tab is refreshed

B. The page updates without a reload

C. A new production build is created

D. The dev server restarts and the tab closes

Answer: B

Explanation: Vite's development server pushes saved changes to the browser straight away, a feature called hot module replacement. The page updates without a full reload, so the developer sees each change almost instantly while the app keeps running.

### Full Stack Development using Python - MCQ - 8.2.5

Difficulty: Easy

Topic: Self-closing tags

Which JSX is valid?

A. `<img src={logo} alt="Logo" />`

B. `<input type="text">`

C. `<br></br><img src={logo} alt="Logo">`

D. `<img src={logo} alt="Logo">`

Answer: A

Explanation: In JSX, every element must be closed. Elements without children, such as img, br and input, are written with a closing slash, as in <img ... />. Leaving the slash out is a build error rather than a warning.

### Full Stack Development using Python - MCQ - 8.2.6

Difficulty: Medium

Topic: Inline style objects

How is `style="color: green; font-weight: bold"` written in JSX?

A. `css={{ color: "green" }}`

B. `style="color: green; font-weight: bold"`

C. `style={color: green, font-weight: bold}`

D. `style={{ fontWeight: "bold" }}`

Answer: D

Explanation: The style prop takes a JavaScript object, so it needs one pair of braces for JSX and one for the object. CSS property names are written in camelCase, such as fontWeight, and the values are written as strings or numbers.

### Full Stack Development using Python - MCQ - 8.2.7

Difficulty: Medium

Topic: Escaping in JSX

A dish name from the API contains `<script>`. It is shown with `{dish.name}`. What happens?

A. The script runs in the browser

B. React refuses to render

C. The text appears literally

D. The name is removed from the page

Answer: C

Explanation: Text placed in braces is always inserted as text, never as HTML. The tag is displayed as characters on screen instead of running, much like Django's template escaping. This protects users from scripts hidden in data that came from an API.

### Full Stack Development using Python - MCQ - 8.2.8

Difficulty: Easy

Topic: Named exports

`Price.jsx` contains `export function Price() {...}`. Which import works?

A. `import * Price from "./Price.jsx"`

B. `import Price from "./Price.jsx"`

C. `import { Price } from "./Price.jsx"`

D. `import Price, { default as Price } from "./Price.jsx"`

Answer: C

Explanation: A named export is imported by its name inside braces. The form without braces imports a default export, which this file does not have, so that import would fail. A file can hold several named exports for small helpers.

### Full Stack Development using Python - MCQ - 8.2.9

Difficulty: Easy

Topic: Destructuring props

A component is declared as `function DishCard({ name, price })`. What does it receive?

A. The parent's state

B. Two separate positional arguments

C. One props object, unpacked

D. A list of the two values

Answer: C

Explanation: A component receives all its props as one object. Destructuring in the parameter list pulls out name and price as variables, which is shorter than writing props.name and props.price.

### Full Stack Development using Python - MCQ - 8.2.10

Difficulty: Medium

Topic: Default prop values

`function Badge({ text, colour = "grey" })` is used as `<Badge text="New" />`. What colour does the badge use?

A. An empty string

B. `grey`

C. An error is raised

D. `undefined`

Answer: B

Explanation: Destructuring allows a default for any prop the parent leaves out. No colour was passed, so colour takes its default value, grey. A colour passed by the parent would replace the default.

### Full Stack Development using Python - MCQ - 8.2.11

Difficulty: Hard

Topic: Boolean props

What value does a child receive for `small` in `<Badge text="New" small />`?

A. `true`

B. `"small"`

C. `undefined`

D. `""`

Answer: A

Explanation: A prop written with no value is passed as true. It is the JSX shorthand for small={true}, which suits on-off settings. Leaving the prop out entirely would make it undefined, which behaves like false.

### Full Stack Development using Python - MCQ - 8.2.12

Difficulty: Hard

Topic: Functions as props

`MenuItem` receives `onAdd` and calls `onAdd(dish.name)` when its button is clicked. Which statement is true?

A. The child changes the parent's state directly

B. `onAdd` runs once, during rendering

C. The parent decides what adding means

D. Data now flows from child to parent as props

Answer: C

Explanation: A function passed as a prop lets a child report an event without knowing what should happen. The child calls it, and the parent's function decides, for example by updating the cart, while data itself still flows downwards.

### Full Stack Development using Python - MCQ - 8.2.13

Difficulty: Hard

Topic: useState initial value

After `setFavourite(true)` re-renders the component, the line `const [favourite, setFavourite] = useState(false)` runs again. What is `favourite`?

A. `true`

B. `null`

C. `undefined`

D. `false`

Answer: A

Explanation: React uses the initial value only on the first render. On following renders, useState returns the stored current value, so the component runs from the top but sees true, and the JSX describes the filled heart.

### Full Stack Development using Python - MCQ - 8.2.14

Difficulty: Medium

Topic: Separate state per instance

Two `<Favourite />` components are on the page. Only the second button is clicked. Which hearts are filled?

A. Only the first

B. Both

C. Only the second

D. Neither, until reload

Answer: C

Explanation: State belongs to each use of a component. Every Favourite on the page gets its own favourite variable, so clicking one changes only that one. The two hearts never share a value.

### Full Stack Development using Python - MCQ - 8.2.15

Difficulty: Medium

Topic: Derived values

A cart component stores `cart` and also `total` in state, updating both on every change. Sometimes the total is wrong. What is the better design?

A. Store the total in local storage

B. Store the total in a prop instead

C. Update the total in a `useEffect`

D. Compute the total from the cart

Answer: D

Explanation: A value that can be computed from existing state should be computed during render. Keeping a second piece of state in agreement by hand means it will eventually disagree; computing it makes that impossible.

### Full Stack Development using Python - MCQ - 8.2.16

Difficulty: Hard

Topic: Rules of hooks

A component calls `useState` inside an `if (isOpen)` block. Why does React forbid this?

A. Hooks are matched by call order

B. `if` blocks run after rendering

C. State inside `if` becomes a prop

D. Hooks cannot use booleans

Answer: A

Explanation: React tracks hooks by the order in which they are called on each render. A hook inside a condition may be skipped on some renders, which shifts the order and mixes up the state. Hooks are called only at the top level.

### Full Stack Development using Python - MCQ - 8.2.17

Difficulty: Easy

Topic: Passing handlers

Which button runs `handleClick` only when clicked?

A. `<button onClick={handleClick}>`

B. `<button click={handleClick}>`

C. `<button onClick={handleClick()}>`

D. `<button onclick="handleClick">`

Answer: A

Explanation: onClick takes the function itself. Writing handleClick() calls the function while rendering and passes its return value, so it would run at the wrong time and not on clicks. Passing the function lets React call it when the event happens.

### Full Stack Development using Python - MCQ - 8.2.18

Difficulty: Medium

Topic: Handlers with arguments

A menu needs `addDish("Idli")` to run when the Idli button is clicked. Which is correct?

A. `onClick="addDish('Idli')"`

B. `onClick={addDish.bind("Idli")}` on every button

C. `onClick={addDish("Idli")}`

D. `onClick={() => addDish("Idli")}`

Answer: D

Explanation: Wrapping the call in an arrow function gives onClick a function to run when the button is clicked. When the button is clicked, the arrow function runs and calls addDish with the argument. Writing addDish("Idli") directly would call it during rendering instead.

### Full Stack Development using Python - MCQ - 8.2.19

Difficulty: Hard

Topic: One handler for many fields

```jsx
function handleChange(e) {
  const { name, value } = e.target;
  setForm({ ...form, [name]: value });
}
```

A new input is added with `name="phone"`, but the state object has no `phone` key yet. What happens when the user types?

A. The value is stored under the key `name`

B. A `phone` key is added to the form state

C. React raises an error for the unknown key

D. The input stays empty, as the key is missing

Answer: B

Explanation: [name]: value uses the input's name attribute as the key. Spreading the old form and setting that key creates or replaces it, so typing adds phone to the state object. The same handler therefore serves every field in the form.

### Full Stack Development using Python - MCQ - 8.2.20

Difficulty: Medium

Topic: Checkboxes

In a controlled checkbox, which property holds whether it is ticked?

A. `e.target.checked`

B. `e.target.selected`

C. `e.target.ticked`

D. `e.target.value`

Answer: A

Explanation: Checkboxes report their state in checked, a true or false value. value is the text attached to the checkbox and does not change when it is ticked, so the change handler reads checked for checkbox inputs.

### Full Stack Development using Python - MCQ - 8.2.21

Difficulty: Easy

Topic: onSubmit versus onClick

Why handle submission with `onSubmit` on the `<form>` rather than `onClick` on its button?

A. It avoids the CSRF check

B. `onClick` does not work on buttons

C. `onSubmit` validates fields itself

D. Enter in a field also submits

Answer: D

Explanation: A form is submitted both by its submit button and by pressing Enter in a field. onSubmit on the form catches both, which is what users expect, and the handler can call preventDefault once for every route into submission.

### Full Stack Development using Python - MCQ - 8.2.22

Difficulty: Easy

Topic: map for lists

Which JSX renders one `<li>` per dish?

A. `<li repeat={dishes}>{name}</li>`

B. `{dishes.map(d => <li key={d.id}>{d.name}</li>)}`

C. `{dishes.forEach(d => <li key={d.id}>{d.name}</li>)}`

D. `{for (d of dishes) <li>{d.name}</li>}`

Answer: B

Explanation: map calls the function on every item and returns a new array of the results. Placed in braces, an array of elements is rendered in order. forEach returns nothing, and for is a statement.

### Full Stack Development using Python - MCQ - 8.2.23

Difficulty: Medium

Topic: Key scope

Two different lists on the same page both use the keys 1, 2 and 3. Is that a problem?

A. No; keys are ignored after rendering

B. Yes; keys must be strings

C. No; keys are unique among siblings

D. Yes; keys must be unique per page

Answer: C

Explanation: Keys must be unique only among the siblings of one list. Separate lists can reuse the same values, because React compares keys within each list. Keys are also not passed to the component as a prop.

### Full Stack Development using Python - MCQ - 8.2.24

Difficulty: Medium

Topic: Empty states

A menu component maps over `dishes` and shows a blank area when the list is empty. What does good conditional rendering add?

A. A hidden placeholder item

B. A key on the empty list

C. A `useEffect` that reloads

D. An empty-state message

Answer: D

Explanation: Every case a user can meet, normal, empty and closed, should have a deliberate design. An early return or a ternary showing a short message stops users wondering whether the page is broken.

### Full Stack Development using Python - MCQ - 8.2.25

Difficulty: Hard

Topic: Prop drilling and context

The logged-in user is held in `App` and needed five levels down, with every component in between only forwarding it. Which React feature avoids this?

A. Context with `useContext`

B. Passing the user in the URL

C. A `useEffect` in each level

D. Duplicating the state in every child

Answer: A

Explanation: Passing a value through components that only forward it is called prop drilling. React's Context lets a parent provide a value that any descendant can read with useContext, skipping the levels in between.

### Full Stack Development using Python - MCQ - 8.2.26

Difficulty: Medium

Topic: Where state lives

Text typed in a search box is used only to filter results inside that box. Where should the text's state live?

A. In the top-level `App`

B. In the search box itself

C. In every sibling component

D. In a context for the whole app

Answer: B

Explanation: State should live as low in the tree as possible, but no lower. When only the search box uses the text, the search box should own it, which keeps other components independent.

### Full Stack Development using Python - MCQ - 8.2.27

Difficulty: Hard

Topic: Missing dependencies

An effect fetches dishes for `category` but has an empty dependency array. The user picks a new category. What happens?

A. The effect runs on every keystroke

B. React fetches every category

C. The list keeps the old category

D. The effect runs again automatically

Answer: C

Explanation: With an empty array, the effect runs only once, after the first render. Changing category does not run it again, so the old dishes remain. The array should list every value the effect uses.

### Full Stack Development using Python - MCQ - 8.2.28

Difficulty: Medium

Topic: Effects versus event handlers

A form should reset after submission. Where should the reset happen?

A. In a clean-up function

B. In the submit handler

C. In a `useEffect` watching the form

D. In the component body

Answer: B

Explanation: Responding to a user action is the event handler's job. Effects are for synchronising with things outside React, such as timers or network requests, not for reacting to clicks.

### Full Stack Development using Python - MCQ - 8.2.29

Difficulty: Hard

Topic: Strict Mode effects

In development, the console shows "timer started", "timer cleared", "timer started" on first load. Why?

A. React restarts the timer every second

B. The component renders twice in production

C. The effect has a bug and must be fixed

D. Strict Mode remounts to test clean-up

Answer: D

Explanation: React's Strict Mode deliberately mounts, unmounts and mounts each component again in development, exposing effects without proper clean-up. Production builds run effects once.

### Full Stack Development using Python - MCQ - 8.2.30

Difficulty: Medium

Topic: CSS Modules

Two components each style a `.card` class. One uses `DishCard.module.css` and the other a plain `Profile.css`. What happens to the class names?

A. Only the module's is renamed

B. Neither changes, so they clash

C. Both are renamed to unique names

D. Vite refuses to build

Answer: A

Explanation: Vite rewrites every class in a .module.css file to a unique name, and the component reads it from the imported styles object. A plain CSS file keeps its global class names unchanged.
