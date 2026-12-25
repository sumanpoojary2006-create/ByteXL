## The brief from the class teacher

A class teacher wants to stop keeping her section's marks in a notebook. She needs a small web application where she can enter students through Django's admin, correct mistakes there, and open one public page that lists every student with their age and marks, highest marks first.

![Records added in the admin are read by a view and shown in a list page](images/u05-07-student-db-lab-flow.png)

> Records added in the admin are read by a view and shown in a list page

You will build a Django project with one app and one model, register it with the admin, enter the data through the admin, and write a view and template that list the students. Plan for about two hours.

## Part 1: Project and model

1. Create a project folder `student-db` with a virtual environment, install Django, and record it in `requirements.txt`.
2. Create a project named `school` in the current folder and an app named `records`, registered in `INSTALLED_APPS`.
3. In `records/models.py`, write a `Student` model:

| Field | Type and rules |
|---|---|
| `name` | Text, at most 100 characters, required |
| `age` | A whole number from 16 to 30 inclusive |
| `marks` | A whole number from 0 to 100 inclusive |

The model must also have a `__str__` method returning the name, and a `Meta` class that orders students by marks from highest to lowest, then by name A to Z.

4. Run `makemigrations` and `migrate`.

Checkpoint: `python manage.py showmigrations records` shows `[X] 0001_initial`.

## Part 2: The admin

1. Create a superuser.
2. Register `Student` in `records/admin.py` with a `ModelAdmin` that shows the columns name, age and marks, has a search box over the name, and has a filter on age.
3. Log in at `/admin/` and add these students, one at a time, through the "Add student" form. The names are invented for the exercise.

| Name | Age | Marks |
|---|---|---|
| Ananya Reddy | 19 | 88 |
| Rahul Varma | 20 | 74 |
| Fatima Begum | 19 | 91 |
| Karthik Rao | 21 | 62 |
| Sneha Iyer | 19 | 74 |
| Vikram Rao | 20 | 55 |
| Divya Nair | 20 | 97 |
| Arjun Das | 22 | 39 |

4. Try to save a ninth student, `Test Student`, with age 15 and marks 105. The form must refuse and show an error beside each of the two fields. Do not save it.

Checkpoints: the admin list shows 8 students; searching for `rao` shows 2; filtering by age 19 shows 3.

## Part 3: The student list page

1. In `records/views.py`, write a view `student_list` that fetches all students and also computes, using the ORM rather than Python loops, the number of students and the average marks.
2. Render `records/student_list.html`. The page must show:
   - an `<h1>` reading `Class Marks`;
   - a line `N students, average marks X.X`, with the average to one decimal place (use the `floatformat` filter);
   - an HTML table with a header row (Rank, Name, Age, Marks) and one row per student in the model's default ordering, where Rank is the row number starting at 1 (`forloop.counter`);
   - the word `Fail` in an extra column for any student with marks below 40, and nothing for the others.
3. Route `/students/` to the view through an app-level `records/urls.py` included from `school/urls.py`.

Checkpoints: `/students/` returns status 200 and has 8 data rows; the first row is the student with the highest marks; the two students with 74 marks appear in alphabetical order; exactly one row shows `Fail`.

## Part 4: Change through the admin, check the page

Using only the admin, change Karthik Rao's marks to 95 and delete Arjun Das. Reload `/students/`. The ranking, count and average must update without any code change.

## Build it in the Django editor

You can do this activity in the browser, with nothing to install. The project (`mysite`) and the app (`records`) already exist, and an administrator account is ready: user `admin`, password `admin12345`. Write the `Student` model and press **Run**: the migration is created and applied for you. Then continue with the admin (Part 2) and the list page (Part 3).

<!-- onecompiler-django: h05 -->
<iframe frameBorder="0" height="600" src="https://onecompiler.com/embed/django/45am3mehr" title="Django project h05" allow="clipboard-read; clipboard-write" width="100%"></iframe>
<!-- /onecompiler-django: h05 -->

## What to submit

- The project as a zip without `.venv`, including `db.sqlite3` with your 7 final students, and `requirements.txt`.
- `admin.png`: the admin student list showing your search box and age filter.
- `students.png`: the `/students/` page after Part 4.
- `notes.md`: two or three sentences explaining why the form in Part 2 step 4 refused the record, naming where each rule is defined.
