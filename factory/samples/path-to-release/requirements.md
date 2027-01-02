# Requirements: team task tracker

Build a small web application in which teams keep projects, tasks and comments. It has an interface for programs (the API), a web page for people, and a PostgreSQL database. Release it as a container image that its own pipeline makes.

Every point below counts. Names, addresses, fields, codes and labels must be exactly as written, because other programs depend on them.

## 1. Technology

- Python 3.13, FastAPI, SQLAlchemy with Alembic for changes to the database, psycopg 3, and Jinja2 for the web page. PostgreSQL 18. Other open source libraries are allowed.
- One program with one module for each part: accounts, projects, tasks, comments, search, activity and web. import-linter enforces the borders: a part uses another one only through its public functions, and there are no circles.
- All code has type hints and passes `mypy --strict`. It also passes `ruff check` and `ruff format --check`.
- Tests run with pytest against a real PostgreSQL.

## 2. Release

- **R2.1** A `Dockerfile` in the main folder builds the image. The container listens on port 8000. Its only required setting is the environment variable `DATABASE_URL`, such as `postgresql://user:password@host:5432/name`.
- **R2.2** At the start the container brings the database up to date by itself. Starting again on the same database keeps all data. Two containers may start at the same moment on the same empty database.
- **R2.3** If the database can't be reached at the start, the container keeps trying for at least 60 seconds and then works.
- **R2.4** `GET /healthz` needs no sign-in. It answers 200 with `{"status": "ok"}` when the database answers, and 503 with `{"status": "unavailable"}` within 5 seconds when it does not. After the database is back, it answers 200 again without a restart.
- **R2.5** The program in the container does not run as root. After a stop signal (SIGTERM) it ends by itself within 10 seconds.
- **R2.6** The file `.github/workflows/release.yml` runs at every push. It runs all checks of section 1, builds the image, starts it with an empty database, checks `/healthz`, and only then stores the image, saved with `docker save` as `image.tar`, as a build artifact with the name `release-image`.
- **R2.7** A `README.md` says how to start the application, run the checks and release.

## 3. Rules for the whole API

- **R3.1** All addresses of the API start with `/api`. Bodies and answers are JSON. An answer with status 204 has no body.
- **R3.2** An error answers `{"error": {"code": "...", "message": "..."}}`. The message is a sentence for people. The codes are:

| Status | Code | When |
|---|---|---|
| 401 | `not_signed_in` | No token, or one that is not valid |
| 404 | `not_found` | It does not exist, or the user is not a member of its project. Also for an id that is not a number |
| 403 | `forbidden` | The user is a member, but the role does not allow it |
| 422 | `invalid_input` | A field or parameter is missing, wrong or unknown |
| 409 | a code given below | The request is valid, but does not fit the present state |
| 405 | `method_not_allowed` | The address exists, but not for this method |
| 413 | `too_large` | The body is larger than 1 MB |

- **R3.3** If several apply, the first in this order counts: 401, 404, 403, 422, 409.
- **R3.4** Spaces at both ends of a text are removed before it is checked and stored, except in passwords. Lengths are counted in characters. Unknown fields in a body are refused.
- **R3.5** Ids are whole numbers. Times are in UTC in the form `2027-01-31T09:30:00Z`, with or without parts of a second. Days have the form `2027-01-31`.
- **R3.6** A request that fails changes nothing at all.
- **R3.7** Lists answer `{"items": [...], "next_cursor": "..."}`. `limit` is from 1 to 100 and is 20 if missing. `next_cursor` is `null` on the last page. Otherwise it is given as `cursor` to get the next page, with the same other parameters. Going through all pages shows each entry exactly once, also when new entries are added meanwhile. A `cursor` that was not handed out is invalid input.

## 4. Accounts

A **user** is `{"id", "email", "name"}`. No answer ever contains a password.

- **R4.1** `POST /api/register` with `email`, `name` and `password` answers 201 with the user. The name has 1 to 100 characters, the password 10 to 200. The email has one `@` with text on both sides, no spaces, and at most 200 characters. It is stored in lower case. If it is taken, in any case of letters: 409 `email_taken`.
- **R4.2** `POST /api/login` with `email` and `password` answers 200 with `{"token", "user"}`. A wrong password and an unknown email give the same answer: 401 with the code `bad_credentials` and the same message.
- **R4.3** Requests carry the token in the header `Authorization: Bearer TOKEN`. Tokens still work after the application was restarted. Without use for 7 days they stop working.
- **R4.4** `POST /api/logout` answers 204 and ends this token only. Other tokens of the same user still work.
- **R4.5** `GET /api/me` answers the user who is signed in.
- **R4.6** After 5 failed sign-ins for one email within 15 minutes, every further try for it answers 429 with the code `too_many_attempts`, also with the right password. Other emails are not affected. This holds for unknown emails too, and across several containers.
- **R4.7** Neither passwords nor tokens can be read in the database or in the log.

## 5. Projects and members

A **project** is `{"id", "name", "description", "archived", "role", "created_at"}`. `role` is the role of the user who asks: `owner`, `member` or `viewer`.

- **R5.1** `POST /api/projects` with `name` (1 to 100 characters) and optionally `description` (at most 2,000, empty if missing) answers 201. Whoever creates it is its owner. A project always has exactly one owner.
- **R5.2** `GET /api/projects` lists the projects the user belongs to, ordered by name without regard to upper and lower case, then by id. This list and the list of members have no pages: they answer `{"items": [...]}`.
- **R5.3** `GET /api/projects/{id}` answers one project.
- **R5.4** `PATCH /api/projects/{id}` changes `name`, `description` and `archived`. Only the owner may.
- **R5.5** In an archived project everything can be read. Every change to its tasks, comments or members, and to its name and description, answers 409 `project_archived`, unless the same request sets `archived` to `false`.
- **R5.6** `DELETE /api/projects/{id}` answers 204 and removes the project with everything in it. Only the owner may.
- **R5.7** `GET /api/projects/{id}/members` lists `{"user", "role"}`, the owner first, then by name without regard to upper and lower case, then by id.
- **R5.8** `POST /api/projects/{id}/members` with `email` and `role` (`member` or `viewer`) answers 201 with `{"user", "role"}`. Only the owner may. The email counts in any case of letters. Nobody has this email: 422 `invalid_input`. Already in the project: 409 `already_member`.
- **R5.9** `DELETE /api/projects/{id}/members/{user_id}` answers 204. The owner may remove others, and everybody else may remove only themselves. The owner can't be removed: 409 `owner_must_stay`. Tasks that were assigned to the removed person are then assigned to nobody, and their version goes up by one.
- **R5.10** Viewers read everything and change nothing, except that they may leave.

## 6. Tasks

A **task** is `{"id", "project_id", "number", "title", "description", "status", "assignee_id", "due_date", "labels", "version", "comment_count", "created_by", "created_at", "updated_at"}`. `created_by` is the id of a user.

- **R6.1** `POST /api/projects/{id}/tasks` with `title` (1 to 200 characters) and optionally `description` (at most 5,000), `assignee_id`, `due_date` and `labels` answers 201. A new task has the status `todo` and version 1. What is missing is empty text, `null` or an empty list.
- **R6.2** Tasks are numbered in each project: 1, 2, 3 and so on. There are no gaps and no doubles, also when many are created at the same moment. The number of a deleted task is never used again.
- **R6.3** The assignee must be the owner or a member of the project, and not a viewer. Otherwise it is invalid input.
- **R6.4** A task has at most 10 labels of 1 to 30 characters. They are stored in lower case, each once, in alphabetical order.
- **R6.5** `GET /api/tasks/{id}` answers one task.
- **R6.6** `PATCH /api/tasks/{id}` changes `title`, `description`, `status`, `assignee_id`, `due_date` and `labels`. It must carry the `version` that the user saw. If the task has another version by now: 409 `version_conflict`. If two people change the same version at the same moment, exactly one succeeds.
- **R6.7** A change raises the version by one and sets `updated_at`. If all values are the same as before, it answers 200, and version, `updated_at` and activity stay as they are. Comments do not change the version or `updated_at`.
- **R6.8** The status moves only like this: `todo` to `in_progress`; `in_progress` to `todo` or `review`; `review` to `in_progress` or `done`; `done` to `todo`. Other moves answer 409 `bad_transition`.
- **R6.9** `DELETE /api/tasks/{id}` answers 204 and removes the task with its comments. The owner of the project and the member who created the task may do this.
- **R6.10** `GET /api/projects/{id}/tasks` lists tasks in pages (R3.7). Filters can be combined: `status`, `assignee_id` (an id or `none`), `label` (given several times: the task has all of them), and `overdue=true` (due before today in UTC, and not `done`).
- **R6.11** `sort` is `number`, `due_date` or `updated_at`, with `-` in front for the other direction. It is `number` if missing. Tasks without a due date come last in both directions. Equal values are ordered by number, upwards.

## 7. Comments

A **comment** is `{"id", "task_id", "author", "text", "created_at", "edited_at"}`. `author` is `{"id", "name"}`, and `edited_at` is `null` until the first change.

- **R7.1** `POST /api/tasks/{id}/comments` with `text` (1 to 5,000 characters) answers 201. The owner and members may.
- **R7.2** `GET /api/tasks/{id}/comments` lists them in pages (R3.7), the oldest first.
- **R7.3** `PATCH /api/comments/{id}` with `text` is for the author only, and only while the author may write in the project.
- **R7.4** `DELETE /api/comments/{id}` answers 204. The author and the owner of the project may.
- **R7.5** Comments of a person who left the project stay, with the name.

## 8. Search

- **R8.1** `GET /api/search?q=...` finds tasks in all projects of the user, and in no others. With `project_id` it looks in that project only. It answers pages (R3.7) of `{"task", "matched_in"}`.
- **R8.2** A word is an unbroken row of letters and digits, in any language. Everything else only separates words. A search without any word is invalid input.
- **R8.3** A task is found if each word of the search is the beginning of a word in its title, its description or one of its comments. The words may be in different places. Upper and lower case make no difference.
- **R8.4** `matched_in` lists the places where at least one word was found, in this order: `title`, `description`, `comments`.
- **R8.5** Tasks whose title alone holds all words come first. Within both groups the one with the latest `updated_at` comes first, then the higher id.
- **R8.6** Changes, deleted tasks and deleted comments show in the next search.

## 9. Activity

- **R9.1** `GET /api/projects/{id}/activity` lists in pages (R3.7), the newest first: `{"id", "at", "actor", "action", "task_id", "task_number", "changes"}`. `actor` is `{"id", "name"}`. The two task fields are `null` if no task is concerned.
- **R9.2** Each successful change writes exactly one entry, in the same step as the change itself. The actions are `project_created`, `project_updated`, `member_added`, `member_removed`, `task_created`, `task_updated`, `task_deleted`, `comment_added`, `comment_edited` and `comment_deleted`. A request that fails, or changes nothing, writes none.
- **R9.3** For `project_updated` and `task_updated`, `changes` holds each changed field with its old and new value, such as `{"status": {"from": "todo", "to": "in_progress"}}`, and no other field. `version` and `updated_at` are not listed. For all other actions it is `{}`.
- **R9.4** Entries stay when their task is deleted. Nobody can change or delete one: other methods answer 405.

## 10. Web page

People can do their daily work in a browser without the API. Fields are found by their visible label and buttons by their text.

- **R10.1** `/register` has the fields "Name", "Email" and "Password" and the button "Create account". It signs the person in and leads to `/`. `/login` has "Email", "Password" and "Sign in". Who is not signed in is led from any other page to `/login`.
- **R10.2** `/` lists the projects as links with their name, and has the field "Project name" with the button "Create project", which leads to the new project.
- **R10.3** `/projects/{id}` shows the name as a heading and each task as a link with its title. It has the field "Task title" with the button "Add task". A viewer does not see these two, and neither does anybody in an archived project.
- **R10.4** `/tasks/{id}` shows the title as a heading, the description, the comments with their authors, a field "Status" to choose from with the button "Save status", and a field "Comment" with the button "Add comment". The choice offers the present status and those it may move to.
- **R10.5** Every page for people who are signed in has the field "Search", which leads to a page with the found tasks as links, and the button "Sign out".
- **R10.6** `/projects/{id}/activity` shows the activity, the newest first, each with the name of the person and the title or number of the task.
- **R10.7** If something goes wrong, the page says so in an element with `role="alert"`, and what the person typed is still there, except passwords.
- **R10.8** Text from people is always shown as text. HTML or scripts in it never take effect.
- **R10.9** The sign-in of the browser is kept in a cookie with `HttpOnly` and `SameSite=Lax` or `Strict`. A form sent from another website changes nothing.
- **R10.10** What is done on the page follows the same rules as the API and writes the same activity.

## 11. Log

- **R11.1** The container writes its log to the standard output, one JSON object in each line.
- **R11.2** Each request gives one line with `time`, `level`, `method`, `path`, `status`, `duration_ms` and `request_id`. `path` is without the part after `?`.
- **R11.3** Each answer has the header `X-Request-ID` with the same value as in the log. If the request brought one of 1 to 64 letters, digits or dashes, that one is used.
