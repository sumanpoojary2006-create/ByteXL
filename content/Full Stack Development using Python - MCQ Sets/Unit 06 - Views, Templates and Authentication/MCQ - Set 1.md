# Unit 6: Views, Templates and Authentication - Set 1

### Full Stack Development using Python - MCQ - 6.1.1

Difficulty: Easy

Topic: The context

A template for the events page needs the total number of seats. Where should the total be computed?

A. In `settings.py`, as a constant for every page

B. In the template, with a database query

C. In the view, passed in the context

D. In the browser, with the page's HTML

Answer: C

Explanation: A template can see only what the view puts in the context; it cannot run queries on its own. The view computes the total, for example with a database sum, and passes it under a key that becomes a template variable.

### Full Stack Development using Python - MCQ - 6.1.2

Difficulty: Easy

Topic: GET versus POST data

A filter on the schedule page lets students pick a day, and the filtered page should be bookmarkable. How should the day be sent?

A. As a query parameter

B. In a `POST` body read from `request.POST`

C. In a cookie set by the template

D. As a hidden field inside `{% csrf_token %}`

Answer: A

Explanation: Query parameters appear in the address bar and can be bookmarked, which suits filtering, searching and sorting. POST data travels in the request body and is meant for creating or changing data.

### Full Stack Development using Python - MCQ - 6.1.3

Difficulty: Medium

Topic: Post/Redirect/Get

A suggestion view saves a valid `POST` and then calls `render()` to show the page again. Students report duplicate suggestions. What is the cause?

A. Templates cannot show a page after a save

B. The CSRF token makes each request run twice

C. `render()` saves the form a second time

D. Refreshing resends the last `POST`

Answer: D

Explanation: When a view renders directly after saving, the browser's last request is the POST, so pressing refresh submits it again. Redirecting after a successful POST makes the last request a harmless GET, which is the Post/Redirect/Get pattern.

### Full Stack Development using Python - MCQ - 6.1.4

Difficulty: Medium

Topic: CSRF tokens

A developer writes a new `<form method="post">` and forgets `{% csrf_token %}`. What happens when it is submitted from a browser?

A. 403 Forbidden before the view runs

B. The view runs but `request.POST` is empty

C. The form saves, with a warning in the log

D. A 404, as the URL cannot be found

Answer: A

Explanation: Django requires every POST to carry the secret CSRF token that only the site's own pages contain. Without it, the request is refused with 403 Forbidden before the view ever runs, and nothing is saved.

### Full Stack Development using Python - MCQ - 6.1.5

Difficulty: Easy

Topic: get_object_or_404

An event detail view uses `get_object_or_404(Event, pk=event_id)`. What does a visitor see for `/events/99/` when event 99 does not exist?

A. A 500 server error

B. A 404 Not Found page

C. A redirect to the event list

D. An empty event page with status 200

Answer: B

Explanation: get_object_or_404 performs the lookup and turns the missing-object case into a proper 404 response, instead of letting the DoesNotExist exception become a server error. The visitor sees a normal not-found page.

### Full Stack Development using Python - MCQ - 6.1.6

Difficulty: Medium

Topic: Thin views

Two views both need to compute "seats remaining" for an event. Where should that calculation live?

A. In one shared function

B. In the URL pattern for the event

C. In each template, using filters

D. Copied into each view

Answer: A

Explanation: Business rules such as seats remaining belong in a model method or a separate function, where they can be reused and tested. A useful test is that a calculation needed by two views should not live inside either of them.

### Full Stack Development using Python - MCQ - 6.1.7

Difficulty: Medium

Topic: Dot lookups and methods

In a template, `{{ event.venue.upper }}` prints `SEMINAR HALL`. What did the template do?

A. Looked up an `upper` key in the venue

B. Applied an `upper` filter to the venue

C. Raised an error, as calls need parentheses

D. Called the string's `upper` method

Answer: D

Explanation: The dot tries a dictionary key, then an attribute or method, then a list index. upper is a string method, so the template called it automatically, without parentheses or arguments.

### Full Stack Development using Python - MCQ - 6.1.8

Difficulty: Medium

Topic: forloop

```django
{% for s in sponsors %}{{ s }}{% if not forloop.last %}, {% endif %}{% endfor %}
```

What does this print for three sponsors A, B and C?

A. `, A, B, C`

B. `A, B, C`

C. `ABC`

D. `A, B, C, `

Answer: B

Explanation: forloop.last is true only on the final pass, so the comma and space are added after every sponsor except the last one. This puts separators between items without a trailing comma.

### Full Stack Development using Python - MCQ - 6.1.9

Difficulty: Hard

Topic: Template inheritance

A child template begins with `{% extends "base.html" %}` and has a `<p>` paragraph outside any `{% block %}` tag. What happens to that paragraph?

A. It is placed at the top of the page

B. It raises a template syntax error

C. It is ignored

D. It replaces the base's `content` block

Answer: C

Explanation: A child template only supplies its versions of the blocks the base defines. Anything outside blocks in a child is ignored, because the final page is the base layout with its blocks replaced.

### Full Stack Development using Python - MCQ - 6.1.10

Difficulty: Hard

Topic: block.super

`base.html` has `{% block title %}TechFest 2026{% endblock %}`. A child writes `{% block title %}Schedule | {{ block.super }}{% endblock %}`. What is the page title?

A. `Schedule |`

B. `Schedule | TechFest 2026`

C. `Schedule | block.super`

D. `TechFest 2026 | Schedule | TechFest 2026`

Answer: B

Explanation: {{ block.super }} inserts the parent's content of the same block. The child's title therefore starts with its own text and then adds the base's default, giving Schedule | TechFest 2026.

### Full Stack Development using Python - MCQ - 6.1.11

Difficulty: Medium

Topic: extends versus include

An event card appears on the home page, the schedule and the search results. Every page also shares one header and footer. Which pairing fits?

A. `include` for the card, `extends` for the layout

B. `include` for both, since `extends` cannot share a layout

C. Copy the card and the layout into every template

D. `extends` for the card, `include` for the layout

Answer: A

Explanation: Inheritance with extends shares the outer page skeleton, the header and footer. include inserts a small fragment in place with the current context, which suits a card repeated inside different pages.

### Full Stack Development using Python - MCQ - 6.1.12

Difficulty: Medium

Topic: static tag

Why use `{% static 'events/css/style.css' %}` instead of writing `/static/events/css/style.css` by hand?

A. It copies the file into the template

B. It compresses the file before sending it

C. It follows any change to `STATIC_URL`

D. Hand-written paths never load in browsers

Answer: C

Explanation: The static tag builds the address from STATIC_URL. When static files move, for example to a content delivery network in production, every tag updates automatically while hand-written paths keep pointing at the old location.

### Full Stack Development using Python - MCQ - 6.1.13

Difficulty: Hard

Topic: Static files in production

A site works locally, but after setting `DEBUG = False` every page appears unstyled and the stylesheet returns 404. What is the explanation?

A. The `{% static %}` tag works only in debug mode

B. Browsers block CSS from HTTPS sites

C. Django stops serving static files

D. The stylesheet was deleted by `DEBUG = False`

Answer: C

Explanation: runserver serves static files only while DEBUG is True. With DEBUG off, files must be gathered by collectstatic into STATIC_ROOT and served by something built for it, such as a web server or WhiteNoise.

### Full Stack Development using Python - MCQ - 6.1.14

Difficulty: Easy

Topic: Form validation and cleaned_data

A form has `rating = forms.IntegerField(min_value=1, max_value=5)`. After `is_valid()` returns `True` for the input `"5"`, what is `form.cleaned_data["rating"]`?

A. The string `"5"`

B. The float `5.0`

C. `None`

D. The integer `5`

Answer: D

Explanation: Form fields convert submitted text to proper Python types during validation. An IntegerField turns "5" into the integer 5, and cleaned_data holds the converted values, ready for arithmetic or saving.

### Full Stack Development using Python - MCQ - 6.1.15

Difficulty: Easy

Topic: Browser checks versus server checks

A form's number input has `min` and `max` attributes, so the browser blocks bad values. Why must the view still call `is_valid()`?

A. Requests can be sent without the page

B. `is_valid()` is needed to render the form

C. Browsers ignore `min` and `max`

D. The attributes work only on mobile

Answer: A

Explanation: Anyone can send a request directly, without using the page or its browser checks. Server-side validation with is_valid() is what actually guarantees the data the view accepts.

### Full Stack Development using Python - MCQ - 6.1.16

Difficulty: Hard

Topic: clean method

A registration form must check that the team size is allowed for the chosen event. Why does this rule go in `clean()` rather than `clean_team_size()`?

A. `clean()` runs before field conversion

B. `clean_team_size()` cannot raise errors

C. It needs two fields at once

D. Field methods may only tidy values

Answer: C

Explanation: A clean_<field> method validates one field on its own. A rule that compares the team size with the chosen event depends on two fields, so it belongs in clean(), which validates combinations and can attach the error to a field with add_error.

### Full Stack Development using Python - MCQ - 6.1.17

Difficulty: Hard

Topic: ModelForm fields

A `Registration` model later gains an `is_approved` field. Its `ModelForm` uses `fields = "__all__"`. What risk does this create?

A. The form stops validating every field

B. Self-approval by students

C. The new field is hidden from staff

D. Saving fails until a migration is undone

Answer: B

Explanation: With __all__, every model field appears in the form, including ones added afterwards. A student could tick is_approved and submit it. Listing the editable fields explicitly keeps new fields out of public forms.

### Full Stack Development using Python - MCQ - 6.1.18

Difficulty: Medium

Topic: authenticate and login

A custom login view calls `authenticate(request, username=u, password=p)`, gets a `User` back, and then redirects to the dashboard. The dashboard says the visitor is not logged in. What was missed?

A. Hashing the password before checking

B. Calling `logout(request)` first

C. Setting `user.is_active = True`

D. Calling `login(request, user)`

Answer: D

Explanation: authenticate only checks the credentials and returns the user; it does not log anyone in. login(request, user) records the user in the session and sends the session cookie, so following requests carry that identity.

### Full Stack Development using Python - MCQ - 6.1.19

Difficulty: Easy

Topic: login_required

An anonymous visitor opens a view decorated with `@login_required`. What happens?

A. The view runs with `request.user` as `None`

B. Redirect to `LOGIN_URL`, with `next` set

C. The visitor is logged in as a guest

D. A 403 error page is shown

Answer: B

Explanation: login_required lets logged-in users through and redirects everyone else to LOGIN_URL, adding the requested page as a next parameter so the visitor can be sent back after signing in.

### Full Stack Development using Python - MCQ - 6.1.20

Difficulty: Medium

Topic: UserCreationForm

A student signs up with username `sana` and password `sana12` in both boxes. What does `UserCreationForm` report?

A. One error: the passwords do not match

B. No errors; the passwords match

C. One error: the username is taken

D. Two validator errors

Answer: D

Explanation: The default password validators reject passwords that are too similar to the username and passwords shorter than 8 characters. sana12 breaks both rules, so both messages are shown and nothing is saved.
