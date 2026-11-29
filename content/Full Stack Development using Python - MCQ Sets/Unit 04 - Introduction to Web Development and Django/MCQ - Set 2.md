# Unit 4: Introduction to Web Development and Django - Set 2

### Full Stack Development using Python - MCQ - 4.2.1

Difficulty: Easy

Topic: Request line

A request begins with `GET /index.html HTTP/1.1`. What does `/index.html` identify?

A. The server's host name

B. The format the client accepts

C. The resource being requested

D. The action the client wants

Answer: C

Explanation: The request line holds the method, the path and the protocol version. GET is the method, the action wanted; /index.html is the path, which resource on the server is wanted.

### Full Stack Development using Python - MCQ - 4.2.2

Difficulty: Medium

Topic: Host header

Why does every HTTP/1.1 request include a `Host` header, even though the client already connected to a particular machine?

A. It tells the server the client's location

B. It sets the language of the page

C. It carries the user's login session

D. One machine can serve several websites

Answer: D

Explanation: Host names the server being asked. A single machine can host many websites, so this header tells it which site the request is for. Without it, the machine could not tell which of its sites should answer.

### Full Stack Development using Python - MCQ - 4.2.3

Difficulty: Medium

Topic: Response headers

A response has the status line `HTTP/1.1 200 OK` and the header `Content-Type: application/json`. What does the header tell the client?

A. The server was written in JavaScript

B. The response has no body

C. The request was sent as JSON

D. The body is JSON, not an HTML page

Answer: D

Explanation: Content-Type describes the body of the message it appears in. application/json tells the client to treat the body as JSON data, while text/html would tell a browser to draw it as a web page.

### Full Stack Development using Python - MCQ - 4.2.4

Difficulty: Easy

Topic: Several requests per page

An HTML page links to one stylesheet and three images. How many requests does the browser usually make to show it fully?

A. 2

B. 4

C. 1

D. 5

Answer: D

Explanation: The browser first requests the HTML page. After parsing it, it sends a separate request for each resource it refers to, here one stylesheet and three images, making five requests in total.

### Full Stack Development using Python - MCQ - 4.2.5

Difficulty: Easy

Topic: Choosing a method

Which action should use `POST` rather than `GET`?

A. Placing a canteen order

B. Searching the menu for "dosa"

C. Viewing page 2 of today's orders

D. Opening the menu page

Answer: A

Explanation: GET is for fetching without changing anything, so viewing, searching and paging all use it. Placing an order creates something on the server, which is the job of POST. Repeating a POST could place a second order, which is exactly why it is kept apart from safe GET requests.

### Full Stack Development using Python - MCQ - 4.2.6

Difficulty: Hard

Topic: Query string values

```python
from urllib.parse import parse_qs
print(parse_qs("day=2&sort=time"))
```

What is printed?

A. `{'day': 2, 'sort': 'time', 'raw': 'day=2'}`

B. `{'day': '2', 'sort': 'time'}`

C. `{'day': ['2'], 'sort': ['time']}`

D. `[('day', '2'), ('sort', 'time')]`

Answer: C

Explanation: Query string values come back as lists of strings, because the same name can appear more than once in a URL. Nothing is converted to a number; 2 stays the text '2', and the code must convert it itself when it needs an integer.

### Full Stack Development using Python - MCQ - 4.2.7

Difficulty: Medium

Topic: Default ports

Why do addresses like `https://results.example.edu/` usually not show a port number?

A. HTTPS does not use ports

B. 443 is implied for HTTPS

C. Ports are sent only for `POST`

D. The port is always 8000

Answer: B

Explanation: The port is the door on the server that the client connects to. 443 is the default for HTTPS and 80 for HTTP, so they are left out of URLs. A development server on another port, such as 8000, must be written in the address.

### Full Stack Development using Python - MCQ - 4.2.8

Difficulty: Hard

Topic: Reading status codes

A Python file server answers `501` to a `POST /index.html`, and Django answers `405` to a `POST` on a view that accepts only `GET`. What does the difference in the first digit mean?

A. 501 is a success, and 405 a redirect

B. 5xx: server; 4xx: request

C. Both mean the request was malformed

D. Both mean the server crashed

Answer: B

Explanation: A 5xx code means the server failed or does not support something; 501 Not Implemented says the file server does not support POST at all. A 4xx code means the client asked for something wrong; 405 Method Not Allowed says this view does not accept that method.

### Full Stack Development using Python - MCQ - 4.2.9

Difficulty: Easy

Topic: Localhost

The Django development server runs at `http://127.0.0.1:8000/`. What does `127.0.0.1` refer to?

A. The nearest DNS server

B. Django's official website

C. The college's web server

D. This computer

Answer: D

Explanation: 127.0.0.1, also called localhost, is the special address that always means the computer the request is made from. The development server is therefore reachable only on the developer's own machine, at port 8000.

### Full Stack Development using Python - MCQ - 4.2.10

Difficulty: Medium

Topic: What a framework provides

What does Django hand to a view for each incoming request?

A. A request object

B. A copy of the HTML page to edit

C. The raw HTTP text as one string

D. An open connection to the browser

Answer: A

Explanation: Django reads the incoming HTTP request and gives the view an object holding the method, path, query parameters, headers, cookies and submitted data. The view returns a response object, which Django turns back into HTTP text.

### Full Stack Development using Python - MCQ - 4.2.11

Difficulty: Easy

Topic: Batteries included

A team must build a site with user accounts, forms and a back-office screen for staff. Which built-in Django feature gives the staff screen without writing it?

A. The template engine

B. The admin site

C. The development server

D. URL routing

Answer: B

Explanation: Django ships with an admin site, a complete back-office interface for managing data. Because it is built in, staff can view and edit records without the team writing those screens themselves.

### Full Stack Development using Python - MCQ - 4.2.12

Difficulty: Hard

Topic: Apps within a project

A fest website needs events, registrations and sponsors. How is this usually organised in Django?

A. Three separate projects sharing a database

B. One project with no apps at all

C. One app holding all three areas

D. One project with an app for each area

Answer: D

Explanation: A project is the whole website, and apps are its parts. Giving each area its own app keeps every part focused on one job that can be described in a sentence, and a well-built app can even be reused in another project.

### Full Stack Development using Python - MCQ - 4.2.13

Difficulty: Hard

Topic: Django versus smaller frameworks

A team must build a large conventional site with accounts, permissions, forms and a staff admin, and several developers will share the work. Why is Django a strong fit compared with Flask?

A. It includes these parts in one fixed structure

B. It runs faster for every kind of request

C. It is the only Python framework that can serve HTML pages

D. It needs no database for user accounts

Answer: A

Explanation: Django comes with authentication, forms, an admin site and an ORM that are designed together, plus a fixed project structure. A team that knows Django can build such a site quickly and find its way around each other's code. Flask leaves those choices to the team.

### Full Stack Development using Python - MCQ - 4.2.14

Difficulty: Easy

Topic: Project names

Which project name will `django-admin startproject` accept?

A. `campus-library`

B. `campus_library`

C. `2026campus_lib`

D. `campus library`

Answer: B

Explanation: The project name becomes a Python package, so it must be a valid Python identifier: letters, digits and underscores, not starting with a digit. Hyphens and spaces make the name impossible to import.

### Full Stack Development using Python - MCQ - 4.2.15

Difficulty: Medium

Topic: Unapplied migrations warning

A new project's `runserver` output says `You have 18 unapplied migration(s)`. What does running `python manage.py migrate` do?

A. Moves the project to another folder

B. Deletes the default database file

C. Creates the built-in apps' tables

D. Upgrades Django to the newest version

Answer: C

Explanation: Django's own apps, such as auth, sessions and admin, need database tables. migrate applies their migrations, creating those tables and, with the default settings, the SQLite file db.sqlite3.

### Full Stack Development using Python - MCQ - 4.2.16

Difficulty: Easy

Topic: Port already in use

`python manage.py runserver` fails because port 8000 is busy with a forgotten server from another project. What is a quick fix?

A. `django-admin startproject 8080`

B. `python manage.py runserver 8080`

C. `python manage.py runserver --port=auto`

D. `python manage.py migrate 8080`

Answer: B

Explanation: runserver accepts a port number, so passing 8080 starts the development server on a free port. The site is then opened at http://127.0.0.1:8080/ instead, and both projects can run side by side on their own ports.

### Full Stack Development using Python - MCQ - 4.2.17

Difficulty: Medium

Topic: manage.py check

After a typo in `INSTALLED_APPS`, a student wants to find configuration problems without starting the server. Which command fits, and what does it report for `"catalog"` instead of `"catalogue"`?

A. `runserver`; a 404 page for `catalog`

B. `migrate`; a missing table called `catalog`

C. `check`; it passes, since typos are ignored

D. `check`; it cannot import `catalog`

Answer: D

Explanation: manage.py check looks for configuration problems without starting the server. Django tries to import every listed app, and no module named catalog exists, so the check fails with ModuleNotFoundError naming it.

### Full Stack Development using Python - MCQ - 4.2.18

Difficulty: Medium

Topic: A view's contract

Which function is a valid Django view?

A. `def home(): return HttpResponse("Hi")`

B. `def home(request): return "Hi"`

C. `def home(request): HttpResponse("Hi").render()`

D. `def home(request): return HttpResponse("Hi")`

Answer: D

Explanation: A view receives the request object as its first argument and must return an HttpResponse. A function with no request parameter cannot be called by Django, and returning None or a plain string does not give Django a response to send.

### Full Stack Development using Python - MCQ - 4.2.19

Difficulty: Medium

Topic: Debug 404 page

With `DEBUG = True`, a request to `/book/` returns 404, and the page lists `admin/` and `books/`. What does the list show?

A. Every pattern Django tried

B. Every view that raised an error

C. The templates Django searched

D. The pages the user visited

Answer: A

Explanation: While DEBUG is on, Django's 404 page lists every URL pattern it tried for the request. Comparing that list with the requested path, here /book/ against books/, is the quickest way to find a routing mistake.

### Full Stack Development using Python - MCQ - 4.2.20

Difficulty: Medium

Topic: APPEND_SLASH

`urlpatterns` contains `path("books/", views.book_list)`. A user types `/books` without the slash. What happens with Django's default settings?

A. A 500 error from the URLconf

B. The view runs with no redirect

C. A 301 redirect to `/books/`

D. A 404, as the paths differ

Answer: C

Explanation: APPEND_SLASH is on by default. When /books matches nothing but /books/ would, Django answers with a 301 redirect whose Location is the slashed path, and the browser follows it to the page.

### Full Stack Development using Python - MCQ - 4.2.21

Difficulty: Hard

Topic: Http404 inside a view

```python
path("books/<int:book_id>/", views.book_detail)
```

The view raises `Http404` when the ID is not in its data. Requests for `/books/9/` and `/books/two/` both return 404. What is different about them?

A. Only `/books/9/` reached the view

B. Neither reached the view

C. Only `/books/two/` reached the view

D. Both reached the view and raised

Answer: A

Explanation: 9 is made of digits, so the int converter matches and the view runs, raising Http404 because no book 9 exists. two is not digits, so the converter refuses it and the request never reaches any view; Django returns 404 because nothing matched.

### Full Stack Development using Python - MCQ - 4.2.22

Difficulty: Medium

Topic: Slug converter

Which path does `path("courses/<slug:name>/", views.course)` match?

A. `/courses/data.structures/`

B. `/courses/data-structures/`

C. `/courses/data/structures/`

D. `/courses/data structures/`

Answer: B

Explanation: The slug converter matches letters, digits, hyphens and underscores, so data-structures matches and is passed to the view as a string. A space or a slash is not allowed inside a slug, and an empty value does not match either.

### Full Stack Development using Python - MCQ - 4.2.23

Difficulty: Hard

Topic: Path segments versus query parameters

A library site shows one genre's books, sorted by a user's choice. Which URL design follows the usual convention?

A. `/books/?resource=genre&value=fiction&sort=title`

B. `/books/sort/title/genre/fiction/`

C. `/books/genre/fiction/?sort=title`

D. `/books/?genre=fiction/sort/title`

Answer: C

Explanation: Path segments identify the resource, here the fiction genre, while query parameters carry adjustable choices applied to it, such as the sort order. That keeps the identity in the route and the adjustable choices after the question mark.

### Full Stack Development using Python - MCQ - 4.2.24

Difficulty: Easy

Topic: JsonResponse

Which response sends `{"id": 1, "title": "Wings of Fire"}` to a React app with the content type `application/json`?

A. `JsonResponse({"id": 1, "title": "Wings of Fire"})`

B. `render(request, {"id": 1, "title": "Wings of Fire"})`

C. `HttpResponse({"id": 1, "title": "Wings of Fire"})`

D. `redirect({"id": 1, "title": "Wings of Fire"})`

Answer: A

Explanation: JsonResponse converts the dictionary to JSON text and sets the Content-Type header to application/json, so the client knows the body is data rather than an HTML page. A React app can then parse it straight into a JavaScript object.

### Full Stack Development using Python - MCQ - 4.2.25

Difficulty: Medium

Topic: render and context

```python
return render(request, "catalogue/book_list.html", {"books": BOOKS, "library_name": "Central Library"})
```

Inside the template, how is the library's name displayed?

A. `{{ library_name }}`

B. `{{ context.library_name }}`

C. `{{ render.library_name }}`

D. `{% library_name %}`

Answer: A

Explanation: Each key of the context dictionary becomes a variable in the template. Double curly braces output a variable's value, so {{ library_name }} displays Central Library. The context dictionary itself is never named inside the template.

### Full Stack Development using Python - MCQ - 4.2.26

Difficulty: Medium

Topic: Dot lookup

A template uses `{{ book.title }}`. The view later switches `book` from a dictionary to an object with a `title` attribute. What must change in the template?

A. Nothing

B. A filter must be added to read objects

C. `{{ book.title }}` becomes `{{ book.title() }}`

D. `{{ book["title"] }}` becomes `{{ book.title }}`

Answer: A

Explanation: The template dot tries a dictionary key, then an attribute, then a list index. The same {{ book.title }} therefore works for a dictionary and for an object, so swapping one for the other needs no template change.

### Full Stack Development using Python - MCQ - 4.2.27

Difficulty: Easy

Topic: for with empty

```django
{% for book in books %}
  <li>{{ book.title }}</li>
{% empty %}
  <li>No books yet.</li>
{% endfor %}
```

What is shown when `books` is an empty list?

A. An empty `<li>` element

B. A template error

C. `No books yet.`

D. Nothing at all

Answer: C

Explanation: The {% empty %} part of a for tag is shown when the list has no items. With an empty list the loop body never runs, so the single No books yet. item appears instead. This avoids a separate if check around the loop.

### Full Stack Development using Python - MCQ - 4.2.28

Difficulty: Medium

Topic: Filters

A template shows a book count as `{{ n }} book{{ n|pluralize }}`. What appears for `n` equal to 1 and to 3?

A. `1 book` and `3 book`

B. `1 book` and `3 books`

C. `1 books` and `3 book`

D. `1 books` and `3 books`

Answer: B

Explanation: The pluralize filter adds an s when the number is not 1. With 1 it adds nothing, giving 1 book; with 3 it adds the s, giving 3 books. This keeps the wording grammatical without an if tag in the template.

### Full Stack Development using Python - MCQ - 4.2.29

Difficulty: Hard

Topic: url tag

A template links to a book with `<a href="/books/{{ book.id }}/">`. The project then moves the catalogue from `books/` to `catalogue/`. Which link style would have kept working?

A. `{% url '/books/' book.id %}`

B. `{% url 'book_detail' book.id %}`

C. `<a href="/books/{{ book.id|default:1 }}/">`

D. `<a href="{{ book.url }}">`

Answer: B

Explanation: The url tag builds the address from a named URL pattern and its arguments when the page renders. When the patterns move, the generated links follow them automatically, while a hard-coded href keeps pointing at the old path.

### Full Stack Development using Python - MCQ - 4.2.30

Difficulty: Hard

Topic: Turning off escaping

A developer adds `|safe` to `{{ review }}` so that bold tags typed by users render as bold. What risk does this create?

A. The template can no longer use filters

B. Reviews longer than 500 characters fail

C. Script injection by users

D. Bold text stops working in every browser

Answer: C

Explanation: The safe filter switches off automatic escaping, so whatever a user typed is inserted as real HTML. A review containing a script tag would then run in other visitors' browsers, a cross-site scripting attack. safe belongs only on content that is fully trusted.
