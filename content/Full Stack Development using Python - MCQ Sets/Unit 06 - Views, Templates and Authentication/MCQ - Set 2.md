# Unit 6: Views, Templates and Authentication - Set 2

### Full Stack Development using Python - MCQ - 6.2.1

Difficulty: Easy

Topic: One view, two methods

In a function-based view, which expression tells a form submission apart from opening the page?

A. `request.method == "POST"`

B. `request.POST.get("method") == "POST"`

C. `request.GET == "POST"`

D. `request.path == "POST"`

Answer: A

Explanation: request.method holds the HTTP method of the incoming request. A submitted form usually arrives as POST and opening the page as GET, so the view branches on that value and does different work for each.

### Full Stack Development using Python - MCQ - 6.2.2

Difficulty: Medium

Topic: Untrusted query parameters

A view filters events with `if day in ("1", "2"):` before using `request.GET.get("day")`. A visitor requests `?day=9`. What happens?

A. A `ValueError` from the view

B. A 404 error page

C. An empty event list

D. The page shows every event

Answer: D

Explanation: The check accepts only the expected values, so 9 is ignored and the view falls back to showing everything. A view should never assume that query parameters are sensible, since anyone can edit the address bar.

### Full Stack Development using Python - MCQ - 6.2.3

Difficulty: Easy

Topic: Values from request.GET

A view reads `request.GET.get("page", "1")` for `/events/?page=3`. What type is the value?

A. `int`

B. `float`

C. `str`

D. `list`

Answer: C

Explanation: request.GET and request.POST hold strings only, because everything in a URL or form body arrives as text. The view must convert the value with int() and validate it before using it as a number.

### Full Stack Development using Python - MCQ - 6.2.4

Difficulty: Medium

Topic: Invalid POST

A suggestion is too short. The view does not save it and calls `render()` with an error message. What status code does the response have?

A. 404

B. 200

C. 302

D. 400

Answer: B

Explanation: render() returns status 200 by default. The page is shown again with the message so the student can correct the input; the redirect, with 302, is used only after a successful save.

### Full Stack Development using Python - MCQ - 6.2.5

Difficulty: Hard

Topic: Test client and CSRF

Django's test client sends a `POST` without a CSRF token, and the view saves it. A browser doing the same gets 403. Why the difference?

A. The test client skips the check

B. 403 is shown only when `DEBUG` is off

C. The view checks the token only for browsers

D. Browsers add an invalid token automatically

Answer: A

Explanation: The test client turns off CSRF checks by default to make testing simple, and can be told to enforce them. A real browser request has no such exemption, so a missing token is refused with 403.

### Full Stack Development using Python - MCQ - 6.2.6

Difficulty: Medium

Topic: Views and status codes

Which view outcome uses the right status code?

A. Status 500 when a form is invalid

B. Raising `Http404` for a missing event

C. Status 200 for a redirect after saving

D. `render()` with 200 after a failed login

Answer: B

Explanation: Http404 tells browsers and search engines that the requested thing does not exist. A failed form is shown again with 200, a redirect uses 302, and 500 means the server itself failed.

### Full Stack Development using Python - MCQ - 6.2.7

Difficulty: Easy

Topic: context processors

A base template shows `Signed in as {{ user.username }}`, but no view passes `user` in its context. Why does it work?

A. Django adds `user` to every context

B. Browsers send the username with every page

C. The template queries the `User` table

D. `username` is a global template variable

Answer: A

Explanation: Context processors add a few variables to every template context automatically, and the most useful is user, the current user. Every other value must be passed by the view in the dictionary given to render().

### Full Stack Development using Python - MCQ - 6.2.8

Difficulty: Easy

Topic: Missing variables

A template contains `{{ event.missing }}`, and `event` has no such attribute. What is shown?

A. `missing`

B. `None`

C. Nothing

D. An error page

Answer: C

Explanation: A variable that cannot be resolved renders as an empty string. This keeps pages working when optional data is absent, but it also hides typos in variable names, so misspellings are the first thing to check.

### Full Stack Development using Python - MCQ - 6.2.9

Difficulty: Medium

Topic: Template limits

A template needs `event.seats_left(for_date)`, a method that takes an argument. What is the right approach?

A. Write the method in the template

B. Compute it in the view

C. Use `{% with %}` to pass the argument

D. Call `{{ event.seats_left(for_date) }}`

Answer: B

Explanation: The template language cannot call a method with arguments, on purpose. When a page needs that kind of logic, the view computes the value and passes it in the context, where it can also be tested in Python.

### Full Stack Development using Python - MCQ - 6.2.10

Difficulty: Easy

Topic: Filters

`{{ sponsor_name|default:"To be announced" }}` is rendered with an empty string. What appears?

A. Nothing

B. `sponsor_name: To be announced`

C. `""`

D. `To be announced`

Answer: D

Explanation: The default filter supplies a fallback when the value is empty or false. An empty sponsor name is replaced by the given text, so the page never shows a blank gap. A non-empty name is shown unchanged.

### Full Stack Development using Python - MCQ - 6.2.11

Difficulty: Hard

Topic: date filter codes

A developer formats a date in a template with `{{ event.starts|date:"%d %b" }}` and gets unexpected output. Why?

A. Dates cannot be shown in templates

B. `%d` works only in the view

C. The filter accepts no argument

D. Its codes differ from strftime

Answer: D

Explanation: Django's date filter has its own format codes, such as j for the day and F for the month name, which are different from Python's strftime codes. %d and %b are not its codes, so they do not produce the day and month.

### Full Stack Development using Python - MCQ - 6.2.12

Difficulty: Medium

Topic: Template DIRS

A project-wide `templates/base.html` cannot be found by `{% extends "base.html" %}`. App templates load fine. What setting is needed?

A. `INSTALLED_APPS += ["templates"]`

B. `STATIC_URL = "templates/"`

C. `"DIRS": [BASE_DIR / "templates"]`

D. `"APP_DIRS": True` together with `"DIRS": []`

Answer: C

Explanation: Django searches app templates folders through APP_DIRS, but a top-level templates folder is searched only when it is listed in the DIRS entry of the TEMPLATES setting, which is empty in a new project.

### Full Stack Development using Python - MCQ - 6.2.13

Difficulty: Hard

Topic: extends placement

A child template begins with `{% load static %}` on the first line and `{% extends "base.html" %}` on the second. What happens?

A. A template error

B. The base layout is ignored silently

C. It works; tag order does not matter

D. The static tag stops working

Answer: A

Explanation: {% extends %} must be the first tag in a child template, because the whole file is interpreted as a set of blocks for the base. A {% load %} tag can follow it on the next line.

### Full Stack Development using Python - MCQ - 6.2.14

Difficulty: Medium

Topic: Static file namespacing

Two apps each store `static/style.css`. Which page gets the wrong stylesheet, and how is it avoided?

A. Neither; each app is searched separately

B. Neither; Django renames clashing files

C. Both; static files cannot share a name

D. One of them; add an app-named subfolder

Answer: D

Explanation: Django gathers the static folders of all apps into one combined namespace, so two files at the same relative path collide and only one is used. Placing each app's files under a subfolder named after the app keeps the paths distinct.

### Full Stack Development using Python - MCQ - 6.2.15

Difficulty: Easy

Topic: STATICFILES_DIRS

A site-wide `static/favicon.ico` sits in a top-level folder outside every app. What makes Django find it?

A. Adding `{% load static %}` to `base.html`

B. Listing the folder in `STATICFILES_DIRS`

C. Setting `STATIC_URL` to that folder's path

D. Running `migrate`

Answer: B

Explanation: Django searches the static folders of apps automatically, but folders outside apps only when they are listed in STATICFILES_DIRS. findstatic can confirm where a file is found.

### Full Stack Development using Python - MCQ - 6.2.16

Difficulty: Medium

Topic: collectstatic

What does `python manage.py collectstatic` do?

A. Uploads user photos to the server

B. Gathers them into `STATIC_ROOT`

C. Compiles templates into static HTML

D. Deletes static files no longer in use

Answer: B

Explanation: collectstatic gathers every static file from every app, including Django's admin, and from STATICFILES_DIRS into the single folder named by STATIC_ROOT, ready for a production server to serve.

### Full Stack Development using Python - MCQ - 6.2.17

Difficulty: Hard

Topic: Static versus media

Product photos uploaded through the admin are stored by an `ImageField`. Which statement is true?

A. They are media files, not committed to Git

B. They live in `STATICFILES_DIRS`

C. They are static files served by `{% static %}`

D. They are copied by `collectstatic`

Answer: A

Explanation: Files created by users while the site runs are media files, configured with MEDIA_URL and MEDIA_ROOT and kept out of version control. Templates reach them through the field's url, such as {{ product.image.url }}.

### Full Stack Development using Python - MCQ - 6.2.18

Difficulty: Easy

Topic: Bound and unbound forms

A form is created with `RegistrationForm()` for a `GET` request. What does `{{ form }}` render?

A. Inputs filled with the last user's data

B. Nothing until `is_valid()` is called

C. Only the error messages

D. Empty inputs with their labels

Answer: D

Explanation: A form created without data is unbound. Rendering it produces each field's label and an empty input, ready for the user to fill in. Nothing is validated until data is submitted.

### Full Stack Development using Python - MCQ - 6.2.19

Difficulty: Medium

Topic: Redisplaying with errors

A form fails validation on the email field only. The view re-renders the bound form. What does the student see?

A. Only the email field, now empty

B. Empty inputs and an error at the top

C. Their input, plus the email error

D. The confirmation page with a warning

Answer: C

Explanation: A bound form remembers the submitted data. When it is rendered again, each input keeps the value the student typed, and the failing field shows its message, so only the email needs correcting.

### Full Stack Development using Python - MCQ - 6.2.20

Difficulty: Hard

Topic: clean_<field> return value

```python
def clean_roll_no(self):
    roll = self.cleaned_data["roll_no"].upper()
    if not roll.startswith("22"):
        raise forms.ValidationError("Use your college roll number.")
```

Valid roll numbers are saved as `None`. Why?

A. `upper()` returns `None`

B. `cleaned_data` is read-only

C. The method must return the value

D. `ValidationError` is raised for every input

Answer: C

Explanation: A clean_<field> method's return value becomes the field's cleaned value. Without a return statement the method returns None, which replaces the roll number. Ending with return roll keeps the normalised value.

### Full Stack Development using Python - MCQ - 6.2.21

Difficulty: Medium

Topic: cleaned_data in clean()

In `clean()`, the code uses `self.cleaned_data.get("event")` instead of `self.cleaned_data["event"]`. Why?

A. Square brackets are not allowed on forms

B. `get()` runs the field's validators

C. `get()` saves the value to the database

D. A field that failed may be missing

Answer: D

Explanation: A field that already failed its own validation is left out of cleaned_data. Using get() lets clean() run safely without raising KeyError when that happens, and avoids repeating an error already reported.

### Full Stack Development using Python - MCQ - 6.2.22

Difficulty: Easy

Topic: ModelForm from a model

A `ModelForm` for `Registration` lists `fields = ["name", "email", "event"]`, where `event` is a `ForeignKey`. What input does `event` get?

A. A text box for the event title

B. A drop-down of saved events

C. A checkbox for each event field

D. A number box for the event ID

Answer: B

Explanation: A ModelForm builds its fields from the model. A ForeignKey becomes a drop-down filled from the database, labelled with each event's __str__ and using primary keys as the values.

### Full Stack Development using Python - MCQ - 6.2.23

Difficulty: Hard

Topic: Unique constraints in ModelForm

The model allows one registration per roll number per event. A student submits the same roll number and event twice through a `ModelForm`. What happens on the second submission?

A. A second row is saved anyway

B. A database crash with status 500

C. A form-wide error

D. The first registration is replaced

Answer: C

Explanation: A ModelForm checks the model's unique constraints against the database during validation. The duplicate is reported as an error that belongs to no single field, shown with form.non_field_errors, instead of reaching the database.

### Full Stack Development using Python - MCQ - 6.2.24

Difficulty: Medium

Topic: Password hashing

Why must a password be set with `create_user` or `set_password`, never with `user.password = "..."`?

A. Passwords are stored in a cookie

B. Direct assignment stores plain text

C. `create_user` emails the password

D. Direct assignment raises a `TypeError`

Answer: B

Explanation: create_user and set_password store a one-way hash with a random salt. Assigning the attribute directly stores exactly the text given, readable by anyone with access to the database.

### Full Stack Development using Python - MCQ - 6.2.25

Difficulty: Medium

Topic: Login error messages

A login page shows "No such user" for an unknown username and "Wrong password" otherwise. What is the problem?

A. It makes logins slower

B. It reveals which usernames exist

C. Users cannot tell what went wrong

D. Django cannot tell the two cases apart

Answer: B

Explanation: authenticate returns None in both cases, and the page should show one message for both. Separate messages let an attacker discover which usernames are registered, which is the first step in guessing passwords.

### Full Stack Development using Python - MCQ - 6.2.26

Difficulty: Hard

Topic: Session cookies

After `login(request, user)`, what does the browser actually store?

A. A random session key

B. The username and password

C. The user's password hash

D. The user's ID in plain text

Answer: A

Explanation: login records the user in a server-side session and sends the browser a cookie holding only a random session key. On following requests, Django looks the key up to find the user. The password is never stored in the browser.

### Full Stack Development using Python - MCQ - 6.2.27

Difficulty: Hard

Topic: Logout method

A template has `<a href="{% url 'logout' %}">Sign out</a>`. Clicking it gives 405 Method Not Allowed. Why?

A. Logout must be a `POST`

B. Logout links need `{% static %}`

C. The user was not logged in

D. The URL name is misspelt

Answer: A

Explanation: Current Django versions accept logout only as a POST, so a plain link, which sends a GET, is refused. A small form with a CSRF token and a submit button is used instead, so other sites cannot log users out by embedding the URL.

### Full Stack Development using Python - MCQ - 6.2.28

Difficulty: Medium

Topic: Hiding links is not security

A template hides the "My loans" link from anonymous visitors with `{% if user.is_authenticated %}`. The view has no decorator. What is wrong?

A. Anyone can still open the URL directly

B. `is_authenticated` works only for staff

C. The link is hidden from logged-in users too

D. Templates cannot check the user

Answer: A

Explanation: Hiding a link changes only what the page shows. Anyone can type the address, so the view itself must be protected with @login_required and any permission checks it needs, so the check happens on the server.

### Full Stack Development using Python - MCQ - 6.2.29

Difficulty: Medium

Topic: Signing up and logging in

A sign-up view wants new students to land on their dashboard already signed in. Which code follows a valid `form.is_valid()`?

A. `authenticate(request)`, then `form.save()`

B. `form.save()`, then `render` the signup page

C. `login(request, form.save())`

D. `login(request, form)`, then `form.save()`

Answer: C

Explanation: form.save() creates the user and returns the new User object, which is exactly what login() needs to record in the session. The view then redirects to the dashboard, following the usual redirect after a successful POST.

### Full Stack Development using Python - MCQ - 6.2.30

Difficulty: Easy

Topic: Extending UserCreationForm

A portal must collect an email at sign-up as well as a username and password. What is the usual approach?

A. Store the email in a cookie

B. Ask for the email in the admin later

C. Write the password hashing by hand

D. Subclass the form

Answer: D

Explanation: UserCreationForm is a ModelForm, so a subclass can add email to Meta.fields and add validation for it, while keeping the built-in username and password checks. The sign-up template renders the new field automatically.
