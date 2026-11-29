## The brief

A student project team wants a shared task list they can use from a browser. The back end is a Django REST Framework API for tasks; the front end is a React app where team members can see all tasks, add a new one and mark tasks as done. Both parts run on your computer: Django on port 8000 and Vite on port 5173.

![The React page calls the Django Task API to add and view tasks](images/u09-08-task-manager-fullstack.png)

> The React page calls the Django Task API to add and view tasks

You will build both halves, connect them with Axios, configure CORS, and keep the whole project in one Git repository from the first step. Plan for about three hours.

## What you need before starting

| Requirement | How to check |
|---|---|
| Python 3.10+ and Node.js LTS | `python --version`, `node --version` |
| Git, configured with your name and email | `git config user.name` prints your name |
| Postman (optional, for checking the API) | It opens |

## Part 1: Repository and back end

1. Create a folder `task-manager` with two subfolders, `backend` and `frontend`. Run `git init` in `task-manager` and create a `.gitignore` that ignores `.venv/`, `__pycache__/`, `db.sqlite3`, `node_modules/`, `dist/` and `.env`.
2. In `backend`, create a virtual environment, install `django`, `djangorestframework` and `django-cors-headers`, and save `requirements.txt`.
3. Create a project named `config` in the current folder and an app named `tasks`. Register `rest_framework`, `corsheaders` and `tasks`.
4. Write a `Task` model with `title` (up to 120 characters, required), `done` (true or false, default false) and `created_at` (set automatically). Order tasks with unfinished ones first, then newest first.
5. Write a `TaskSerializer` exposing `id`, `title`, `done` and `created_at` (read-only). Reject a title that is empty after stripping spaces with the message `Title cannot be empty.`
6. Expose a `ModelViewSet` at `/api/tasks/` through a `DefaultRouter`.
7. Configure CORS so that only `http://localhost:5173` may call the API.

Checkpoint: `python manage.py runserver`, then `GET http://127.0.0.1:8000/api/tasks/` returns `[]`, and a `curl -i -H "Origin: http://localhost:5173"` request to it shows `access-control-allow-origin: http://localhost:5173`.

Commit: `Add Django task API with CORS`.

## Part 2: Front end set-up

1. In `frontend`, create a Vite React project in the current folder (`npm create vite@latest . -- --template react`), install dependencies, and install `axios`.
2. Remove the starter content. Create `src/api.js` with an Axios instance whose `baseURL` is `http://127.0.0.1:8000/api`.

Commit: `Add React front end skeleton`.

## Part 3: Showing the tasks

Write a `TaskList` component that loads the tasks when it appears and renders them as a list.

- While loading, show `Loading tasks...`.
- If the request fails, show `Could not load tasks. Is the API running?`.
- With no tasks, show `No tasks yet. Add one above.`.
- Otherwise, one `<li>` per task, with the title and a checkbox showing whether it is done. Done tasks are shown with a line through the title (a CSS class you toggle).
- Above the list, a summary: `N tasks, M done`.

The list must be kept in state in `App`, not inside `TaskList`, because the form in Part 4 also changes it. `TaskList` receives the tasks and callbacks as props.

## Part 4: Adding and completing tasks

1. Write an `AddTaskForm` component with a controlled text input and an `Add` button. On submit it sends `POST /api/tasks/` with the title. On success, the new task appears at the top of the list without reloading the whole list, and the input clears. On a 400 response, the API's message for `title` is shown beneath the input.
2. Ticking a task's checkbox sends `PATCH /api/tasks/<id>/` with the new `done` value. When the API confirms, the task's state in `App` is updated from the response. While the request is in progress, that checkbox is disabled.

Commit after each feature works: `Show tasks from the API`, `Add tasks from the form`, `Mark tasks as done`.

## Part 5: Checkpoints

Run both servers and work through these, with the browser's DevTools open on the Network tab.

| Action | Expected |
|---|---|
| Open `http://localhost:5173` with the API stopped | `Could not load tasks. Is the API running?`; the Network tab shows the failed request |
| Start the API and reload | `No tasks yet. Add one above.` and `0 tasks, 0 done` |
| Add `Write project report` | It appears at the top; `1 tasks, 0 done`; Network tab shows `POST` with status 201 |
| Add a title of only spaces | `Title cannot be empty.` under the input; Network tab shows 400; nothing added |
| Add two more tasks, then tick the first one | Its title is struck through; it moves below the unfinished tasks after a reload; summary shows `3 tasks, 1 done` |
| Change `CORS_ALLOWED_ORIGINS` to a different port and restart Django | The front end shows the load error; the Console shows a CORS message. Put the setting back. |

## What to submit

- A zip of `task-manager`, including the hidden `.git` folder but none of the ignored files.
- `git-log.txt`: the output of `git log --oneline`, showing at least five commits with meaningful messages.
- `network.png`: a screenshot of the Network tab showing a 201 `POST` with its Payload and Response.
- `cors.md`: two or three sentences describing what you saw in the browser when CORS was misconfigured, and why Postman still worked.
