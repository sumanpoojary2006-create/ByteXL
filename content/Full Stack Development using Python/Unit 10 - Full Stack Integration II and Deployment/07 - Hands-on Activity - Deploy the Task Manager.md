## The brief

The Task Manager runs on your laptop: a Django REST Framework API on port 8000 and a React front end on port 5173, in one Git repository with `backend` and `frontend` folders. The project team now wants to use it from their phones. You will prepare both halves for production, put the code on GitHub, and deploy them on Render: a PostgreSQL database, a web service for the API and a static site for the front end, all talking to each other over HTTPS.

![One repository feeds a live API, a live front end and a database](images/u10-07-deploy-lab-map.png)

> One repository feeds a live API, a live front end and a database

Plan for about three hours, some of which is waiting for builds. Render's free plan is enough.

## What you need before starting

| Requirement | How to check |
|---|---|
| A working full-stack Task Manager (DRF API in `backend`, React app in `frontend`), committed in Git | `git status` is clean; both servers work locally |
| A GitHub account | You can sign in at github.com |
| A Render account, signed up with GitHub | You can sign in at render.com |

## Part 1: Prepare the back end

In `backend`:

1. Install `gunicorn`, `whitenoise`, `dj-database-url`, `psycopg[binary]` and `python-dotenv`.
2. Change `settings.py` so that these values come from environment variables, with safe defaults:

| Setting | Environment variable | Default when not set |
|---|---|---|
| `SECRET_KEY` | `DJANGO_SECRET_KEY` | None: startup must fail if missing |
| `DEBUG` | `DJANGO_DEBUG` | `False` |
| `ALLOWED_HOSTS` | `DJANGO_ALLOWED_HOSTS` (comma-separated) | `localhost,127.0.0.1` |
| `CSRF_TRUSTED_ORIGINS` | `DJANGO_CSRF_TRUSTED_ORIGINS` (comma-separated) | Empty list |
| `CORS_ALLOWED_ORIGINS` | `CORS_ALLOWED_ORIGINS` (comma-separated) | `http://localhost:5173` |
| `DATABASES` | `DATABASE_URL` | SQLite in `db.sqlite3` |

3. Load a `.env` file with `python-dotenv` for local development, create one with `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=True`, and confirm `.env` is ignored by Git. Commit a `.env.example` with placeholder values.
4. Add WhiteNoise's middleware, `STATIC_ROOT = BASE_DIR / "staticfiles"` and compressed manifest storage.
5. Add the HTTPS settings for when `DEBUG` is off, including `SECURE_PROXY_SSL_HEADER`.
6. Create an executable `build.sh` that installs requirements, runs `collectstatic --no-input` and runs `migrate`.
7. Regenerate `requirements.txt`.

Checkpoints:

| Check | Expected |
|---|---|
| `python manage.py runserver` with your `.env` | Works exactly as before |
| `python manage.py check --deploy` with `DJANGO_DEBUG` unset and a long random `DJANGO_SECRET_KEY` exported | No errors from `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` or HTTPS settings |
| `./build.sh` | Completes with exit code 0 |
| `python manage.py test` | All tests pass (add at least one API test if you have none) |

Commit: `Prepare backend for production`.

## Part 2: Prepare the front end

In `frontend`:

1. Change the Axios instance to use `import.meta.env.VITE_API_URL` as its base URL.
2. Create `.env.development` with `VITE_API_URL=http://127.0.0.1:8000/api`.
3. Run `npm run build` and confirm with a search of `dist/assets` that no `127.0.0.1` address is in the bundle when `VITE_API_URL` is set to another value for the build.

Commit: `Read API address from VITE_API_URL`.

## Part 3: Push to GitHub

Create an empty repository named `task-manager` on GitHub, add it as `origin`, and push `main`. Check on GitHub that `.env`, `db.sqlite3`, `.venv` and `node_modules` are not in the repository.

## Part 4: Deploy on Render

1. Create a PostgreSQL database on the free plan. Copy its internal database URL.
2. Create a Web Service from the repository with Root Directory `backend`, Build Command `./build.sh`, Start Command `gunicorn config.wsgi` and the environment variables your settings need. Generate a new secret key; do not reuse your development key.
3. When the service is Live, open `https://<your-api>.onrender.com/api/tasks/` and see an empty list.
4. Create a Static Site from the same repository with Root Directory `frontend`, Build Command `npm install && npm run build`, Publish Directory `dist`, the environment variable `VITE_API_URL` set to your API's `/api` address, and a rewrite rule from `/*` to `/index.html`.
5. Add the static site's origin to the API service's `CORS_ALLOWED_ORIGINS` and `DJANGO_CSRF_TRUSTED_ORIGINS` variables. Render redeploys the API when environment variables change.

## Part 5: Checkpoints on the live site

| Action | Expected |
|---|---|
| Open the static site on your phone | The task list loads; the Network tab (on a computer) shows requests to your API's `https://` address |
| Add a task, then refresh | The task is still there |
| Trigger a redeploy of the API from Render's dashboard, wait until Live, then refresh | The task is still there, because it is stored in PostgreSQL |
| Mark a task done | It is struck through and stays so after a refresh |
| Open `https://<your-api>.onrender.com/api/tasks/999/` | A JSON 404, not a debug page |
| Open `https://<your-api>.onrender.com/admin/` | The admin login page, fully styled |

## What to submit

- The GitHub repository URL.
- The two live URLs: the static site and the API.
- `deploy.md` containing: the list of environment variables set on each service, with values shown only for non-secret ones; the build and start commands; and a short account of one problem you hit while deploying and how you diagnosed it from the logs.
- `live.png`: a screenshot of the live front end with at least three tasks, the address bar visible.
