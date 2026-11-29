# Unit 5: Django Models and Databases - Set 1

### Full Stack Development using Python - MCQ - 5.1.1

Difficulty: Easy

Topic: Primary keys

A library table has books with IDs 1, 2 and 3. Book 2 is deleted, and then a new book is added. Which ID does the database give the new book?

A. 4

B. 3

C. 1

D. 2

Answer: A

Explanation: An automatic primary key is never chosen by hand and never reused. The database keeps counting from the highest value it has issued, so the next book gets 4 even though 2 is now free.

### Full Stack Development using Python - MCQ - 5.1.2

Difficulty: Medium

Topic: SQL injection

A search script builds its query with an f-string: `f"SELECT * FROM book WHERE author = '{name}'"`. Why is this dangerous?

A. f-strings are slower than placeholders

B. The query returns rows in a random order every time

C. Quotes in the input can change the query

D. SQLite cannot read queries made with f-strings

Answer: C

Explanation: Pasting user input into SQL text lets input that contains quote marks end the string early and add SQL of its own, which is called SQL injection. Passing values separately with ? placeholders, as the ORM does, keeps input as data.

### Full Stack Development using Python - MCQ - 5.1.3

Difficulty: Medium

Topic: Schema constraints

A `book` table declares `title TEXT NOT NULL`. A Python script inserts a row without a title. What happens?

A. The database refuses the row

B. The row is saved and the title is set later

C. Python raises a `NameError` before the insert

D. The row is saved with an empty title

Answer: A

Explanation: NOT NULL is a rule in the schema, enforced by the database itself. Any attempt to insert a row with no title is refused with an IntegrityError, whichever program tries it, and the table is left unchanged.

### Full Stack Development using Python - MCQ - 5.1.4

Difficulty: Easy

Topic: SQLite versus a database server

Why is SQLite Django's default database during development?

A. It handles many simultaneous writers best

B. It stores data in the project's CSV files

C. It is one file with no server

D. It is the only database Django supports

Answer: C

Explanation: SQLite keeps every table in a single file, db.sqlite3, which Python reads and writes directly. There is nothing to install or start, so it suits learning and development, while busy production sites usually use a database server such as PostgreSQL.

### Full Stack Development using Python - MCQ - 5.1.5

Difficulty: Medium

Topic: Money fields

A canteen app stores prices with `FloatField`. After thousands of orders, daily totals are off by a few paise. Which field should the price use?

A. `DecimalField`

B. `CharField(max_length=10)`

C. `FloatField(null=True)`

D. `IntegerField` with `default=0`

Answer: A

Explanation: Floating-point numbers cannot represent most decimal fractions exactly, so small errors pile up when many amounts are added. DecimalField stores exact decimal values and is the right type for prices, fees and balances.

### Full Stack Development using Python - MCQ - 5.1.6

Difficulty: Hard

Topic: null versus blank

A `Book` model needs an optional `published_year` (a number) and an optional `summary` (text). Which options follow Django's convention?

A. Both: `blank=True` only

B. Year: `null=True, blank=True`; summary: `blank=True`

C. Year: `blank=True`; summary: `null=True, blank=True`

D. Both: `null=True` only, since either may be missing from the form

Answer: B

Explanation: blank controls whether a form may leave the field empty, and null whether the database column may hold NULL. Text fields use blank=True alone and store an empty string. A number has no empty-string form, so it needs null=True as well.

### Full Stack Development using Python - MCQ - 5.1.7

Difficulty: Medium

Topic: Choices

```python
genre = models.CharField(max_length=3, choices=Genre.choices, default=Genre.FICTION)
```

with `BIOGRAPHY = "BIO", "Biography"`. For a biography, what is stored, and what does `book.get_genre_display()` return?

A. `"Biography"` and `"BIO"`

B. `"Biography"` both times

C. `"BIO"` and `"Biography"`

D. `"BIO"` both times, as labels exist only in the admin

Answer: C

Explanation: The first value in each choice pair is what is stored in the database, and the second is the human-readable label. get_genre_display() turns the stored code into its label for display.

### Full Stack Development using Python - MCQ - 5.1.8

Difficulty: Hard

Topic: Validation versus database rules

A script creates `Book(isbn="12345", title="", genre="XYZ")` and calls `save()`. The title and genre are invalid by the model's rules, yet the row is saved. Why?

A. The database ignores fields with choices

B. Invalid values are saved as NULL

C. `save()` fixes invalid values automatically

D. A bare `save()` does not run validation

Answer: D

Explanation: Rules such as blank and choices are checked by Django's validation, which runs automatically in forms and the admin but not on save(). Calling full_clean() before saving raises a ValidationError listing every problem.

### Full Stack Development using Python - MCQ - 5.1.9

Difficulty: Easy

Topic: makemigrations versus migrate

A developer adds a field to a model and runs `makemigrations`, but the page still fails with `no such column`. What step is missing?

A. `python manage.py makemigrations` again

B. `python manage.py runserver --reload`

C. `python manage.py check`

D. `python manage.py migrate`

Answer: D

Explanation: makemigrations only writes a migration file describing the change; it does not touch the database. migrate applies pending migrations, running the SQL that adds the column.

### Full Stack Development using Python - MCQ - 5.1.10

Difficulty: Medium

Topic: Adding a required field

A `Book` table already holds 400 rows. A developer adds `shelf = models.CharField(max_length=10)` with no default. What does `makemigrations` do?

A. Deletes the old rows to add the column

B. Adds the column only to new rows

C. Stops and asks what old rows should get

D. Adds the column and leaves old rows NULL

Answer: C

Explanation: A required column with no default cannot be added to a table that already has rows, because the existing rows would have nothing to put in it. Django stops and asks for a one-off default, or for the model to be given a default or made optional.

### Full Stack Development using Python - MCQ - 5.1.11

Difficulty: Medium

Topic: Committing migrations

A student commits a model change but not the migration file it generated. A teammate pulls the code and the book page fails with `no such column: catalogue_book.shelf`. What fixes it for the whole team?

A. Each teammate deletes `db.sqlite3` and restarts

B. Commit the migration file

C. Remove the field from the teammate's model

D. Each teammate edits the table by hand

Answer: B

Explanation: Migration files are how a model change reaches every database. Once the file is committed, each teammate runs migrate and their database gains the same column, so the code and every copy of the database agree.

### Full Stack Development using Python - MCQ - 5.1.12

Difficulty: Medium

Topic: Lazy QuerySets

```python
query = Book.objects.filter(genre="Fiction")
query = query.exclude(copies=0)
query = query.order_by("published_year")
print(list(query))
```

How many SQL queries reach the database?

A. One

B. Four

C. Three

D. None

Answer: A

Explanation: Building a QuerySet does not touch the database; each method returns a new QuerySet with one more condition. The SQL runs only when the results are needed, here at list(query), as a single statement.

### Full Stack Development using Python - MCQ - 5.1.13

Difficulty: Medium

Topic: get versus filter

A detail page runs `Book.objects.get(author="R. K. Narayan")`, and the catalogue has two Narayan books. What happens?

A. `DoesNotExist` is raised

B. `MultipleObjectsReturned` is raised

C. A QuerySet of both books is returned

D. The first matching book is returned

Answer: B

Explanation: get() expects exactly one match. With two matching rows it raises MultipleObjectsReturned instead of silently picking one, which would hide a bug. Detail pages normally call get() with the primary key.

### Full Stack Development using Python - MCQ - 5.1.14

Difficulty: Easy

Topic: Field lookups

A search box should find "India After Gandhi" when the user types `india`. Which filter fits?

A. `title__icontains="india"`

B. `title__startswith="India"`

C. `title__in=["india"]`

D. `title="india"`

Answer: A

Explanation: The double underscore selects a lookup. icontains matches the text anywhere in the field and ignores capital letters, which suits search boxes because users do not type with consistent capitals.

### Full Stack Development using Python - MCQ - 5.1.15

Difficulty: Hard

Topic: Combining conditions with Q

A search must match books whose title or author contains the search term `q`. Which query does this?

A. `filter(title__icontains=q, author__icontains=q)`

B. `filter(title__icontains=q).filter(author__icontains=q)`

C. `filter(Q(title__icontains=q) | Q(author__icontains=q))`

D. `exclude(title__icontains=q).exclude(author__icontains=q)`

Answer: C

Explanation: Conditions inside one filter() call, or in chained filter() calls, are joined with AND, so both would have to match. Wrapping each condition in a Q object and combining them with | joins them with OR.

### Full Stack Development using Python - MCQ - 5.1.16

Difficulty: Hard

Topic: Aggregation in the database

A dashboard needs the number of books in each genre. Which approach keeps the work inside the database?

A. Loop over `Book.objects.all()` and count in a dictionary

B. `Book.objects.aggregate(Count("genre"))` per genre

C. `Book.objects.count()` once per book

D. `values("genre").annotate(n=Count("id"))`

Answer: D

Explanation: values("genre") groups the rows by genre and annotate(Count("id")) counts each group, like SQL's GROUP BY. The database returns one row per genre instead of every book being loaded into Python and counted in a loop.

### Full Stack Development using Python - MCQ - 5.1.17

Difficulty: Easy

Topic: ForeignKey placement

One author writes many books. Where is the `ForeignKey` declared?

A. In a third model created for every link

B. On `Book`, pointing at `Author`

C. On `Author`, pointing at `Book`

D. On both models, pointing at each other

Answer: B

Explanation: A one-to-many relationship is declared on the many side. Each book holds the ID of its one author in an author_id column, while an author needs no column for its books. The author can still reach its books through a reverse accessor.

### Full Stack Development using Python - MCQ - 5.1.18

Difficulty: Medium

Topic: Reverse accessors

`Book.author` is declared as `ForeignKey(Author, on_delete=models.PROTECT, related_name="books")`. How do you get all books by the author object `narayan`?

A. `narayan.book_set.all()`

B. `narayan.author.books`

C. `Book.objects.get(author=narayan)`

D. `narayan.books.all()`

Answer: D

Explanation: related_name names the reverse accessor on the model being pointed at. narayan.books is a manager limited to that author's books, so .all() returns them. Without related_name the accessor would have been book_set.

### Full Stack Development using Python - MCQ - 5.1.19

Difficulty: Hard

Topic: on_delete choices

In a library, deleting a member should remove their loans, and deleting an author who still has books should be refused. Which pair of `on_delete` rules fits?

A. Both CASCADE, as related rows should always follow

B. Both SET_NULL, with `null=True` on each field

C. Member: PROTECT; author: CASCADE

D. Member: CASCADE; author: PROTECT

Answer: D

Explanation: CASCADE deletes the rows that point at a deleted row, so a member's loans go with the member. PROTECT refuses the deletion while rows still point at it, so an author with books on the shelf cannot be removed by mistake.

### Full Stack Development using Python - MCQ - 5.1.20

Difficulty: Easy

Topic: Registering with the admin

A student creates a superuser and opens `/admin/`, but the `Book` model is not listed. What is missing?

A. Adding `admin/` to the app's `urls.py`

B. `admin.site.register(Book)` in `admin.py`

C. A `migrate` run after creating the superuser

D. A `__str__` method on `Book`

Answer: B

Explanation: The admin shows a model only after it has been registered in the app's admin.py. A single admin.site.register(Book) line adds list, add and edit pages for books. Creating a superuser only provides the login.
