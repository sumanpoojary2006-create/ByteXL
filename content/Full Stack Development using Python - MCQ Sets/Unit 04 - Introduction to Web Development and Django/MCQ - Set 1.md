# Unit 4: Introduction to Web Development and Django - Set 1

### Full Stack Development using Python - MCQ - 4.1.1

Difficulty: Easy

Topic: Client and server roles

A Django app calls a payment gateway's API to confirm a UPI payment, and then replies to the student's browser. During the call to the gateway, which role does the Django app play?

A. Client

B. Server

C. Neither; it only forwards the browser's request

D. Both client and server of the same request

Answer: A

Explanation: The roles depend on who asks and who answers. While the Django app sends the request to the gateway and waits for the answer, it is the client of the gateway's server, even though it acts as a server for the browser.

### Full Stack Development using Python - MCQ - 4.1.2

Difficulty: Medium

Topic: Pages do not update by themselves

A results page shows marks loaded at 10:00. New marks are published at 10:05, but the open page still shows the old ones until the student refreshes. Why?

A. The browser blocks pages from changing

B. HTTPS prevents the server from sending data

C. The server sends updates only every 10 minutes

D. A server answers only requests it receives

Answer: D

Explanation: HTTP always follows one request from the client and one response from the server, and a server never sends anything that was not asked for. The page changes only when something sends a new request, such as the student refreshing.

### Full Stack Development using Python - MCQ - 4.1.3

Difficulty: Medium

Topic: Safe methods

A hostel portal implements "delete this complaint" as a link, `GET /complaints/42/delete/`. Complaints start vanishing without anyone clicking. What is the most likely cause?

A. HTTPS deleted the complaint in transit

B. The server rejected the link with 405

C. A crawler or cache ran the `GET`

D. `GET` requests cannot carry an ID

Answer: C

Explanation: Browsers, search engines and caches all assume a GET is safe to repeat, so they prefetch links and retry requests freely. A GET that changes data can therefore be triggered without any user action. Deletions belong in POST or DELETE requests.

### Full Stack Development using Python - MCQ - 4.1.4

Difficulty: Medium

Topic: Parts of a URL

For `https://fest.example.edu/events/coding/?day=2#schedule`, which part does the browser never send to the server?

A. `#schedule`

B. `?day=2`

C. `/events/coding/`

D. `fest.example.edu`

Answer: A

Explanation: The fragment, the part after #, marks a position within the page and is handled entirely by the browser. The host decides which server to contact, and the path and query string are sent in the request.

### Full Stack Development using Python - MCQ - 4.1.5

Difficulty: Easy

Topic: 4xx versus 5xx

A request to an API returns `500 Internal Server Error`. Where should the developer look first?

A. The user's login details

B. The URL typed in the browser

C. The browser's saved cookies

D. The server's code and logs

Answer: D

Explanation: Status codes in the 5xx range mean the server itself failed, typically because its code crashed. The server's logs and code show the cause. A 4xx code would point at the request instead.

### Full Stack Development using Python - MCQ - 4.1.6

Difficulty: Medium

Topic: Redirects

`curl -i http://127.0.0.1:8000/books` prints `HTTP/1.1 301 Moved Permanently` and `Location: /books/`. What does a browser do with this response?

A. Shows an error page for `/books`

B. Retries `/books` until it works

C. Requests `/books/` automatically

D. Shows a blank page with status 301

Answer: C

Explanation: A 3xx status is a redirect, and the Location header says where to go instead. Browsers follow it automatically by sending a new request to /books/, which is why users who leave off the trailing slash still arrive.

### Full Stack Development using Python - MCQ - 4.1.7

Difficulty: Hard

Topic: Statelessness and cookies

HTTP is stateless, yet a student stays logged in across many page requests. Which mechanism makes this work?

A. HTTPS keeps one connection open for the session

B. The browser resends the password with each page

C. The server remembers the student's IP address

D. A session ID cookie sent back on every request

Answer: D

Explanation: After login, the server's response includes a Set-Cookie header with a random session identifier. The browser stores it and includes it automatically on every following request, and the server looks it up to find which user is asking.

### Full Stack Development using Python - MCQ - 4.1.8

Difficulty: Easy

Topic: MVT responsibilities

In a Django fest site, the organisers want events shown as a table instead of a bulleted list. Which file needs to change?

A. The template

B. `settings.py`

C. The URLconf

D. The model

Answer: A

Explanation: The template is the HTML with placeholders and is responsible only for presentation. Changing how the events look means editing the template; the model, which describes the data, and the view, which fetches it, stay as they are.

### Full Stack Development using Python - MCQ - 4.1.9

Difficulty: Medium

Topic: MVT and MVC names

A developer coming from an MVC framework asks where the "controller" code lives in Django. Which answer is correct?

A. In the view, which handles each request

B. In the template, which shows the page

C. In the model, which stores the data

D. Django has no request-handling layer of its own

Answer: A

Explanation: The logic that handles a request is called the controller in MVC and the view in Django. What MVC calls the view, the part the user sees, Django calls the template. The model means the same in both.

### Full Stack Development using Python - MCQ - 4.1.10

Difficulty: Medium

Topic: startproject

A student runs `django-admin startproject library` (without a full stop) inside an empty folder `library-site`. Where does `settings.py` end up?

A. `library-site/library/settings.py`

B. `library-site/library/library/settings.py`

C. `library-site/settings.py`

D. `library-site/library-site/library/settings.py`

Answer: B

Explanation: Without the full stop, Django creates an extra outer folder named library to hold manage.py and the project package, which is also named library. That adds one level of folders, so settings.py sits two library folders deep.

### Full Stack Development using Python - MCQ - 4.1.11

Difficulty: Hard

Topic: INSTALLED_APPS

A student runs `python manage.py startapp catalogue`, writes a template at `catalogue/templates/catalogue/home.html`, and renders it from a view. The page fails with `TemplateDoesNotExist`. The file path is correct. What was missed?

A. Running `migrate` before creating templates

B. Restarting the computer

C. Creating `catalogue/urls.py` first

D. Adding `"catalogue"` to `INSTALLED_APPS`

Answer: D

Explanation: Creating an app does not make the project aware of it. Django searches the templates folders only of apps listed in INSTALLED_APPS, so until catalogue is added there, its templates folder is never searched.

### Full Stack Development using Python - MCQ - 4.1.12

Difficulty: Medium

Topic: DEBUG and secrets

Before deploying, a team lead lists settings to change. Which pair is correct?

A. Share `SECRET_KEY` so servers can match

B. `DEBUG = False`; guard `SECRET_KEY`

C. Leave `ALLOWED_HOSTS` empty for every domain

D. `DEBUG = True`, so users see helpful errors

Answer: B

Explanation: DEBUG = True shows detailed error pages with code and variable values, which is a security risk on a live site, so it must be False. SECRET_KEY signs cookies and tokens, and anyone who has it can forge login sessions.

### Full Stack Development using Python - MCQ - 4.1.13

Difficulty: Easy

Topic: Passing a view to path()

Which `urlpatterns` entry correctly routes `/books/` to the `book_list` view?

A. `path("books/", views.book_list)`

B. `path("books/", views.book_list())`

C. `path("/books/", "book_list")`

D. `path(views.book_list, "books/")`

Answer: A

Explanation: path() takes the URL path without a leading slash and the view function itself. The function is passed without parentheses, because Django calls it afterwards for each matching request instead of calling it once now.

### Full Stack Development using Python - MCQ - 4.1.14

Difficulty: Hard

Topic: Pattern order

```python
urlpatterns = [
    path("books/<str:slug>/", views.book_by_slug),
    path("books/new/", views.new_book),
]
```

A request arrives for `/books/new/`. Which view runs?

A. Both views, in the order listed

B. Neither; the clash raises an error

C. `book_by_slug`, with `slug="new"`

D. `new_book`, as the exact match wins

Answer: C

Explanation: Django tries the patterns from top to bottom and stops at the first match. The str converter accepts any text without a slash, including new, so the first pattern matches and new_book is never reached. More specific patterns belong above general ones.

### Full Stack Development using Python - MCQ - 4.1.15

Difficulty: Easy

Topic: Path converters

With `path("books/<int:book_id>/", views.book_detail)`, what happens for a request to `/books/two/`?

A. The view runs with `book_id` set to `"two"`

B. 404, as no pattern matches

C. A `ValueError` is shown in the browser

D. The view runs with `book_id` set to `2`

Answer: B

Explanation: The int converter matches only digits. two is not digits, so the pattern does not match, the request never reaches the view, and with no other pattern matching Django responds with 404 Not Found.

### Full Stack Development using Python - MCQ - 4.1.16

Difficulty: Medium

Topic: Query strings

A search page is requested as `/search/?q=narayan`. Which line in the view reads the search term safely, even when `q` is missing?

A. `request.GET["q"]`

B. A `<str:q>` converter in `path()`

C. `request.path["q"]`

D. `request.GET.get("q", "")`

Answer: D

Explanation: Values after the question mark are not part of the path, so path() patterns never see them. The view reads them from request.GET, and .get() with a default returns an empty string when the parameter is absent instead of raising an error.

### Full Stack Development using Python - MCQ - 4.1.17

Difficulty: Hard

Topic: include()

The project URLconf has `path("books/", include("catalogue.urls"))`, and `catalogue/urls.py` has `path("<int:book_id>/", views.book_detail)`. The library now wants the section at `/catalogue/` instead of `/books/`. What changes?

A. Both files, to keep them in sync

B. One line in the project `urls.py`

C. Every pattern in `catalogue/urls.py`

D. Every view function in the app

Answer: B

Explanation: include() strips the matched prefix and hands the rest of the path to the app's URLconf, so the app's patterns never mention books/. Changing the prefix in the project's urls.py moves the whole section, and the app is untouched.

### Full Stack Development using Python - MCQ - 4.1.18

Difficulty: Hard

Topic: Template namespacing

Two apps each have `templates/home.html` directly inside their `templates` folder. A view in the second app renders `"home.html"` but shows the first app's page. Why?

A. The browser cached the first page

B. The first app's file was found first

C. The second app's template has a syntax error

D. Only one app may have a `templates` folder

Answer: B

Explanation: Django searches the templates folders of all apps together, in INSTALLED_APPS order, and uses the first file with the requested name. Putting each app's templates in a subfolder named after the app, such as reviews/home.html, removes the clash.

### Full Stack Development using Python - MCQ - 4.1.19

Difficulty: Medium

Topic: Missing template variables

A template contains `{{ book.titel }}` by mistake. What does the rendered page show at that spot?

A. The text `book.titel`

B. A `TemplateSyntaxError` page

C. An empty string

D. The value of `book.title` instead

Answer: C

Explanation: A template variable that does not exist produces an empty string instead of an error, so pages keep rendering when optional data is missing. The cost is that a typo fails silently, which is why misspelt variables are the first thing to check when something is missing.

### Full Stack Development using Python - MCQ - 4.1.20

Difficulty: Easy

Topic: Automatic escaping

A user posts the review `Nice <script>alert(1)</script>`, and a template displays it with `{{ review }}`. What does the browser do?

A. Removes the review from the page

B. Fails to render the template

C. Shows the script tag as plain text

D. Runs the script in every visitor's browser on load

Answer: C

Explanation: Django escapes template variables automatically, turning characters such as < and > into harmless codes. The browser therefore displays the tag as text instead of running it, which protects other visitors from cross-site scripting.
