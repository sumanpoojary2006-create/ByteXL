# Unit 10: Full Stack Integration II and Deployment - Set 1

### Full Stack Development using Python - MCQ - 10.1.1

Difficulty: Easy

Topic: Remote repositories

Why does a team push its repository to GitHub instead of keeping it on one laptop?

A. Local repositories lose history daily

B. GitHub runs the Django server

C. Teammates and platforms can reach it

D. Git cannot record commits offline

Answer: C

Explanation: A remote repository is a copy hosted on a server that everyone can push to and pull from. Teammates can see each other's commits, deployment platforms can read the code, and a lost laptop no longer takes the history with it.

### Full Stack Development using Python - MCQ - 10.1.2

Difficulty: Easy

Topic: Feature branches

Ravi wants to build a half-finished "available count" feature without affecting the deployed code. What should he do?

A. Edit files on GitHub without committing

B. Commit straight to `main` and push

C. Copy the project folder and edit the copy

D. Work on a feature branch

Answer: D

Explanation: main should always hold working, deployable code. A separate branch lets unfinished commits exist without touching main, and the work is merged only when it is ready, usually through a pull request.

### Full Stack Development using Python - MCQ - 10.1.3

Difficulty: Medium

Topic: Pushing behind the remote

Meera tries `git push`, but Git refuses because the remote has commits she does not have. What should she do?

A. `git push --delete main`

B. `git commit --amend`

C. Delete her local repository

D. `git pull`, then push

Answer: D

Explanation: Git refuses to push when the remote holds commits missing from the local branch, because pushing would discard them. git pull fetches and merges those commits first, after which the push succeeds.

### Full Stack Development using Python - MCQ - 10.1.4

Difficulty: Medium

Topic: Merge conflicts

After a merge, a file contains lines between `<<<<<<<`, `=======` and `>>>>>>>`. What completes the merge?

A. Run `git merge` a second time

B. Run `git push` with the markers in place

C. Fix the text, then add and commit

D. Delete the file and pull again

Answer: C

Explanation: The markers surround the two conflicting versions. Resolving means editing the file to the correct final content and removing the markers, then staging it with git add and recording the merge with git commit.

### Full Stack Development using Python - MCQ - 10.1.5

Difficulty: Medium

Topic: Test isolation

A developer worries that `python manage.py test` will delete books from the development database. Why is it safe?

A. Tests use a fresh, temporary database

B. Tests only read data, never write it

C. Django copies `db.sqlite3` first and restores it

D. Tests run only when `DEBUG` is `False`

Answer: A

Explanation: The test runner creates a new, empty test database, runs every test against it and deletes it at the end. The development database and its data are never touched, so tests can create and delete freely.

### Full Stack Development using Python - MCQ - 10.1.6

Difficulty: Hard

Topic: Checking the database in tests

A test sends a non-owner's `PATCH` and asserts only that the status is 403. What bug could it miss?

A. A change saved anyway

B. The owner being unable to read

C. The request being slow

D. A 403 with the wrong error text

Answer: A

Explanation: A test should check both the response and the stored data. If the API saved the change and still answered 403, a status-only test would pass. Fetching the review again from the database and asserting it is unchanged catches that.

### Full Stack Development using Python - MCQ - 10.1.7

Difficulty: Medium

Topic: force_authenticate

Why do permission tests use `self.client.force_authenticate(user=meera)`?

A. It skips all permission checks

B. It skips the token step

C. It creates the user in the database

D. It gives the user admin rights

Answer: B

Explanation: force_authenticate tells the test client to treat requests as coming from that user, so permission tests stay short. A separate test can still exercise the real token endpoint, so the login itself is covered too.

### Full Stack Development using Python - MCQ - 10.1.8

Difficulty: Easy

Topic: Test names

Why name a test `test_only_reviewer_can_edit` instead of `test_3`?

A. Names decide the order of tests

B. The name says which rule broke

C. Django runs only descriptive names

D. Short names run more slowly

Answer: B

Explanation: When a test fails, its name appears in the report. A name that describes the rule being checked tells the team at once what broke, without opening the test's code. Good names turn the test report into a list of broken rules.

### Full Stack Development using Python - MCQ - 10.1.9

Difficulty: Easy

Topic: DEBUG in production

Why must `DEBUG` be `False` on a public server?

A. Errors would expose internals

B. Django refuses to start otherwise

C. Static files only work with `DEBUG` on

D. It makes pages load faster

Answer: A

Explanation: With DEBUG on, a crash shows any visitor a detailed page with source code, settings and environment details. Turning it off shows a generic error page instead, while the traceback goes to the server's logs.

### Full Stack Development using Python - MCQ - 10.1.10

Difficulty: Hard

Topic: Reading the secret key

`settings.py` reads `SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]` rather than `os.environ.get("DJANGO_SECRET_KEY", "dev")`. Why?

A. It allows the key to be committed

B. Square brackets encrypt the value

C. `get()` cannot read secrets

D. A missing key fails loudly

Answer: D

Explanation: Square-bracket access raises an error when the variable is missing, so the server fails to start instead of quietly running with a weak, well-known default. A missing secret is noticed immediately.

### Full Stack Development using Python - MCQ - 10.1.11

Difficulty: Medium

Topic: Safe defaults for DEBUG

```python
DEBUG = os.environ.get("DJANGO_DEBUG", "False") == "True"
```

On the server, the variable is never set. What is `DEBUG`?

A. `None`

B. `False`

C. `True`

D. `"False"`

Answer: B

Explanation: get returns the default string "False", which is not equal to "True", so the comparison gives False. Only the exact string True switches debug on, so a forgotten variable never enables it.

### Full Stack Development using Python - MCQ - 10.1.12

Difficulty: Medium

Topic: The .env file

A project keeps `DJANGO_SECRET_KEY` in a `.env` file during development. What should be committed to Git?

A. A `.env.example` file

B. Both files, for convenience

C. The `.env` file itself

D. A copy of `.env` inside `settings.py`

Answer: A

Explanation: .env holds real secrets, so it is listed in .gitignore and never committed. A .env.example with the variable names and harmless values tells teammates which variables to set without exposing any real value.

### Full Stack Development using Python - MCQ - 10.1.13

Difficulty: Hard

Topic: SQLite on Render

A Django app deployed on Render with SQLite loses all its reviews after every deployment. Why?

A. SQLite deletes data older than a day

B. The disk is temporary

C. Migrations clear the tables each time

D. Render blocks writes to SQLite

Answer: B

Explanation: Hosting platforms like Render rebuild the server's files from the Git repository on each deployment, so a db.sqlite3 file on that temporary disk is wiped. A database server such as PostgreSQL stores data separately and persistently.

### Full Stack Development using Python - MCQ - 10.1.14

Difficulty: Medium

Topic: dj-database-url

```python
DATABASES = {"default": dj_database_url.config(default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}")}
```

A developer runs the project without `DATABASE_URL` set. Which database is used?

A. PostgreSQL

B. An in-memory test database

C. SQLite

D. None; Django refuses to start

Answer: C

Explanation: dj_database_url.config reads DATABASE_URL and falls back to the given default when it is missing. Developers without PostgreSQL keep using SQLite, while the server, which always sets the variable, uses PostgreSQL.

### Full Stack Development using Python - MCQ - 10.1.15

Difficulty: Hard

Topic: PostgreSQL strictness

A title longer than `max_length=200` saves fine on SQLite but fails on PostgreSQL. Why?

A. PostgreSQL enforces the length limit

B. The migration differs between the two

C. PostgreSQL limits all text to 100 characters

D. SQLite truncated the title silently

Answer: A

Explanation: SQLite does not enforce max_length on text columns, while PostgreSQL does, raising an error for values that are too long. Testing against PostgreSQL before deploying reveals such differences.

### Full Stack Development using Python - MCQ - 10.1.16

Difficulty: Easy

Topic: gunicorn

Why is the Django API started with `gunicorn library.wsgi` on Render instead of `runserver`?

A. gunicorn builds the React front end

B. `runserver` cannot read `settings.py`

C. `runserver` is for development only

D. gunicorn is the only way to use PostgreSQL

Answer: C

Explanation: runserver handles one request at a time and warns that it must not be used in production. gunicorn is a production WSGI server that runs several worker processes and passes requests to Django's application object.

### Full Stack Development using Python - MCQ - 10.1.17

Difficulty: Medium

Topic: WhiteNoise

With `DEBUG` off, the admin and the browsable API appear unstyled on the server. Which pair of steps fixes it?

A. Move the CSS into the templates

B. Add the CSS files to `requirements.txt`

C. WhiteNoise and `collectstatic`

D. Set `DEBUG = True` on the server

Answer: C

Explanation: Django stops serving static files when DEBUG is off. WhiteNoise lets the application serve them efficiently, and collectstatic, run in the build step, gathers every static file into STATIC_ROOT for it to serve.

### Full Stack Development using Python - MCQ - 10.1.18

Difficulty: Medium

Topic: Build failures

The first Render build fails with `ModuleNotFoundError: No module named 'corsheaders'`, though the app runs on the developer's laptop. What is the likely cause?

A. Render does not support CORS

B. CORS is disabled on Render

C. The laptop uses a newer Python

D. An unlisted package

Answer: D

Explanation: The server installs exactly what requirements.txt lists. A package installed on the laptop but never written to the file is missing on the server, so the import fails. Regenerating the file with pip freeze fixes it.

### Full Stack Development using Python - MCQ - 10.1.19

Difficulty: Hard

Topic: VITE_ variables

A deployed React app still sends requests to `http://127.0.0.1:8000`. `VITE_API_URL` was added on Render after the last build. What is needed?

A. A page refresh in the browser

B. A new build of the site

C. A Django migration

D. A restart of the static site

Answer: B

Explanation: Vite writes VITE_ variables into the bundle when it builds. A value set after the build has no effect until the site is built again, so a new deployment is required. Restarting the site alone serves the old bundle.

### Full Stack Development using Python - MCQ - 10.1.20

Difficulty: Easy

Topic: Front-end rewrites

Refreshing `https://campus-library.onrender.com/books/3` shows a 404 from Render. Which setting fixes it?

A. Change the build command

B. Add `/books/3` to `ALLOWED_HOSTS`

C. Turn on `DEBUG` in the front end

D. Rewrite `/*` to `/index.html`

Answer: D

Explanation: The host has no file for /books/3. A rewrite rule that answers every path with index.html lets the React app load and React Router show the right page. The Vite preview server already behaves this way locally.
