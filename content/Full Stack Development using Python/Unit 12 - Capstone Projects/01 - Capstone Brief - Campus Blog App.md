## The brief

Students at the college want a blog of their own, a place to write about internships, hackathons, clubs, exam tips and campus life, and to discuss each other's posts. You will build it as a complete full-stack application: a Django REST Framework API as the back end, a React single-page application as the front end, automated API tests, and a public deployment with its code on GitHub.

The capstone runs over four weeks, from Week 7 to Week 10, alongside the regular units. Each week ends with a checkpoint you demonstrate to your instructor. The final submission is in Week 10.

You may work alone or in a team of two. In a team, each person must own a visible part of the work, recorded in the README.

## What the application must do
![The React front end calls the Django REST API which stores data in the database](images/u12-01-blog-architecture.png)

> The React front end calls the Django REST API which stores data in the database


| Area | Requirement |
|---|---|
| Accounts | Visitors can register and log in. Login returns a token that the React app stores and sends on every request that needs it. Logging out discards the token. |
| Reading | Anyone, logged in or not, can list posts (newest first, paginated) and open a post to read it with its comments. |
| Writing posts | Logged-in users can create posts and edit or delete their own posts only. Editing or deleting someone else's post is refused by the API with 403, whatever the front end shows. |
| Comments | Logged-in users can comment on any post and delete their own comments. Comments show the author's username and time. |
| Search | Posts can be searched by title from the list page, using the API's search. |
| Tests | At least five automated API tests, written with DRF's `APITestCase`, pass with `python manage.py test`. |
| Delivery | Back end and front end deployed and reachable on the internet; code in a GitHub repository with a README. |

## Data model

Use these models in a Django app named `blog`. You may add fields, but not remove these.

| Model | Fields |
|---|---|
| `Post` | `title` (up to 150 characters), `body` (text), `author` (foreign key to the user), `created_at`, `updated_at` |
| `Comment` | `post` (foreign key to `Post`, `related_name="comments"`), `author` (foreign key to the user), `body` (up to 1,000 characters), `created_at` |

Deleting a post deletes its comments. Deleting a user deletes their posts and comments.

## API specification

All endpoints are under `/api/`. Responses are JSON.

| Method and path | Who | Purpose |
|---|---|---|
| `POST /api/auth/register/` | Anyone | Create an account (username, email, password); returns 201 and a token |
| `POST /api/auth/login/` | Anyone | Exchange username and password for a token |
| `GET /api/posts/` | Anyone | Paginated list, newest first; `?search=` searches titles |
| `POST /api/posts/` | Logged in | Create a post; the author is the logged-in user |
| `GET /api/posts/<id>/` | Anyone | One post with its comments nested |
| `PATCH`, `DELETE /api/posts/<id>/` | The post's author | Edit or delete |
| `POST /api/posts/<id>/comments/` | Logged in | Add a comment to that post |
| `DELETE /api/comments/<id>/` | The comment's author | Delete a comment |

Post list items include `id`, `title`, `author` (username), `created_at`, a short `excerpt` (the first 150 characters of the body) and `comment_count`. The post detail includes the full `body` and a `comments` list. Neither the author of a post nor of a comment can be set by the client.

## React front end

Build the front end with Vite and React Router. The minimum pages are:

| Route | Page |
|---|---|
| `/` | Post list with search box and pagination controls |
| `/posts/:id` | Post detail with comments and, for logged-in users, a comment form |
| `/posts/new` | New post form (logged-in users only) |
| `/posts/:id/edit` | Edit form, reachable only by the post's author |
| `/login`, `/register` | Account forms showing the API's validation errors next to the fields |

The navigation bar shows the logged-in username and a Log out button, or Log in and Register links. Every API call shows a loading state and handles errors visibly.

## Weekly checkpoints
![The capstone moves from API to authentication to front end to deployment](images/u12-01-capstone-timeline.png)

> The capstone moves from API to authentication to front end to deployment


| Week | Checkpoint | Demonstrate |
|---|---|---|
| 7 | Models and API with authentication, tested in Postman | All endpoints above working; a Postman collection that registers a user, logs in, creates, edits and deletes a post, adds and deletes a comment, and shows that a second user gets 403 when editing the first user's post |
| 8 | React components with sample data | Every page built as React components, displaying hard-coded sample posts and comments; routing between pages works; forms are controlled components |
| 9 | Front end connected to the API | Sample data replaced with real API calls using Axios; login stores the token and sends it in the `Authorization` header; protected pages redirect to login; CORS configured |
| 10 | Tests, deployment, GitHub | At least five passing `APITestCase` tests; back end and front end deployed; repository with README; final demonstration |

Each checkpoint is short: about ten minutes of live demonstration, plus answering two questions about your code.

## Repository and README

Use one GitHub repository with two folders, `backend/` and `frontend/`. The README must contain:

- what the application does, with the live URLs of the front end and the API;
- how to run both parts locally, step by step, from a fresh clone;
- the list of API endpoints;
- how to run the tests;
- the environment variables each part needs (names only, never real secret values);
- in a team, who built what.

Secrets such as Django's `SECRET_KEY` and database credentials must never be committed. Use environment variables and a `.env` file listed in `.gitignore`.

## Final assessment

| Criterion | Weight | What earns full marks |
|---|---|---|
| API design and implementation | 25% | All endpoints, correct status codes, nested comments, server-side ownership rules, validation |
| Authentication and permissions | 15% | Token flow end to end; owner-only edit and delete enforced by the API |
| React front end | 25% | All pages, routing, controlled forms, loading and error states, API errors shown to users |
| Automated tests | 10% | At least five meaningful tests, including one permission test and one validation test |
| Deployment | 15% | Both parts live, production settings (`DEBUG` off, allowed hosts, secrets from environment), working against a production database |
| Repository and README | 10% | Clean history with meaningful commits, complete README, no secrets in the repository |

## Rules

- Build the features listed above before adding extras. Extras such as likes, tags, images or a rich-text editor earn no marks if any required feature is missing.
- You may use documentation, tutorials and AI assistants, but you must be able to explain every line you submit. The checkpoint questions are about your own code.
- Commit at least once on every day you work, with messages that say what changed.
