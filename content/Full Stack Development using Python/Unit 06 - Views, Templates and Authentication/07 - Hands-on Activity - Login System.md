## The brief

The training and placement cell is building a small portal for final-year students. Before anything else, it needs a working sign-in: a login page that checks a username and password, lets valid users into a protected home page, shows a clear error for anything else, and lets users sign out. Accounts are created by the placement cell, so there is no sign-up page.

![A correct login goes to the dashboard and a wrong one returns with an error](images/u06-07-login-lab-flow.png)

> A correct login goes to the dashboard and a wrong one returns with an error

You will write your own login view using `authenticate` and `login`, rather than Django's ready-made `LoginView`, so that every step of the process is visible in your code. Plan for about two hours.

## Part 1: Set-up

Create a project folder `placement-portal` with a virtual environment, Django installed and recorded in `requirements.txt`, a project named `placement` and an app named `accounts` registered in `INSTALLED_APPS`. Run the migrations.

Create these three users from the Django shell with `User.objects.create_user(...)`. The names are invented for the exercise.

| Username | Password | First name | Active |
|---|---|---|---|
| `ananya` | `Offer-Letter-26` | Ananya | Yes |
| `rahul` | `Aptitude-Round-9` | Rahul | Yes |
| `karthik` | `Group-Discussion-4` | Karthik | No (set `is_active = False` and save) |

Checkpoint: `User.objects.filter(is_active=True).count()` is `2`.

## Part 2: Templates with a shared layout

Create a project-level `templates` folder, register it in `DIRS`, and write `templates/base.html` with a `title` block, a `content` block and a header that shows:

- `Signed in as <username>` and a Sign out button when the visitor is logged in;
- a `Sign in` link (built with `{% url %}`) when they are not.

The Sign out button must be a `POST` form with `{% csrf_token %}`.

Write `accounts/templates/accounts/login.html` and `accounts/templates/accounts/home.html`, both extending `base.html`.

## Part 3: The views

In `accounts/views.py`, write three views.

| View | URL | Name | Behaviour |
|---|---|---|---|
| `login_view` | `/login/` | `login` | `GET`: show a form with username and password inputs. `POST`: call `authenticate`; on success call `login` and redirect; on failure show the form again with the message `Invalid username or password.` and the username the visitor typed still filled in (but never the password). A logged-in visitor who opens `/login/` is redirected to `home`. |
| `home` | `/` | `home` | Protected with `@login_required`. Shows `Welcome, <first name>` and the time of the user's previous login. |
| `logout_view` | `/logout/` | `logout` | Accepts only `POST` (use the `require_POST` decorator); logs the user out and redirects to `login` with no error. |

Set `LOGIN_URL = "login"` in `settings.py`.

After a successful login, redirect to the `next` value if one was sent with the form, otherwise to `home`. Before redirecting to `next`, check it with `django.utils.http.url_has_allowed_host_and_scheme`, so the login page cannot be used to send users to another website.

## Part 4: Checkpoints

With the development server running, check each of these in a browser, and note the results.

| Action | Expected |
|---|---|
| Open `/` while signed out | Redirected to `/login/?next=/` |
| Sign in as `ananya` with the wrong password | Status 200, `Invalid username or password.`, the username box still shows `ananya`, the password box is empty |
| Sign in as `nobody` with any password | Exactly the same message as the wrong-password case |
| Sign in as `karthik` with his correct password | The same message: inactive accounts cannot sign in |
| Sign in as `ananya` correctly | Redirected to `/`, which shows `Welcome, Ananya` and `This is your first sign-in.` |
| Sign out, then sign in as `ananya` again | The home page now shows the time of the previous sign-in |
| Open `/logout/` by typing it in the address bar | Status 405, and you are still signed in |
| Open `/login/?next=https://example.com/` and sign in | You land on `/`, not on example.com |

## Build it in the Django editor

You can do this activity in the browser, with nothing to install. The project (`mysite`) and the `accounts` app already exist, and the three users from Part 1 are created for you (`karthik` is inactive). Start at Part 2: add the templates, then write the three views and the URLs.

<!-- onecompiler-django: h06 -->
<iframe frameBorder="0" height="600" src="https://onecompiler.com/embed/django/45am3mh3m" title="Django project h06" allow="clipboard-read; clipboard-write" width="100%"></iframe>
<!-- /onecompiler-django: h06 -->

## What to submit

- The project as a zip without `.venv` and `db.sqlite3`, with `requirements.txt`.
- `create_users.py`, a script that creates the three users when run with `python manage.py shell < create_users.py`.
- `checkpoints.md`: the table above with a column added recording what you observed for each row.
