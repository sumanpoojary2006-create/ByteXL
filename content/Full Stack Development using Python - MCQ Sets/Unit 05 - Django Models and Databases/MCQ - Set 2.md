# Unit 5: Django Models and Databases - Set 2

### Full Stack Development using Python - MCQ - 5.2.1

Difficulty: Easy

Topic: Why databases

Fifty students search a library catalogue while a librarian issues books. Which problem does a database solve that a shared CSV file does not?

A. CSV files cannot store book titles

B. Safe use by many users at once

C. A CSV file can hold only ten rows

D. CSV files need a separate server to open

Answer: B

Explanation: A database lets many users read and write at the same time without corrupting data, finds records quickly, and saves each change completely or not at all. A single shared file offers none of those guarantees.

### Full Stack Development using Python - MCQ - 5.2.2

Difficulty: Medium

Topic: Foreign keys in tables

A `loan` row stores `book_id = 2` and `member_id = 15`. What do these columns hold?

A. Copies of the book's and member's names

B. Row counts of the book and member tables

C. Primary keys of rows in other tables

D. Positions of the rows in this table

Answer: C

Explanation: A foreign key column holds the primary key of a row in another table. Storing the IDs links the loan to one book and one member without copying their details, so a change to a member's phone number is made in one place.

### Full Stack Development using Python - MCQ - 5.2.3

Difficulty: Medium

Topic: commit

A script using `sqlite3` inserts four books but the program exits before calling `conn.commit()`. What is in the table afterwards?

A. The books, but without their IDs

B. All four books

C. None of the four books

D. Only the first book

Answer: C

Explanation: Changes made through a connection are not permanent until commit() is called; before that they can still be rolled back. Exiting without committing discards the uncommitted inserts.

### Full Stack Development using Python - MCQ - 5.2.4

Difficulty: Easy

Topic: ORM mapping

In Django's ORM, what does one instance of a model class correspond to?

A. One table

B. One column

C. One row

D. One database

Answer: C

Explanation: A model class corresponds to a table, its fields to the columns, and each instance of the class to one row in that table. Saving a new instance inserts a new row, and deleting one removes its row.

### Full Stack Development using Python - MCQ - 5.2.5

Difficulty: Easy

Topic: Table names

A model named `Book` lives in an app named `catalogue`. What is the database table called by default?

A. `Book`

B. `catalogue_book`

C. `catalogue_books_table`

D. `catalogue.Book`

Answer: B

Explanation: Django names the table from the app name, an underscore and the model name in lower case. The Book model in the catalogue app therefore becomes the table catalogue_book, which is the name seen in sqlmigrate output and in database error messages.

### Full Stack Development using Python - MCQ - 5.2.6

Difficulty: Medium

Topic: The id field

A `Book` model declares only `title`, `author` and `copies`. What does `Book(title="The Guide", author="R. K. Narayan").id` give before and after `save()`?

A. An `AttributeError`, as `id` was not declared

B. `None`, then a number set by the database

C. `0`, then 1

D. 1 both times

Answer: B

Explanation: Django adds an auto-incrementing id primary key to every model. Before saving, the object exists only in Python and its id is None; saving inserts the row, and the database assigns the number.

### Full Stack Development using Python - MCQ - 5.2.7

Difficulty: Easy

Topic: CharField requirements

Which field definition raises an error when Django checks the model?

A. `models.IntegerField()`

B. `models.BooleanField(default=False)`

C. `models.CharField()`

D. `models.TextField()`

Answer: C

Explanation: CharField requires max_length, so leaving it out is reported as an error when the model is checked. TextField holds text of any length and needs no limit, so it suits descriptions and reviews.

### Full Stack Development using Python - MCQ - 5.2.8

Difficulty: Medium

Topic: auto_now and auto_now_add

A `Book` model has `added_on = DateTimeField(auto_now_add=True)` and `updated_on = DateTimeField(auto_now=True)`. A book is edited a week after it was created. Which value changes?

A. Only `updated_on`

B. Both values, as both are dates

C. Neither value

D. Only `added_on`

Answer: A

Explanation: auto_now_add fills the field once, when the record is first created, and leaves it alone afterwards. auto_now sets the field to the current time on every save, so only updated_on moves when the book is edited.

### Full Stack Development using Python - MCQ - 5.2.9

Difficulty: Medium

Topic: Meta ordering and __str__

The admin's book list shows `Book object (1)`, `Book object (2)` and so on. Which change shows titles instead?

A. Make `title` the primary key

B. Add `verbose_name="Title"` to the field

C. Define `__str__` returning the title

D. Add `ordering = ["title"]` in `Meta`

Answer: C

Explanation: Django uses a model's __str__ wherever it needs a label for a record, in the admin, the shell and drop-down menus. Without it, every record shows the default Book object (id). ordering only changes the sort order.

### Full Stack Development using Python - MCQ - 5.2.10

Difficulty: Hard

Topic: unique constraints

`isbn` is declared with `unique=True`. A script tries to create a second book with an existing ISBN, without calling `full_clean()`. What happens?

A. The database refuses the insert

B. The second book replaces the first one

C. Django merges the two books

D. The book is saved, as validation was skipped

Answer: A

Explanation: unique=True becomes a constraint in the database itself, so the insert fails with an IntegrityError even when Django's validation is never run. Rules like choices, by contrast, are checked only by validation.

### Full Stack Development using Python - MCQ - 5.2.11

Difficulty: Medium

Topic: Migration files

What does a migration file such as `0001_initial.py` contain?

A. The model's HTML admin forms

B. A copy of all the rows in the table

C. The SQL statements for SQLite only

D. Operations like `CreateModel`

Answer: D

Explanation: A migration is a Python file listing operations such as CreateModel and AddField. When it is applied, Django translates each operation into SQL for whichever database the project uses, SQLite or PostgreSQL.

### Full Stack Development using Python - MCQ - 5.2.12

Difficulty: Easy

Topic: Applied migrations

`showmigrations catalogue` prints `[X] 0001_initial` and `[ ] 0002_book_shelf`. What does `migrate` do now?

A. Applies only `0002_book_shelf`

B. Nothing, as one is already applied

C. Applies both, starting from `0001`

D. Deletes `0001` and applies `0002`

Answer: A

Explanation: Django records applied migrations in the django_migrations table and skips them. Only the unmarked migration, 0002_book_shelf, is run, after which it is marked as applied too.

### Full Stack Development using Python - MCQ - 5.2.13

Difficulty: Medium

Topic: Fixing a non-nullable field

A required `shelf` field is added to a table with existing rows. The librarians want old books clearly marked so they can sort them later. Which model change fits?

A. `default="UNSORTED"`

B. `null=True` on the primary key

C. `blank=True` on the field

D. Deleting the old rows first

Answer: A

Explanation: A default gives the database a value for existing rows when the column is added. A visible placeholder such as UNSORTED marks exactly which books still need a shelf, while new books can be given real shelf codes.

### Full Stack Development using Python - MCQ - 5.2.14

Difficulty: Hard

Topic: Migration chain

A new teammate starts with an empty `db.sqlite3` and runs `migrate`. The app has migrations `0001`, `0002` and `0003`. What happens?

A. An error, as the file has no tables yet

B. Only `0001` runs, the others are skipped

C. Only `0003` runs, as it is the newest

D. All three, in order

Answer: D

Explanation: Each migration lists the one it depends on, so the files form a chain. A fresh database is built by applying every migration from 0001 onwards, and it ends up with exactly the same structure as everyone else's.

### Full Stack Development using Python - MCQ - 5.2.15

Difficulty: Hard

Topic: Undoing migrations

A developer runs `migrate catalogue 0001` to undo `0002_book_shelf`, which added the `shelf` column. What happens to the shelf values already saved?

A. They are copied into the title column

B. They stay hidden until `0002` is reapplied

C. They move to a backup table

D. They are lost with the dropped column

Answer: D

Explanation: Migrating backwards runs the reverse operation of each newer migration. The reverse of AddField drops the column, so the data stored in it is deleted and does not return when the migration is applied again.

### Full Stack Development using Python - MCQ - 5.2.16

Difficulty: Easy

Topic: exclude

The catalogue has ten books, four of them Fiction. What is `Book.objects.exclude(genre="Fiction").count()`?

A. 6

B. 10

C. 4

D. 0

Answer: A

Explanation: exclude() removes the rows that match its condition. Leaving out the four Fiction books from ten leaves six, which count() returns. The count is computed by the database without loading the books.

### Full Stack Development using Python - MCQ - 5.2.17

Difficulty: Medium

Topic: first versus get

A page should show a book if a title matches, or a "not found" message otherwise, without catching exceptions. Which call fits?

A. `Book.objects.filter(title=t)[0]`

B. `Book.objects.filter(title=t).first()`

C. `Book.objects.get(title=t) or None` inside the template

D. `Book.objects.get(title=t)`

Answer: B

Explanation: first() returns the first matching object, or None when there is none, so the page can check for None. get() raises DoesNotExist when nothing matches, and indexing an empty QuerySet raises IndexError.

### Full Stack Development using Python - MCQ - 5.2.18

Difficulty: Easy

Topic: Ordering and slicing

Which expression gives the three most recently published books?

A. `Book.objects.order_by("published_year")[:3]`

B. `Book.objects.order_by("published_year")[-3:]`

C. `Book.objects.order_by("published_year").reverse()[:3][::-1]`

D. `Book.objects.order_by("-published_year")[:3]`

Answer: D

Explanation: A minus sign in order_by sorts in descending order, newest first, and slicing becomes LIMIT 3 in SQL, so only those rows are fetched. QuerySets do not support negative slicing.

### Full Stack Development using Python - MCQ - 5.2.19

Difficulty: Easy

Topic: exists

A view only needs to know whether any book has zero copies. Which call is the efficient choice?

A. `len(Book.objects.filter(copies=0)) > 0`

B. `Book.objects.filter(copies=0).count() > 0`

C. `Book.objects.filter(copies=0).exists()`

D. `list(Book.objects.all())`

Answer: C

Explanation: exists() asks the database whether at least one row matches, and the database can stop at the first match. len() loads every matching object, and count() counts them all.

### Full Stack Development using Python - MCQ - 5.2.20

Difficulty: Medium

Topic: values_list

What does `Book.objects.values_list("author", flat=True)` return for each row?

A. A one-element tuple `(author,)`

B. A full `Book` object

C. A dictionary with an `author` key

D. The author name as a plain value

Answer: D

Explanation: values_list() returns tuples of the requested fields, and flat=True with a single field unwraps each tuple into its plain value. The result is a list-like set of author names.

### Full Stack Development using Python - MCQ - 5.2.21

Difficulty: Hard

Topic: Bulk update

`Book.objects.filter(genre="Technology").update(genre="Computing")` runs on a catalogue with two technology books. What does it return, and how many queries does it use?

A. `2`, in one `UPDATE` query

B. Two updated `Book` objects

C. `2`, in two separate `UPDATE` queries

D. `None`, after saving each book

Answer: A

Explanation: update() on a QuerySet runs a single SQL UPDATE for all matching rows and returns the number of rows changed. It does not load the objects or call save() on each one, which keeps large changes fast.

### Full Stack Development using Python - MCQ - 5.2.22

Difficulty: Medium

Topic: Bulk delete

`print(Book.objects.filter(copies=0).delete())` prints `(1, {'catalogue.Book': 1})`. What does the first number mean?

A. Total rows deleted

B. The number of queries run

C. Books left in the table

D. The ID of the deleted book

Answer: A

Explanation: delete() returns a tuple: the total number of rows deleted, then a breakdown by model. Here one book matched the filter and was removed, and no other model was affected by the deletion.

### Full Stack Development using Python - MCQ - 5.2.23

Difficulty: Medium

Topic: Duplicate links

Ravi and Sana each borrowed Wings of Fire twice. A query finds members who borrowed books by Kalam using `loans__book__author__name`. Without `distinct()`, how many times does each member appear?

A. Once, as members are unique

B. Once for each book in the catalogue

C. Not at all

D. Once per matching loan

Answer: D

Explanation: Each __ step in a lookup is a join, so a member appears once for every loan row that matches. With two matching loans, each member appears twice. distinct() removes the repeated rows.

### Full Stack Development using Python - MCQ - 5.2.24

Difficulty: Hard

Topic: Querying across relationships

Which query finds books by authors from Mysuru?

A. `Book.objects.filter(city="Mysuru")`

B. `Book.objects.filter(author__city="Mysuru")`

C. `Book.objects.filter(author="Mysuru")`

D. `Author.objects.filter(city="Mysuru").books.all()`

Answer: B

Explanation: A double underscore follows the foreign key: author__city means the city field of the related author. Django writes the SQL join between the book and author tables automatically.

### Full Stack Development using Python - MCQ - 5.2.25

Difficulty: Medium

Topic: author versus author_id

A view needs only the numeric ID of a book's author. Why read `book.author_id` instead of `book.author.id`?

A. `author.id` changes after every save

B. It skips loading the author

C. `author_id` holds the author's name

D. `author.id` is always `None`

Answer: B

Explanation: The foreign key is stored as the column author_id. Using it gives the number already loaded with the book, while book.author fetches the whole author object from the database first.

### Full Stack Development using Python - MCQ - 5.2.26

Difficulty: Hard

Topic: SET_NULL

A developer writes `ForeignKey(Author, on_delete=models.SET_NULL)` without `null=True`. What is the problem?

A. Nothing; SET_NULL ignores the null option

B. The column cannot hold NULL

C. SET_NULL works only with `ManyToManyField`

D. SET_NULL deletes the books instead

Answer: B

Explanation: SET_NULL sets the foreign key to NULL when the pointed-at row is deleted, which is impossible if the column does not allow NULL. The field must also be declared with null=True.

### Full Stack Development using Python - MCQ - 5.2.27

Difficulty: Hard

Topic: Many-to-many with extra data

Members borrow books, and each borrowing needs an issue date and a return date. Which design fits?

A. A `ManyToManyField` from `Member` to `Book`

B. A `OneToOneField` from `Member` to `Book`

C. A separate `Loan` model

D. A `ForeignKey` from `Book` to `Member`

Answer: C

Explanation: When the link between two models carries data of its own, such as dates, it is modelled as a separate linking model with a foreign key to each side. A plain ManyToManyField's hidden table holds only the two IDs.

### Full Stack Development using Python - MCQ - 5.2.28

Difficulty: Medium

Topic: Admin list customisation

In `BookAdmin`, `search_fields = ["title", "author__name"]`. Searching for `kalam` finds Kalam's books. Why does it match through the author?

A. The search ignores `search_fields`

B. Titles contain the author's name

C. The admin searches every table

D. It follows the foreign key

Answer: D

Explanation: search_fields accepts the same double-underscore lookups as ORM queries. author__name tells the admin to search the related author's name, so books are matched by who wrote them.

### Full Stack Development using Python - MCQ - 5.2.29

Difficulty: Easy

Topic: Staff permissions

Counter staff should log into the admin, add loans and view books, but not delete books. What makes this possible?

A. Staff status and permissions

B. Removing `Book` from `admin.py`

C. Giving staff the `SECRET_KEY`

D. Making every staff member a superuser

Answer: A

Explanation: A user with staff status can log into the admin and sees only what their permissions allow. Django creates add, change, delete and view permissions for every model, so counter staff can be given exactly the ones they need.

### Full Stack Development using Python - MCQ - 5.2.30

Difficulty: Hard

Topic: OneToOneField

Django's built-in `User` model cannot be edited, but each user needs exactly one library profile holding a roll number. Which field on a new `Profile` model fits?

A. `ForeignKey(User, on_delete=models.CASCADE)`, so one user can hold many profiles

B. `OneToOneField(User, on_delete=models.CASCADE)`

C. `CharField` holding the username

D. `ManyToManyField(User)`

Answer: B

Explanation: A one-to-one field is a foreign key that also enforces uniqueness, so each user can have at most one profile. It is the usual way to extend a model you cannot change, such as the built-in User.
