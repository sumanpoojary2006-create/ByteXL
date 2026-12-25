## The brief

A student project team keeps losing track of who is doing what. They want a small task tracker, but they want to build the front end themselves later, so for now they need only the back end: a REST API that lets a client add a task, list tasks, view one task and delete a task. Updating tasks will come in a later version, so this API must refuse updates.

![The Task API adds, lists and deletes tasks](images/u07-09-task-api-endpoints.png)

> The Task API adds, lists and deletes tasks

You will build the API with Django REST Framework and test it with a saved Postman collection. Plan for about two and a half hours.

## Part 1: Project and model

1. Create a project folder `task-api` with a virtual environment. Install `django` and `djangorestframework`, and record them in `requirements.txt`.
2. Create a project named `tracker` and an app named `tasks`. Add `rest_framework` and `tasks` to `INSTALLED_APPS`. Set `TIME_ZONE = "Asia/Kolkata"`.
3. In `tasks/models.py`, write a `Task` model:

| Field | Rules |
|---|---|
| `title` | Text, at most 100 characters, required |
| `description` | Long text, optional (may be blank) |
| `priority` | One of `LOW`, `MED`, `HIGH` (labels Low, Medium, High), default `MED` |
| `due_date` | A date, required |
| `created_at` | Date and time, set automatically when the task is created |

Order tasks by `due_date`, then by `id`. Add a `__str__` returning the title. Make and apply the migrations, and register the model in the admin.

## Part 2: Serializer

Write `TaskSerializer`, a `ModelSerializer` with the fields `id`, `title`, `description`, `priority`, `due_date`, `created_at` and an extra read-only field `days_left`.

- `id` and `created_at` are read-only.
- `title` is stored with surrounding spaces removed and inner runs of spaces collapsed; a title that is empty after cleaning is rejected with `Title cannot be empty.`
- `due_date` may not be earlier than today; such a date is rejected with `Due date cannot be in the past.`
- `days_left` is the number of days from today to the due date, computed with a `SerializerMethodField` (0 for a task due today).

Use `django.utils.timezone.localdate()` for "today", so the date follows the project's time zone.

## Part 3: Views and URLs

Expose the API at `/api/tasks/` with a viewset and a `DefaultRouter`.

| Request | Behaviour |
|---|---|
| `GET /api/tasks/` | List all tasks in the model's ordering |
| `GET /api/tasks/?priority=HIGH` | List only tasks of that priority; an unknown priority code returns an empty list |
| `POST /api/tasks/` | Create a task; 201 with the task, or 400 with field errors |
| `GET /api/tasks/<id>/` | One task, or 404 |
| `DELETE /api/tasks/<id>/` | Delete; 204, or 404 if it does not exist |
| `PUT` or `PATCH` on `/api/tasks/<id>/` | Refused with 405 |

Checkpoint: opening `http://127.0.0.1:8000/api/tasks/` in a browser shows DRF's browsable API with an empty list and a form for posting a task.

## Part 4: The Postman collection

Create a Postman collection named `Task API` with a collection variable `base_url` set to `http://127.0.0.1:8000`. Add these requests, in this order, each with the tests listed. Use a date at least a week in the future wherever a valid due date is needed.

| # | Request | Tests |
|---|---|---|
| 1 | `POST {{base_url}}/api/tasks/` with a valid task of priority `HIGH` | Status 201; `title` matches what was sent; `days_left` is a number; store `id` in a variable `task_id` |
| 2 | `POST` a task with title `"   "` | Status 400; the body has a `title` error |
| 3 | `POST` a task with a due date of yesterday | Status 400; the body has a `due_date` error |
| 4 | `POST` a task with priority `URGENT` | Status 400 |
| 5 | `GET {{base_url}}/api/tasks/{{task_id}}/` | Status 200; `id` equals `task_id` |
| 6 | `GET {{base_url}}/api/tasks/?priority=HIGH` | Status 200; every task in the list has priority `HIGH` |
| 7 | `PATCH {{base_url}}/api/tasks/{{task_id}}/` with any body | Status 405 |
| 8 | `DELETE {{base_url}}/api/tasks/{{task_id}}/` | Status 204 |
| 9 | `GET {{base_url}}/api/tasks/{{task_id}}/` | Status 404 |

Checkpoint: running the whole collection in Postman's Collection Runner against a running server shows 9 requests and every test passing, and running it a second time also passes, because the collection creates and deletes its own task.

## What to submit

- The project as a zip without `.venv` and `db.sqlite3`, with `requirements.txt`.
- `task-api.postman_collection.json`, exported from Postman (Collection v2.1).
- `runner.png`: a screenshot of the Collection Runner results showing all tests passed.
- `curl.md`: one `curl` command for each of `POST`, `GET` (list), `DELETE` and the refused `PATCH`, each with the status code you observed.
