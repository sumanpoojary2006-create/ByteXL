# Unit 9: Full Stack Integration I - Set 2

### Full Stack Development using Python - MCQ - 9.2.1

Difficulty: Easy

Topic: Axios versus fetch

Which job does Axios do automatically that plain `fetch` leaves to the developer?

A. Converting JSON bodies

B. Creating Django views

C. Starting the Vite server

D. Running requests on the server

Answer: A

Explanation: Axios converts request and response bodies to and from JSON, treats error status codes as errors, and lets a base URL and headers be configured once. With fetch, those steps are written by hand.

### Full Stack Development using Python - MCQ - 9.2.2

Difficulty: Easy

Topic: Response data

After `const res = await api.get("/books/")`, where is the parsed list of books?

A. `res.books`

B. `res.data`

C. `res.body`

D. `res.json`

Answer: B

Explanation: Axios responses carry the parsed JSON in data and the status code in status. The list of books is therefore res.data, ready to be put into state with the setter. Axios has already parsed the JSON.

### Full Stack Development using Python - MCQ - 9.2.3

Difficulty: Easy

Topic: Sending JSON with Axios

`api.post("/books/", { title: "Mr. Sampath", author: 1 })` is called. What does Axios send?

A. A JSON body with the JSON content type

B. Nothing until `JSON.stringify` is called

C. Form data with no content type

D. The object as a query string

Answer: A

Explanation: Axios converts an object passed as the second argument into a JSON body and sets Content-Type: application/json itself, so DRF can parse it into request.data. No manual JSON.stringify call is needed.

### Full Stack Development using Python - MCQ - 9.2.4

Difficulty: Medium

Topic: Service modules

Why keep calls such as `createBook` and `deleteBook` in a `books.js` module rather than in components?

A. URLs and methods live in one place

B. React forbids network calls in components

C. Components cannot import Axios

D. Service modules run faster

Answer: A

Explanation: A service module keeps the details of URLs and methods together. Components ask for what they need in plain terms, and a change to the API affects one file instead of every component that calls it.

### Full Stack Development using Python - MCQ - 9.2.5

Difficulty: Medium

Topic: Error status codes

Axios throws for a 404 response. Where are the status and DRF's message?

A. On `err.response`

B. `err.status` and `err.message` only

C. `err.config.data`

D. `err.request.body`

Answer: A

Explanation: When the server replied, Axios attaches the response to the error. err.response.status holds the code and err.response.data the body, such as DRF's detail message, which the front end can show to the user.

### Full Stack Development using Python - MCQ - 9.2.6

Difficulty: Hard

Topic: Updating state after delete

After `DELETE /api/books/7/` returns 204, a component removes the book from its state instead of fetching the list again. Why is this enough?

A. Deleted books stay in state anyway

B. React refetches automatically

C. The server confirmed it

D. 204 includes the new list

Answer: C

Explanation: A 204 means the server deleted the book. Removing it from state with filter makes the screen match the server's data without another request, saving a round trip to the server.

### Full Stack Development using Python - MCQ - 9.2.7

Difficulty: Easy

Topic: Origins

Which pair of addresses is the same origin?

A. `localhost:5173` and `127.0.0.1:5173`

B. `localhost:5173` and `localhost:8000`

C. `http://localhost:5173` and `https://localhost:5173`

D. Two paths on `localhost:5173`

Answer: D

Explanation: Two URLs share an origin when scheme, host and port all match; the path does not matter. localhost and 127.0.0.1 are different host names even on the same machine, and a change of scheme or port is a different origin.

### Full Stack Development using Python - MCQ - 9.2.8

Difficulty: Medium

Topic: Why browsers block

What does the same-origin policy protect against?

A. React apps calling their own server

B. Servers sending too much data

C. Users opening two tabs

D. Cross-site reading of replies

Answer: D

Explanation: Without the rule, JavaScript on any site could call another site's API with the visitor's cookies and read the answer, such as bank details. Browsers therefore block access to cross-origin responses unless the server allows it.

### Full Stack Development using Python - MCQ - 9.2.9

Difficulty: Medium

Topic: CORS headers

Which response header gives a page's JavaScript permission to read a cross-origin response?

A. `Origin`

B. `Access-Control-Allow-Origin`

C. `Content-Type`

D. `Access-Control-Request-Headers`

Answer: B

Explanation: The browser sends Origin with each cross-origin request. When the response includes Access-Control-Allow-Origin naming that origin, or *, the browser lets the JavaScript read it.

### Full Stack Development using Python - MCQ - 9.2.10

Difficulty: Hard

Topic: CORS middleware placement

`corsheaders` is installed and the origin is listed, but `POST` requests still fail their preflight. What should be checked?

A. The origin uses a trailing slash

B. `DEBUG` is set to `False`

C. The middleware's position

D. The app is listed after `rest_framework`

Answer: C

Explanation: CorsMiddleware has to sit near the top of MIDDLEWARE, above CommonMiddleware, so it can add headers to every response, including preflight OPTIONS answers. Placed lower, it may never handle those requests.

### Full Stack Development using Python - MCQ - 9.2.11

Difficulty: Medium

Topic: localhost versus 127.0.0.1

`CORS_ALLOWED_ORIGINS` lists `http://localhost:5173`, but the developer opens the app at `http://127.0.0.1:5173`. What happens?

A. Only `GET` requests are blocked

B. Requests are blocked

C. Django redirects to localhost

D. Requests work, as both are local

Answer: B

Explanation: localhost and 127.0.0.1 are different host names, so they are different origins. The browser sends 127.0.0.1 as the Origin, which is not listed, so the response is blocked. Listing the address the browser actually shows fixes it.

### Full Stack Development using Python - MCQ - 9.2.12

Difficulty: Medium

Topic: CORS in production

Which approach keeps `CORS_ALLOWED_ORIGINS` correct both on a laptop and on the deployed server?

A. Hard-code every developer's address

B. Turn CORS off in production

C. Read it from an environment variable

D. Use `CORS_ALLOW_ALL_ORIGINS` everywhere

Answer: C

Explanation: Taking the list from an environment variable lets the same code allow http://localhost:5173 on a developer's machine and the real front-end domain on the server, with no code change between them.

### Full Stack Development using Python - MCQ - 9.2.13

Difficulty: Hard

Topic: 500 errors and CORS

A request shows a CORS error in the browser, but only when Django crashes. Where is the real problem?

A. In the CORS settings

B. In the React component's JSX

C. In the browser's cache

D. In Django's traceback

Answer: D

Explanation: A 500 error page may be sent without CORS headers, so the browser reports a CORS problem instead of the crash. The Django terminal running runserver shows the actual traceback, which names the line that failed.

### Full Stack Development using Python - MCQ - 9.2.14

Difficulty: Medium

Topic: Keeping input after errors

After a 400 response, which form behaviour is correct?

A. Clear every input

B. Keep input; show errors

C. Reload the page

D. Disable the form permanently

Answer: B

Explanation: The form should keep what the user typed and show each error next to its field, so the user fixes only what is wrong. Inputs are cleared only after a successful save, when the data is safely stored.

### Full Stack Development using Python - MCQ - 9.2.15

Difficulty: Easy

Topic: Clearing errors on edit

Why does `handleChange` remove a field's error as soon as that field is edited?

A. Stale errors mislead

B. It speeds up the request

C. DRF requires it before resending

D. React cannot show two errors

Answer: A

Explanation: Without clearing it, a corrected field keeps showing its old message until the next submission, which makes users think their correction did not work. Errors on untouched fields remain until the next submission.

### Full Stack Development using Python - MCQ - 9.2.16

Difficulty: Medium

Topic: Edit forms

How does an edit form differ from a create form for the same book API?

A. Uses `DELETE`, then `POST`

B. It loads values and uses `PATCH`

C. Sends no data, only the ID

D. Sends `POST` to the collection URL

Answer: B

Explanation: An edit form starts with the record's values from a GET request and submits with PATCH to that record's URL, getting 200 back. A create form starts empty and posts to the collection, getting 201.

### Full Stack Development using Python - MCQ - 9.2.17

Difficulty: Hard

Topic: non_field_errors

A form stores network failures under `non_field_errors`, the same key DRF uses. Why?

A. One display path

B. DRF requires the key name

C. Field errors cannot be shown

D. Axios sets it automatically

Answer: A

Explanation: DRF reports errors that belong to no single field under non_field_errors. Storing other general failures under the same key lets one piece of display code show both at the top of the form.

### Full Stack Development using Python - MCQ - 9.2.18

Difficulty: Easy

Topic: Token endpoint

How does a React login form obtain a DRF token?

A. `POST` credentials to it

B. Generate it in the browser

C. Read it from a cookie Django sets

D. `GET` `/api/token/?password=...`

Answer: A

Explanation: The token endpoint exchanges credentials for the user's token. The form posts the username and password, and on success stores the returned token for the requests that follow. Credentials never go in a URL.

### Full Stack Development using Python - MCQ - 9.2.19

Difficulty: Medium

Topic: Who is signed in

Where should the signed-in user be kept, given that the navigation bar, review form and several pages need it?

A. In each component separately

B. In `App`

C. In the review form only

D. In the URL of every page

Answer: B

Explanation: State used by many components belongs in their common ancestor, here App. It checks for a stored token on start, asks the API who it belongs to, and passes the user down as props to the components that need it.

### Full Stack Development using Python - MCQ - 9.2.20

Difficulty: Medium

Topic: Refreshing while signed in

A reader signs in, then refreshes the page. Why is she still signed in without typing her password?

A. The token is part of the URL

B. The browser remembers the password

C. Django keeps a session for React

D. `localStorage` keeps the token

Answer: D

Explanation: Values in localStorage persist until removed, even across refreshes. On start, App finds the stored token and uses it to ask the API who is signed in, so no password is typed again.

### Full Stack Development using Python - MCQ - 9.2.21

Difficulty: Easy

Topic: Optional chaining

What does `err.response?.status` give when the server never replied?

A. An error is thrown

B. `404`

C. `0`

D. `undefined`

Answer: D

Explanation: Optional chaining stops at a missing value. When err.response does not exist, the expression is undefined instead of raising an error, so the code can handle a missing reply calmly.

### Full Stack Development using Python - MCQ - 9.2.22

Difficulty: Hard

Topic: Hiding versus protecting

The React app hides "Edit" buttons on other readers' reviews. Does that stop Ravi from editing Meera's review?

A. No; only API permissions can

B. Yes; React blocks such requests

C. Yes; hidden buttons cannot be pressed

D. No; but CORS will stop him

Answer: A

Explanation: Anyone can send requests to the API directly with curl or Postman. Hiding buttons makes the interface clearer, but the rule must be enforced by the API's permissions, which return 401 or 403 regardless of the front end.

### Full Stack Development using Python - MCQ - 9.2.23

Difficulty: Easy

Topic: BrowserRouter

Where is `BrowserRouter` usually placed?

A. Around each `Link` separately

B. Inside each page component

C. Around the whole app

D. In Django's `urls.py`

Answer: C

Explanation: Wrapping the whole app in BrowserRouter lets every component use routing, and keeps the URL and the displayed component in step with the browser's history, so Back and Forward work as users expect.

### Full Stack Development using Python - MCQ - 9.2.24

Difficulty: Medium

Topic: Catch-all routes

Which route shows a "page not found" component for unknown addresses?

A. `<Route element={<NotFound />} />`

B. `<Route path="*" element={<NotFound />} />`

C. `<Route path="404" element={<NotFound />} />`

D. `<Route path="/" element={<NotFound />} />`

Answer: B

Explanation: The path * matches any address that no other route matched, which makes it the natural home for a not-found page. It is usually listed last for readability, after every specific route.

### Full Stack Development using Python - MCQ - 9.2.25

Difficulty: Medium

Topic: useNavigate

After creating a book, the form should open the new book's page. Which code does that?

A. `useParams(book.id)`

B. `window.location.reload()`

C. `<Link to="/books" />` in the handler

D. `navigate("/books/" + book.id)`

Answer: D

Explanation: useNavigate returns a function for navigating from code, which is what a handler does after a successful submit. Passing the path moves to the new page without reloading the app.

### Full Stack Development using Python - MCQ - 9.2.26

Difficulty: Hard

Topic: Protected routes

A `RequireAuth` wrapper renders `<Navigate to="/login" replace />` when no user is signed in. Why use `replace`?

A. It makes the login page load faster

B. It blocks the API request

C. It deletes the token from storage

D. Back skips the protected page

Answer: D

Explanation: replace swaps the current history entry instead of adding one, so pressing Back from the login page does not bounce the user straight back to the protected address and into another redirect.

### Full Stack Development using Python - MCQ - 9.2.27

Difficulty: Hard

Topic: Refresh on a static host

A deployed React app works until a user refreshes `/books/3`, which shows the host's 404 page. What is missing?

A. A `key` on the book list

B. A route for `/books/3` in Django

C. A rewrite to `index.html`

D. A larger `dist` folder

Answer: C

Explanation: A refresh asks the server for /books/3, a file that does not exist. The static host must answer every unknown path with index.html, so React Router can load and handle the URL. Vite's development server does this automatically.

### Full Stack Development using Python - MCQ - 9.2.28

Difficulty: Medium

Topic: Reading status codes in DevTools

In the Network tab, a review request shows `401`. What should be checked first?

A. The response's CSS

B. The `key` props in the list

C. The `Authorization` header

D. The database migrations

Answer: C

Explanation: 401 means the server received no valid credentials. Checking whether the request carried Authorization: Token ..., and whether the stored token is correct, usually finds the cause.

### Full Stack Development using Python - MCQ - 9.2.29

Difficulty: Easy

Topic: .gitignore

Which file belongs in a full-stack project's `.gitignore`?

A. `requirements.txt`

B. `package.json`

C. `.env`

D. `.gitignore`

Answer: C

Explanation: .env holds secrets such as SECRET_KEY, and a secret committed once stays in the repository's history. requirements.txt, package.json and .gitignore itself are committed so the whole team shares them.

### Full Stack Development using Python - MCQ - 9.2.30

Difficulty: Hard

Topic: Stale responses

A user clicks "lunch" and then quickly "snacks". The slow lunch response arrives last and replaces the snacks list. What prevents this?

A. Removing the dependency array

B. An `ignore` flag in clean-up

C. Fetching both menus in one request

D. A larger Axios timeout

Answer: B

Explanation: When the category changes, React runs the previous effect's clean-up before starting the new one. Setting an ignore flag there tells the older request's callback to skip setting state, so only the latest response is shown.
