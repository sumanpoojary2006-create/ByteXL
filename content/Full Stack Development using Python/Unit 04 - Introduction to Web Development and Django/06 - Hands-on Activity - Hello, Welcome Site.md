## The brief

The CSE department wants a landing page for its new student portal before any features are built, so that the domain shows something friendly instead of an error. The page must say "Hello, Welcome", name the department, and show today's date. It must be served by a proper Django project and app, using a template rather than HTML inside Python, so the portal team can build on it.

![The URL reaches a view that renders a template with the welcome message](images/u04-06-hello-site-flow.png)

> The URL reaches a view that renders a template with the welcome message

You will create the project from scratch, add one app, write one view and one template, and wire up the URLs. Plan for about ninety minutes.

## What you need before starting

| Requirement | How to check |
|---|---|
| Python 3.10 or later | `python --version` |
| An empty project folder, `welcome-site` | It contains nothing yet |

## Part 1: Project, app and environment

Inside `welcome-site`:

1. Create and activate a virtual environment named `.venv`.
2. Install Django and record it with `pip freeze > requirements.txt`.
3. Create a project named `portal` in the current folder, so that `manage.py` sits directly inside `welcome-site`.
4. Create an app named `pages` and register it in `INSTALLED_APPS`.
5. Set `TIME_ZONE` to `"Asia/Kolkata"` in `settings.py`.
6. Run `python manage.py migrate`.

Checkpoint: `python manage.py check` prints `System check identified no issues (0 silenced).`, and your folder layout is:

```text
welcome-site/
├── .venv/
├── db.sqlite3
├── manage.py
├── pages/
├── portal/
└── requirements.txt
```

## Part 2: The view and template

In `pages/views.py`, write a function-based view named `welcome` that renders the template `pages/welcome.html` with this context:

| Key | Value |
|---|---|
| `department` | The string `"Department of Computer Science and Engineering"` |
| `today` | Today's date, from `django.utils.timezone.localdate()` |

Create the template at `pages/templates/pages/welcome.html`. It must be a complete HTML document (`<!DOCTYPE html>`, `<html>`, `<head>`, `<body>`) containing:

- a `<title>` of `Welcome | Student Portal`;
- an `<h1>` with exactly the text `Hello, Welcome`;
- a paragraph with the department name, from the context;
- a paragraph reading `Today is ` followed by the date formatted with the `date` filter as weekday, day, month name and year, for example `Today is Monday, 23 November 2026`.

No HTML may be written inside `views.py`.

## Part 3: URLs

1. Create `pages/urls.py` with one pattern: the empty path `""` mapped to `welcome`, named `welcome`.
2. In `portal/urls.py`, include `pages.urls` at the site root (`""`), keeping the existing `admin/` pattern.

Checkpoints, with the development server running:

| Request | Expected |
|---|---|
| `http://127.0.0.1:8000/` | Status 200, the heading `Hello, Welcome`, the department name and today's date |
| `http://127.0.0.1:8000/hello/` | Status 404, and the debug page lists the patterns `admin/` and the empty pattern |
| View source of the home page | The date is inside the HTML; nothing is added by JavaScript |

You can check the status code from a terminal with `curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8000/`, or in the browser's developer tools under the Network tab.

## Part 4: Break it on purpose

Make each of these changes one at a time, observe what happens, write down the error name and the line of the error page that told you the cause, then undo the change.

1. Remove `"pages"` from `INSTALLED_APPS`.
2. Rename the template file to `welcom.html`.
3. In `pages/urls.py`, write `views.welcome()` (with parentheses) instead of `views.welcome`.
4. Change `{{ department }}` in the template to `{{ departmant }}`.

One of the four produces no error at all. Note which, and why.

## Build it in the Django editor

You can do this activity in the browser, with nothing to install. Part 1 (virtual environment, installing Django, `startproject`, `startapp`, `TIME_ZONE`, `migrate`) is already done in the editor below: the project is called `mysite` and the app `pages`. Start at Part 2 and write the view, the template and the URLs.

<!-- onecompiler-django: h04 -->
<iframe frameBorder="0" height="600" src="https://onecompiler.com/embed/django/45am3md53" title="Django project h04" allow="clipboard-read; clipboard-write" width="100%"></iframe>
<!-- /onecompiler-django: h04 -->

## What to submit

- The project folder as a zip file, without `.venv` and without `db.sqlite3`.
- `requirements.txt` inside it.
- `screenshot.png`: the home page in a browser, with the address bar visible.
- `break-it.md`: your notes from Part 4, one short paragraph per change.
