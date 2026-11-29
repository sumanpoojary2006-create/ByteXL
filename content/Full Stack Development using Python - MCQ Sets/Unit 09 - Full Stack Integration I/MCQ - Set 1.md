# Unit 9: Full Stack Integration I - Set 1

### Full Stack Development using Python - MCQ - 9.1.1

Difficulty: Easy

Topic: Axios instance

A React app calls the Django API from twelve components, each with the full address `http://127.0.0.1:8000/api/...`. The API moves to a new address. What design would have needed a one-line change?

A. One Axios instance with a `baseURL`

B. Writing the address in `index.html`

C. A `useEffect` in each component

D. Calling `fetch` instead of Axios in each file

Answer: A

Explanation: Creating one configured Axios instance in its own module, with baseURL set, means components use short paths such as /books/. The API's address is written in only one place, so moving the API changes one line.

### Full Stack Development using Python - MCQ - 9.1.2

Difficulty: Medium

Topic: Fetching in an effect

A component loads books with an `async` function defined inside `useEffect`. Why not write `useEffect(async () => { ... }, [])` directly?

A. An effect function cannot be `async`

B. `async` functions cannot call Axios

C. `await` is not allowed inside components

D. Effects run before the component renders

Answer: A

Explanation: An effect may return only a clean-up function or nothing, but an async function always returns a promise. The usual pattern defines an async function inside the effect and calls it straight away.

### Full Stack Development using Python - MCQ - 9.1.3

Difficulty: Easy

Topic: Loading, error and data

A book list shows a blank area while waiting and freezes silently when the server is down. Which state should the component add?

A. A second copy of the books array

B. A `key` prop on the list

C. A timeout of zero seconds

D. `loading` and `error`

Answer: D

Explanation: A component that fetches has three situations to show: still loading, failed, and loaded. Keeping loading and error in state, and switching loading off in finally, lets the user always see something sensible.

### Full Stack Development using Python - MCQ - 9.1.4

Difficulty: Hard

Topic: Axios errors

Inside `catch (err)`, `err.response` is `undefined`. What does that tell the developer?

A. The server answered 400 with field errors

B. The request succeeded with no body

C. The server answered 404

D. No reply reached the code

Answer: D

Explanation: Axios sets err.response only when the server replied. When it is missing, the request got no usable reply, because the server is down, the network failed, or the browser blocked the response.

### Full Stack Development using Python - MCQ - 9.1.5

Difficulty: Medium

Topic: Server-side validation

A React form checks that the title is not empty before sending. Why must the Django API still validate the title?

A. React checks are skipped in production

B. The API is reachable directly

C. DRF ignores data without validation

D. Axios removes empty fields

Answer: B

Explanation: The API is reachable with curl, Postman or any script, bypassing the React form entirely. Rules defined on the server apply to every request, while front-end checks only make the interface friendlier.

### Full Stack Development using Python - MCQ - 9.1.6

Difficulty: Easy

Topic: Same-origin policy

The React app runs at `http://localhost:5173` and the API at `http://localhost:8000`. Are they the same origin?

A. No; React apps have no origin

B. No; the ports differ

C. Yes; both use `http`

D. Yes; the host is the same

Answer: B

Explanation: An origin is the scheme, host and port together, and all three must match. The two addresses differ in port, so they are different origins and the same-origin policy applies.

### Full Stack Development using Python - MCQ - 9.1.7

Difficulty: Medium

Topic: CORS symptoms

The API answers perfectly in Postman, but every request from the React app fails with "Network Error". The Django terminal shows `200` for each request. What is happening?

A. The browser hides the reply

B. Axios cannot read JSON

C. Django rejects requests from React

D. Postman uses a different API

Answer: A

Explanation: The request reached Django and it answered, but the response carried no permission for the page's origin, so the browser blocked the JavaScript from accessing it. Postman is not a browser and does not apply the same-origin policy.

### Full Stack Development using Python - MCQ - 9.1.8

Difficulty: Hard

Topic: Preflight requests

After adding CORS, `GET` requests work but `POST` requests with a token header are blocked. What request is the browser sending first?

A. An `OPTIONS` preflight

B. A `HEAD` request for the token

C. A second `GET` for the page

D. A `PUT` to check permissions

Answer: A

Explanation: For requests that may change data or carry custom headers such as Authorization, the browser first sends an OPTIONS request asking whether the method and headers are allowed. If that preflight is blocked, the real request is never sent.

### Full Stack Development using Python - MCQ - 9.1.9

Difficulty: Medium

Topic: CORS_ALLOWED_ORIGINS

`CORS_ALLOWED_ORIGINS = ["http://localhost:5173/"]` still blocks the React app. What is wrong?

A. The scheme must be `https`

B. The trailing slash

C. The list needs `"*"`

D. The port must be 8000

Answer: B

Explanation: An origin has no path, so it is written without a trailing slash: http://localhost:5173. With the slash the entry never matches the Origin header the browser sends, and the response is blocked as before.

### Full Stack Development using Python - MCQ - 9.1.10

Difficulty: Hard

Topic: CORS_ALLOW_ALL_ORIGINS

A team sets `CORS_ALLOW_ALL_ORIGINS = True` on an API that uses tokens to change user data. What risk does this create?

A. Browsers stop sending tokens

B. Django turns off authentication

C. Any site can act for users

D. The API becomes read-only

Answer: C

Explanation: Allowing every origin lets JavaScript on any website read the API's responses, so a malicious page can use the API on behalf of a visitor. Listing exactly the front end's origins keeps that door closed.

### Full Stack Development using Python - MCQ - 9.1.11

Difficulty: Medium

Topic: Type conversion before sending

A form sends `published_year` straight from an `<input type="number">`. What type does the input give, and what should the form do?

A. A number; send it unchanged

B. A boolean; compare it with 0

C. A string; convert it

D. A date; format it first

Answer: C

Explanation: HTML inputs always produce strings, even number inputs. Converting with Number before building the JSON payload, and sending null for an empty value, gives the API the type it expects.

### Full Stack Development using Python - MCQ - 9.1.12

Difficulty: Medium

Topic: Showing 400 errors

DRF answers a form submission with 400 and `{"title": ["This field may not be blank."]}`. What should the React form do?

A. Send the same data again

B. Show a generic "Error" alert

C. Show it by the title

D. Clear the form and retry

Answer: C

Explanation: DRF's error body maps each field to a list of messages, which is exactly what the form needs. Storing it in state and showing each field's first message beside its input, while keeping the typed values, lets the user fix only what is wrong.

### Full Stack Development using Python - MCQ - 9.1.13

Difficulty: Easy

Topic: Double submissions

On a slow connection, a librarian taps "Save" three times and three identical books are created. What prevents this?

A. Send the request three times on purpose

B. Clear the form before sending

C. Use `PATCH` instead of `POST`

D. Disable the button while saving

Answer: D

Explanation: A saving flag set to true while the request is in progress, and used to disable the button, means repeated taps do nothing until the request finishes. Resetting it in finally brings the button back even on failure.

### Full Stack Development using Python - MCQ - 9.1.14

Difficulty: Medium

Topic: Interceptors

Why add the token with an Axios request interceptor instead of in each call?

A. Tokens must be sent only once

B. Interceptors encrypt the token

C. Every request gets it

D. Axios refuses headers set per call

Answer: C

Explanation: A request interceptor runs for every request made through the instance. It reads the stored token and adds the Authorization header, so no component has to remember to do it, and none of them handle tokens directly.

### Full Stack Development using Python - MCQ - 9.1.15

Difficulty: Hard

Topic: 401 handling

A stored token is deleted on the server. The next request returns 401. What should the response interceptor do?

A. Retry the request forever

B. Clear the stored token

C. Ignore the 401 and continue

D. Store a new random token

Answer: B

Explanation: A 401 means the server no longer accepts the token. Clearing it from storage lets the app fall back to its signed-out state and show the login form, instead of sending a useless token with every request.

### Full Stack Development using Python - MCQ - 9.1.16

Difficulty: Hard

Topic: localStorage risk

Why is storing an API token in `localStorage` a trade-off?

A. It can hold only numbers

B. The server can read it directly

C. Page scripts can read it

D. It is erased on every refresh

Answer: C

Explanation: localStorage keeps the token across refreshes, which is convenient, but any JavaScript running on the page can read it. A cross-site scripting bug would therefore expose the token, which is why some apps keep tokens in memory only.

### Full Stack Development using Python - MCQ - 9.1.17

Difficulty: Easy

Topic: Route parameters

With `<Route path="/books/:bookId" element={<BookDetail />} />`, what does `useParams().bookId` give for `/books/3`?

A. The number `3`

B. `undefined`

C. The whole book object for ID 3

D. The string `"3"`

Answer: D

Explanation: URL parameters are always strings. The component converts the value with Number before comparing it with numeric IDs; comparing "3" with 3 using === would fail, and the book would never be found.

### Full Stack Development using Python - MCQ - 9.1.18

Difficulty: Medium

Topic: Link versus a

A navigation bar uses `<a href="/books">` for its links. Each click resets the app's state. Which change fixes it?

A. Wrap the links in a `<form>`

B. Use `<Link to="/books">`

C. Use `window.location` on click

D. Add `target="_blank"` to each link

Answer: B

Explanation: A plain link makes the browser load a new page from the server, restarting the React app. Link intercepts the click, changes the URL and switches the displayed component without a reload.

### Full Stack Development using Python - MCQ - 9.1.19

Difficulty: Medium

Topic: Debugging with the Network tab

A "Post review" button does nothing. The Network tab, filtered to Fetch/XHR, shows no request at all. Where is the bug?

A. In the CORS settings

B. In Django's serializer

C. In the database

D. In the front-end code

Answer: D

Explanation: If no request appears, it never left the browser. The handler did not run, or ran the wrong code, so the bug lies in the React component before any API call. Fixing the handler comes before looking at the server.

### Full Stack Development using Python - MCQ - 9.1.20

Difficulty: Easy

Topic: Git staging

After editing `models.py` and `App.jsx`, a developer runs `git add backend` and then `git commit`. What does the commit contain?

A. Only the backend change

B. Both changes

C. Neither change

D. Only the frontend change

Answer: A

Explanation: git add places changes in the staging area, and commit records only what is staged. Naming the backend folder staged only that change, so the frontend edit stays uncommitted, ready for a commit of its own.
