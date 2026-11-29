## The brief from the alumni office

The alumni office wants a members' area for graduates of the college. Graduates must be able to create their own accounts, sign in, see a personal dashboard, update a few profile details and sign out. Only real alumni should join, so registration must ask for the graduation year and branch, and refuse obviously wrong values.

![The user registers, logs in, uses the dashboard and profile, then logs out](images/u11-05-reg-login-journey.png)

> The user registers, logs in, uses the dashboard and profile, then logs out

You will build the complete account flow in Django: registration with an extended form, sign-in with Django's built-in views, a protected dashboard, a profile edit page and sign-out, all sharing one base template and stylesheet. Plan for about five hours.

## Part 1: Project and profile model

Create a project folder `alumni-site` with a virtual environment and `requirements.txt`, a project named `alumni` and an app named `members` registered in `INSTALLED_APPS`.

Django's `User` model has no graduation year or branch, so store them in a separate `Profile` model linked one-to-one to the user:

| Field | Rules |
|---|---|
| `user` | `OneToOneField` to `User`, deleted with the user, `related_name="profile"` |
| `graduation_year` | A whole number from 1995 to the current year |
| `branch` | One of `CSE`, `ECE`, `EEE`, `MECH`, `CIVIL`, `IT`, stored as the code with a readable label |
| `company` | Optional text up to 100 characters |
| `city` | Optional text up to 50 characters |

Register `Profile` in the admin with columns for the user, graduation year, branch and company, and a filter on branch.

## Part 2: Registration

Write `SignupForm`, extending `UserCreationForm`, that also asks for first name, email, graduation year and branch.

- Email is required, stored in lower case, and must not already belong to another user.
- First name is required.
- The graduation year must be between 1995 and the current year (compute the current year; do not type it).
- On `save()`, the form creates both the `User` and its `Profile` in one step, and returns the user.

The `signup` view at `/signup/` shows the form, and on success logs the new member in and redirects to the dashboard. A visitor who is already signed in is redirected to the dashboard instead of seeing the form.

## Part 3: Sign-in and sign-out

Use Django's built-in views by including `django.contrib.auth.urls` under `accounts/`. Write `registration/login.html` extending the base template, showing a single error line when sign-in fails and a link to the sign-up page. Configure `LOGIN_URL`, `LOGIN_REDIRECT_URL` (the dashboard) and `LOGOUT_REDIRECT_URL` (the home page).

## Part 4: Dashboard and profile edit

| URL | Name | Access | Shows |
|---|---|---|---|
| `/` | `home` | Everyone | A welcome line; `Join` and `Sign in` links when signed out, a `Go to your dashboard` link when signed in |
| `/dashboard/` | `dashboard` | Signed-in members | `Welcome back, <first name>`, branch label, graduation year, company and city (or `Not added yet`), date joined, and the number of registered members from the same graduation year and branch, including the member |
| `/profile/edit/` | `profile_edit` | Signed-in members | A `ModelForm` for `company` and `city` only, prefilled; saving redirects to the dashboard |

The member count on the dashboard must be computed with a single ORM `count()` query across the relationship.

Users created through `createsuperuser` have no profile. The dashboard must not crash for them; show `No alumni profile for this account.` instead.

## Part 5: Shared layout and styling

All pages extend `templates/base.html`, which provides:

- a navigation bar: when signed out, `Home`, `Join`, `Sign in`; when signed in, `Home`, `Dashboard`, `Edit profile`, `Signed in as <username>` and a Sign out button that posts to the logout URL;
- a stylesheet from the `members` app's static folder, linked with `{% static %}`, that at least styles the navigation bar and error messages (shown in a red colour of your choice).

## Checkpoints

| Action | Expected |
|---|---|
| Register `priya` with graduation year 2023, branch CSE | Redirected to `/dashboard/`, which shows `Welcome back, Priya` and `1` member from CSE 2023 |
| Register a second member, CSE 2023 | Their dashboard shows `2` |
| Register with graduation year 1990 | Form shown again with an error on the year; no user created |
| Register with an email already used, in different capitals | Error on the email field |
| Open `/dashboard/` while signed out | Redirected to the login page with `next=/dashboard/` |
| Edit profile with company `Kaveri Analytics` | Dashboard shows it |
| Sign out | Redirected to `/`; navigation shows `Join` and `Sign in` |
| Open `/dashboard/` as a superuser without a profile | `No alumni profile for this account.`, no error page |

## Reference solution

<!-- onecompiler-django: m05 -->
Try the project yourself first. If you get stuck, or want to check your work, this is a complete working solution. Press **Run**, use the site in the preview, and open the files on the left to read the code. Everything runs in the browser and the project prepares its own database.

<iframe frameBorder="0" height="620" src="https://onecompiler.com/embed/django/45am3kqyr" title="Django project m05" allow="clipboard-read; clipboard-write" width="100%"></iframe>
<!-- /onecompiler-django: m05 -->

## Where to Build This Project

Build this project in a ByteXL Nimbus workspace, a ready-made coding environment that opens in your browser, so nothing needs to be installed on your computer.

1. Go to [bytexl.app/nimbus](https://bytexl.app/nimbus).
2. Click **Create new workspace**.

![The Nimbus dashboard with the Create new workspace button highlighted](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/01_create_new_workspace.png)

3. In the template window, type **Django** in the search box, click the **Django** card, then click **Next**.

![Search for Django, select the Django card and click Next](images/nimbus-django-pick-template.png)

4. Enter a workspace name, for example `registration-and-login`, and click **Launch Workspace**.

![Enter a workspace name and launch the Django workspace](images/nimbus-django-launch.png)

5. Wait for the workspace to open. The editor is on the left and the terminal is at the bottom. Run the project commands from the terminal and edit your files in the editor.
