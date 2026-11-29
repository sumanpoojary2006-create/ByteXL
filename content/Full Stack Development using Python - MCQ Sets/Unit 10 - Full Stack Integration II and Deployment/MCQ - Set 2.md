# Unit 10: Full Stack Integration II and Deployment - Set 2

### Full Stack Development using Python - MCQ - 10.2.1

Difficulty: Easy

Topic: git remote add

What does `git remote add origin https://github.com/meera-rao/campus-library.git` do?

A. Creates the repository on GitHub

B. Uploads all commits to GitHub

C. Downloads the repository

D. Names the URL `origin`

Answer: D

Explanation: git remote add records a remote repository's address under a short name, by convention origin. Nothing is sent until git push is run, and the name can then be used in place of the full URL.

### Full Stack Development using Python - MCQ - 10.2.2

Difficulty: Medium

Topic: push -u

Why is the first push of a branch written as `git push -u origin main`?

A. It deletes the remote branch first

B. It sets upstream tracking

C. It pushes every branch at once

D. It uploads only unchanged files

Answer: B

Explanation: -u sets the local branch to track the remote branch. After that, plain git push and git pull know where to send and fetch, with no extra arguments, and git status reports how far the two have drifted apart.

### Full Stack Development using Python - MCQ - 10.2.3

Difficulty: Easy

Topic: git clone

Ravi runs `git clone <url>` for the first time. What does he get?

A. An empty repository

B. Only the commits he made

C. The project with its full history

D. Only the latest version of each file

Answer: C

Explanation: git clone downloads the whole repository, with every commit, and sets up origin pointing at the source automatically, so he can pull and push straight away. Nothing has to be copied by hand.

### Full Stack Development using Python - MCQ - 10.2.4

Difficulty: Medium

Topic: Pull requests

What does a pull request on GitHub let a team do before merging a feature?

A. Deploy the branch to production

B. Review and discuss the changes

C. Undo every commit on the branch

D. Lock `main` against all pushes

Answer: B

Explanation: A pull request shows the branch's commits and its line-by-line changes. Teammates can comment, request changes and approve, and automated tests can run, before the branch is merged into main.

### Full Stack Development using Python - MCQ - 10.2.5

Difficulty: Easy

Topic: git pull

What does `git pull` do?

A. Sends local commits to the remote

B. Fetches and merges

C. Deletes uncommitted changes

D. Creates a new branch

Answer: B

Explanation: git pull fetches new commits from the remote and merges them into the current branch. Pulling before starting work keeps the local copy building on the latest version and makes conflicts less likely.

### Full Stack Development using Python - MCQ - 10.2.6

Difficulty: Easy

Topic: Branch naming

Which branch name follows the common convention for a bug fix?

A. `fix/login-error-message`

B. `meera-changes-to-login-and-signup-and-misc`

C. `final-final-v2`

D. `main-copy`

Answer: A

Explanation: A branch name should describe the work, and prefixes such as feature/ and fix/ group branches by kind. fix/login-error-message says exactly what the branch changes, which helps reviewers before they open it.

### Full Stack Development using Python - MCQ - 10.2.7

Difficulty: Medium

Topic: README

What should a project's README tell a new teammate or an instructor?

A. Every commit message so far

B. The production secret key

C. Each developer's password

D. How to run and test it

Answer: D

Explanation: The README is the first thing anyone sees on GitHub. Describing the project, how to run it from a fresh clone and how to run its tests lets others use it without asking. It never contains secrets.

### Full Stack Development using Python - MCQ - 10.2.8

Difficulty: Medium

Topic: setUp

Two test methods both need a user and a book. Where should these be created?

A. In the first test only

B. In `settings.py`

C. In `setUp`

D. In the development database

Answer: C

Explanation: setUp runs before each test method, so every test starts with the same fresh data. Each test also runs in a transaction that is rolled back afterwards, so data from one test never leaks into the next.

### Full Stack Development using Python - MCQ - 10.2.9

Difficulty: Easy

Topic: Arrange, act, assert

Which order does a well-structured API test follow?

A. Set up, request, check

B. Make many requests, then set up

C. Check results, then make the request

D. Set up and check, with no request

Answer: A

Explanation: Each test arranges the situation, such as a signed-in user and some data, acts by making one request, and asserts by checking the response and the database. Keeping one request per test makes failures easy to locate.

### Full Stack Development using Python - MCQ - 10.2.10

Difficulty: Hard

Topic: Boundary tests

The serializer accepts ratings from 1 to 5. Which set of test values checks the boundaries?

A. -100 and 100, the extreme values

B. 0, 1, 5 and 6

C. 1 and 5 only

D. 2, 3 and 4

Answer: B

Explanation: Bugs gather at the edges of a rule. Testing the last valid values, 1 and 5, and the first invalid ones, 0 and 6, confirms the limits are exactly where they should be, with no off-by-one mistake.

### Full Stack Development using Python - MCQ - 10.2.11

Difficulty: Hard

Topic: Server-set data

A test posts a review with `"reviewer": ravi.id` while signed in as Meera. What should the test assert?

A. The review belongs to Meera

B. The reviewer field is empty

C. The review belongs to Ravi

D. The request is refused with 400

Answer: A

Explanation: The reviewer is set by the server from the signed-in user, whatever the request says. Asserting that the saved review belongs to Meera proves a client cannot claim to be someone else.

### Full Stack Development using Python - MCQ - 10.2.12

Difficulty: Medium

Topic: assertContains

What does `self.assertContains(response, "Wings of Fire")` check by default?

A. Text in body, status 200

B. Only that the status is 200

C. The text is the whole response

D. The text is in the database

Answer: A

Explanation: assertContains checks that the response body contains the given text, and by default also that the status code is 200, so a 404 page mentioning the title would still fail.

### Full Stack Development using Python - MCQ - 10.2.13

Difficulty: Medium

Topic: Running tests routinely

Where does a test suite give the most protection?

A. Before commits and on PRs

B. Run only when a bug is reported

C. Kept in a separate repository

D. Run once, before the final submission

Answer: A

Explanation: A test suite helps only when it is run. Running it before each commit, and automatically on pull requests with GitHub Actions, catches a broken rule before it reaches main. A suite that is never run protects nothing.

### Full Stack Development using Python - MCQ - 10.2.14

Difficulty: Easy

Topic: check --deploy

What does `python manage.py check --deploy` do?

A. Applies migrations on the server

B. Deploys the project to Render

C. Runs the test suite

D. Audits production settings

Answer: D

Explanation: check --deploy runs extra checks meant for production, warning about settings such as DEBUG, SECRET_KEY, ALLOWED_HOSTS and HTTPS settings that are risky on a public server. Each warning names the setting and explains the risk.

### Full Stack Development using Python - MCQ - 10.2.15

Difficulty: Medium

Topic: ALLOWED_HOSTS

Every page of a freshly deployed API returns `400 Bad Request`. What is the most likely cause?

A. The token endpoint is broken

B. The static files are missing from `STATIC_ROOT`

C. The database is empty

D. `ALLOWED_HOSTS` lacks the domain

Answer: D

Explanation: With DEBUG off, Django rejects requests whose Host header is not listed in ALLOWED_HOSTS, answering 400. Adding the service's domain, such as library-api.onrender.com, fixes it. The check blocks requests forged with other host names.

### Full Stack Development using Python - MCQ - 10.2.16

Difficulty: Medium

Topic: CSRF_TRUSTED_ORIGINS

The admin login on the deployed site fails CSRF verification over HTTPS. Which setting is needed?

A. `CORS_ALLOW_ALL_ORIGINS = True`

B. `ALLOWED_HOSTS = []`

C. `CSRF_TRUSTED_ORIGINS`

D. `DEBUG = True`

Answer: C

Explanation: For forms and the admin over HTTPS, Django needs the site's https:// origin listed in CSRF_TRUSTED_ORIGINS, read from an environment variable like the other settings, so each environment supplies its own value.

### Full Stack Development using Python - MCQ - 10.2.17

Difficulty: Hard

Topic: Environment variables are strings

`DJANGO_ALLOWED_HOSTS` is set to `library-api.onrender.com,localhost`. How should `settings.py` turn it into a list?

A. `.split(",")` on the string

B. `int()` on the string

C. `json.loads()` on the string

D. Use the string directly

Answer: A

Explanation: Every environment variable is a string. A comma-separated value is split into a list with split(","), giving one host per item. Booleans and numbers need converting in the same way.

### Full Stack Development using Python - MCQ - 10.2.18

Difficulty: Hard

Topic: SECURE_PROXY_SSL_HEADER

On Render, a proxy handles HTTPS and passes requests to Django over plain HTTP. What does `SECURE_PROXY_SSL_HEADER` tell Django?

A. To allow every origin for CORS

B. The original request was HTTPS

C. To turn off HTTPS completely

D. To read the secret key from a header

Answer: B

Explanation: The proxy adds a header recording that the visitor used HTTPS. SECURE_PROXY_SSL_HEADER tells Django to trust it, so secure-cookie and redirect settings work correctly behind the proxy.

### Full Stack Development using Python - MCQ - 10.2.19

Difficulty: Easy

Topic: Database URLs

In `postgres://library:pw@localhost:5432/library_db`, which part is the database name?

A. `localhost:5432`

B. `library_db`

C. `library:pw`

D. `library`

Answer: B

Explanation: A database URL reads as scheme, user, password, host, port and database. Here library is the user, pw the password, localhost the host, 5432 the port and library_db the database.

### Full Stack Development using Python - MCQ - 10.2.20

Difficulty: Hard

Topic: Same migrations, new database

A project moves from SQLite to PostgreSQL. What creates the tables in the new, empty database?

A. Rewriting the models for PostgreSQL

B. `python manage.py migrate`

C. Copying `db.sqlite3` to the server

D. `python manage.py collectstatic`

Answer: B

Explanation: The same migration files that built the SQLite tables build the PostgreSQL ones. The ORM generates PostgreSQL's SQL, so models, views and serializers stay unchanged. Only the DATABASES setting and the driver change.

### Full Stack Development using Python - MCQ - 10.2.21

Difficulty: Medium

Topic: Moving data

Existing development books must move from SQLite to the new PostgreSQL database. Which commands do that?

A. `collectstatic`, then `migrate`

B. `makemigrations --data`

C. `migrate --copy`

D. `dumpdata`, then `loaddata`

Answer: D

Explanation: dumpdata exports the database's contents as JSON, and loaddata imports that JSON into the new database. Data does not move between databases on its own; running migrate creates only empty tables.

### Full Stack Development using Python - MCQ - 10.2.22

Difficulty: Hard

Topic: Ordering on PostgreSQL

A list endpoint without `order_by` returned books in insertion order on SQLite, but in a changing order on PostgreSQL. What is the fix?

A. Add an index on every column

B. Sort the books in React instead

C. Switch back to SQLite

D. Order explicitly

Answer: D

Explanation: Without an explicit ordering, PostgreSQL does not guarantee any row order. Whenever order matters, the query or the model's Meta.ordering must state it. Tests against PostgreSQL reveal such differences before users do.

### Full Stack Development using Python - MCQ - 10.2.23

Difficulty: Medium

Topic: conn_max_age

What does `conn_max_age=600` in the database setting do?

A. Closes the site after 600 requests

B. Limits each query to 600 rows

C. Deletes rows older than 600 seconds

D. Reuses connections

Answer: D

Explanation: conn_max_age keeps database connections open and reuses them for up to the given number of seconds, instead of opening a new one for every request, which speeds up a deployed site.

### Full Stack Development using Python - MCQ - 10.2.24

Difficulty: Medium

Topic: Build script

Why does `build.sh` begin with `set -o errexit`?

A. It runs every step twice

B. It hides errors from the log

C. Stop at the first failure

D. It skips the migrations

Answer: C

Explanation: set -o errexit makes the script stop at the first failing command. A failed migration or install then fails the deployment instead of leaving a half-updated site running, and Render keeps serving the previous version.

### Full Stack Development using Python - MCQ - 10.2.25

Difficulty: Easy

Topic: Executable scripts

The Render build fails with `./build.sh: Permission denied`. What is wrong?

A. Render cannot run shell scripts

B. The database is not ready

C. It is not executable

D. The script has the wrong name

Answer: C

Explanation: The build runs the script directly, which needs the executable permission recorded by Git. chmod +x build.sh, or git update-index --chmod=+x build.sh on Windows, fixes it. Git then records the permission so the server sees it.

### Full Stack Development using Python - MCQ - 10.2.26

Difficulty: Hard

Topic: Viewing errors in production

The deployed API returns a generic 500 page. Where is the traceback?

A. In Render's Logs tab

B. In the React console

C. In the browser's 500 page

D. In `requirements.txt`

Answer: A

Explanation: With DEBUG off, the browser receives only a generic error page. The Python traceback is written to the server's logs, which Render shows in the service's Logs tab, along with every request the API received.

### Full Stack Development using Python - MCQ - 10.2.27

Difficulty: Medium

Topic: VITE_ prefix

A variable named `API_URL` is set for the front-end build, but the code sees `undefined` for `import.meta.env.API_URL`. Why?

A. React cannot read environment variables

B. Only `VITE_` variables reach the code

C. Vite reads variables only in development

D. The variable must be in `package.json`

Answer: B

Explanation: Vite exposes only variables whose names start with VITE_, so a stray secret in the environment cannot leak into the bundle. Renaming it VITE_API_URL makes it available, after a new build.

### Full Stack Development using Python - MCQ - 10.2.28

Difficulty: Hard

Topic: Secrets in the front end

Why must a private API key never be placed in a `VITE_` variable?

A. It slows down the build

B. Vite deletes it during the build

C. Visitors can read it

D. It breaks hot module replacement

Answer: C

Explanation: Vite writes VITE_ values into the JavaScript bundle, which every visitor downloads and can read. Only values that are fine to be public, such as the API's address, belong there. Real secrets stay on the server.

### Full Stack Development using Python - MCQ - 10.2.29

Difficulty: Medium

Topic: Mixed content

The deployed front end is on `https://`, but its API address uses `http://`. What happens?

A. Only `POST` requests fail

B. The requests are upgraded silently

C. The browser blocks the requests

D. The API redirects to HTTPS

Answer: C

Explanation: A page served over HTTPS that tries to call an http:// address triggers the browser's mixed-content protection, which blocks the requests. The API's https:// address must be used.

### Full Stack Development using Python - MCQ - 10.2.30

Difficulty: Easy

Topic: Connecting the deployments

After deploying the front end at `https://campus-library.onrender.com`, the API still rejects its requests with CORS errors. What is needed on the API?

A. Allow that origin for CORS

B. Add the origin to `ALLOWED_HOSTS`

C. Rebuild the front end

D. Turn off token authentication

Answer: A

Explanation: The API must list the deployed front end's origin, with no trailing slash, in its CORS settings, typically through an environment variable, and then be redeployed so the new setting takes effect.
