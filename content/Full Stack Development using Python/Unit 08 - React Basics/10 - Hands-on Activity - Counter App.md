## The brief

The canteen's token counter needs a tiny screen for the staff member who calls out order numbers: a large number in the middle, buttons to go up and down, and a reset for the start of the day. It must never show a negative token and never go past the day's last token, 200.

![Three buttons update the single count state](images/u08-10-counter-lab-flow.png)

> Three buttons update the single count state

You will build it as a React app with Vite, using a single piece of state, event handlers, conditional rendering and conditional class names. Plan for about ninety minutes.

## What you need before starting

| Requirement | How to check |
|---|---|
| Node.js LTS with npm | `node --version` and `npm --version` print version numbers |
| A code editor | VS Code or similar |

## Part 1: Create the project

1. Create a Vite React project named `token-counter` and install its dependencies.
2. Start the development server and open the address it prints. You should see Vite's starter page.
3. Delete everything inside `src/App.jsx` and `src/App.css`; you will write both from scratch. Remove the import of `index.css` from `src/main.jsx` and delete that file, so that only your own styles apply.

## Part 2: The Counter component

Create `src/Counter.jsx` with a component `Counter` that takes two props, `min` (default `0`) and `max` (default `200`), and holds the current token number in state, starting at `min`.

It renders:

- an `<h1>` reading `Now serving`;
- the current number in an element with class `count`;
- three buttons, in this order, with exactly these labels: `-`, `+`, `Reset`;
- a paragraph with class `note`, shown only when the count is at `min` (text: `Start of the day`) or at `max` (text: `Last token reached`); at any other value, no `note` paragraph is rendered at all.

Behaviour:

| Action | Result |
|---|---|
| Click `+` | Count goes up by 1, but never above `max` |
| Click `-` | Count goes down by 1, but never below `min` |
| Click `Reset` | Count returns to `min` |
| Count is at `min` | The `-` button is disabled |
| Count is at `max` | The `+` button is disabled |

Use the function form of the state setter, `setCount((c) => ...)`, for `+` and `-`.

In `src/App.jsx`, render `<Counter />` with the default props.

## Part 3: Styling

Create `src/Counter.module.css` and use it as a CSS Module.

- The count is displayed in a large font (at least 4rem), centred.
- The count gets an extra class `nearEnd` when it is within 10 of `max` (that is, 190 or more with the default props), which colours it red.
- Disabled buttons look visibly disabled (for example, reduced opacity and a `not-allowed` cursor).

Build the `className` for the count from an array of classes filtered and joined, so the base class is always present and `nearEnd` is added only when needed.

## Part 4: Checkpoints

Check each of these in the browser:

| Step | Expected |
|---|---|
| Open the page | Count 0, `Start of the day` shown, `-` disabled |
| Click `+` three times | Count 3, no note, both `-` and `+` enabled |
| Click `-` once | Count 2 |
| Click `Reset` | Count 0, `Start of the day` shown again |
| In `App.jsx`, change to `<Counter min={195} max={200} />` and reload | Count 195 in red, `Start of the day` shown |
| Click `+` five times | Count 200, `Last token reached` shown, `+` disabled |
| Open the browser's developer tools, Elements tab, and inspect the count | Its class names are the generated CSS Module names, not plain `count` |

Change `App.jsx` back to `<Counter />` before submitting.

## What to submit

- The `src` folder, `package.json` and `index.html` as a zip, without `node_modules` and `dist`.
- `screens.png`: three screenshots side by side, at counts 0, 3 and 200 (the last with `min={195}` as in the checkpoints).
- `notes.md`: two or three sentences explaining why the function form `setCount((c) => c + 1)` is preferred here over `setCount(count + 1)`.
