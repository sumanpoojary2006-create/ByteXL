# Unit 7: REST APIs with Django REST Framework - Set 1

### Full Stack Development using Python - MCQ - 7.1.1

Difficulty: Easy

Topic: RESTful URLs

A teammate proposes `/api/deleteBook/3/` for removing a book. Which design follows REST conventions?

A. `POST /api/books/delete/3/`

B. `DELETE /api/books/3/`

C. `DELETE /api/deleteBook/?id=3`

D. `GET /api/deleteBook/3/`

Answer: B

Explanation: REST URLs name resources with plural nouns, and the action belongs in the HTTP method. Sending DELETE to the URL of book 3 says exactly what to do with which resource, and any developer can guess it without documentation.

### Full Stack Development using Python - MCQ - 7.1.2

Difficulty: Medium

Topic: PUT versus PATCH

A React edit form sends only `{"copies": 4}` to `/api/books/3/`. Which method updates just that field, and why?

A. `POST`, which edits the existing book

B. `PATCH`, which changes only the fields sent

C. `PUT`, which merges the fields into the book

D. `PUT`, as it is the only update method

Answer: B

Explanation: PUT replaces the whole resource, so it needs every required field and treats missing ones as absent. PATCH changes only the fields included in the request, which suits edit forms that send what changed.

### Full Stack Development using Python - MCQ - 7.1.3

Difficulty: Easy

Topic: Status codes for CRUD

A `DELETE /api/books/3/` succeeds. Which status code does a well-designed API return?

A. 204 No Content

B. 404 Not Found

C. 201 Created

D. 200 OK with an empty list

Answer: A

Explanation: 204 means the request succeeded and there is nothing to send back, which fits a deletion. A following GET for the same book returns 404, because it no longer exists, which confirms the deletion worked.

### Full Stack Development using Python - MCQ - 7.1.4

Difficulty: Medium

Topic: 400 errors

A client posts a book with an empty title and a negative copy count. What should a good API return?

A. 404, as no book matches the data

B. 400 with field-by-field error messages

C. 500, since the data caused an exception

D. 200, with the invalid fields set to defaults

Answer: B

Explanation: Invalid data is the client's mistake, so the API answers 400 Bad Request. A JSON body naming each bad field and its problem lets the front end show every message next to the right input in one pass.

### Full Stack Development using Python - MCQ - 7.1.5

Difficulty: Medium

Topic: Statelessness

Why does a mobile app send its token on every API request instead of logging in once?

A. Tokens expire after each request

B. The server keeps no client memory

C. Headers are lost on mobile networks

D. Each request goes to a new database

Answer: B

Explanation: A REST API is stateless: every request must carry everything the server needs, including who the client is. Sending the token each time lets any server answer any request, which is what allows APIs to scale.

### Full Stack Development using Python - MCQ - 7.1.6

Difficulty: Easy

Topic: Serializer purpose

What job does a DRF serializer do in an API?

A. Routes URLs to the right API view

B. Stores tokens for logged-in users

C. Renders HTML pages for each model

D. Translates models and JSON

Answer: D

Explanation: A serializer translates in both directions: model instances into dictionaries ready for JSON, and incoming data into validated Python values that can be saved. It plays the role for JSON that a form plays for HTML.

### Full Stack Development using Python - MCQ - 7.1.7

Difficulty: Medium

Topic: SerializerMethodField

A book list should include `"available": true` when copies are above zero, without storing a new column. What fits?

A. A `CharField` with `default="true"`

B. A new `available` field on the model

C. A `SerializerMethodField`

D. A filter on the view's queryset

Answer: C

Explanation: SerializerMethodField adds a computed value to the output. DRF calls the method named get_available with each object and puts the result in the JSON, so derived values are exposed without being stored.

### Full Stack Development using Python - MCQ - 7.1.8

Difficulty: Hard

Topic: Deserializing with relations

A serializer receives `{"title": "Mr. Sampath", "author": 1, ...}` and `is_valid()` returns `True`. What is `validated_data["author"]`?

A. The integer `1`

B. The string `"1"`

C. A dictionary of the author's fields

D. The `Author` object with ID 1

Answer: D

Explanation: The related field looks up the ID during validation and checks that the author exists. validated_data therefore holds the Author object itself, ready to be passed to create when save() runs.

### Full Stack Development using Python - MCQ - 7.1.9

Difficulty: Hard

Topic: partial updates

`BookSerializer(book, data={"copies": 6})` fails validation, but the same call with `partial=True` succeeds. Why?

A. `partial=True` skips all validation

B. `partial=True` creates a new book instead

C. Integers need `partial=True` to be read

D. Full updates need every field

Answer: D

Explanation: Passing an instance with data performs a full update, which requires every required field, as PUT does. partial=True validates and changes only the fields sent, which is what a PATCH request needs.

### Full Stack Development using Python - MCQ - 7.1.10

Difficulty: Medium

Topic: Representing relations

A book list shows `"author": 2`, and the app needs only the author's name beside each title. Which field addition fits?

A. `author = serializers.ListField()`

B. A second request per book for its author

C. `CharField(source="author.name", read_only=True)`

D. `IntegerField(source="author")` plus a lookup in every client

Answer: C

Explanation: source tells a serializer field where to get its value, and a dotted path follows the relationship. author.name gives the name directly in each book, so the app needs no extra requests.

### Full Stack Development using Python - MCQ - 7.1.11

Difficulty: Medium

Topic: Read nested, write by ID

A book serializer nests `author = AuthorSerializer(read_only=True)`. How should clients say which author a new book belongs to?

A. A write-only `author_id` field with `source="author"`

B. Make the nested serializer writable by default

C. Send the full author object to create it

D. Set the author in the URL as `/books/2/` when posting the new book

Answer: A

Explanation: Nested serializers are read-only so that creating a book does not create or edit its author. A separate write-only author_id field, mapped onto the same model field with source, accepts an ID for input while the nested object appears in output.

### Full Stack Development using Python - MCQ - 7.1.12

Difficulty: Hard

Topic: N+1 queries

A list endpoint nests each book's author, and query counts grow with every book added. Which queryset change keeps the count steady?

A. `Book.objects.prefetch_related("title")`

B. `Book.objects.order_by("author")`

C. `Book.objects.all().distinct()`

D. `Book.objects.select_related("author")`

Answer: D

Explanation: Accessing book.author for each book runs one query per book, the N+1 problem. select_related fetches each book's author in the same query with a SQL join, so the number of queries no longer grows with the list.

### Full Stack Development using Python - MCQ - 7.1.13

Difficulty: Easy

Topic: @api_view

A function view is decorated with `@api_view(["GET", "POST"])`. A client sends `PUT`. What happens?

A. 405 Method Not Allowed

B. The `POST` branch runs instead

C. 500, as the view has no `PUT` branch

D. 200 with an empty body

Answer: A

Explanation: @api_view lists the methods the view accepts. DRF answers any other method with 405 Method Not Allowed itself, before the function body runs, so the view never has to handle the unlisted method.

### Full Stack Development using Python - MCQ - 7.1.14

Difficulty: Medium

Topic: raise_exception

What does `serializer.is_valid(raise_exception=True)` do when the data is invalid?

A. Raises a 500 server error

B. Saves the valid fields only

C. Sends a 400 with the errors

D. Returns `False` for the view to check

Answer: C

Explanation: With raise_exception=True, DRF stops the view and sends a 400 response containing the serializer's errors. It replaces the usual if and else around is_valid(), keeping the view short.

### Full Stack Development using Python - MCQ - 7.1.15

Difficulty: Medium

Topic: Generic views

Which generic view supports GET, PUT, PATCH and DELETE on a single object?

A. `ListCreateAPIView`

B. `RetrieveAPIView`

C. `RetrieveUpdateDestroyAPIView`

D. `RetrieveUpdateAPIView` with `DestroyModelMixin`

Answer: C

Explanation: Each generic view name lists the operations it offers. RetrieveUpdateDestroyAPIView retrieves with GET, updates with PUT and PATCH, and deletes with DELETE, which is what a single-object URL usually needs.

### Full Stack Development using Python - MCQ - 7.1.16

Difficulty: Hard

Topic: perform_create

A review endpoint must record the signed-in user as the reviewer, whatever the client sends. Which pair of choices achieves it?

A. Read-only field, set on save

B. A default reviewer ID in the model

C. Read `reviewer` from the query string

D. A writable `reviewer` the client must fill in

Answer: A

Explanation: A read-only field ignores any value the client sends, and perform_create calls serializer.save(reviewer=self.request.user). The review is always recorded under the user who actually authenticated.

### Full Stack Development using Python - MCQ - 7.1.17

Difficulty: Easy

Topic: Routers

`router.register("books", BookViewSet)` is added with a `DefaultRouter`. Which URLs are generated?

A. Only `books/<pk>/`

B. `books/` and `books/<pk>/`

C. One URL per action, such as `books/create/`

D. Only `books/`

Answer: B

Explanation: A router builds a list URL and a detail URL for each registered viewset and maps each HTTP method to an action. DefaultRouter also adds an API root listing every registered resource.

### Full Stack Development using Python - MCQ - 7.1.18

Difficulty: Medium

Topic: @action

A library needs `POST /api/books/3/issue/`. Which code adds it to a `ModelViewSet`?

A. `@action(detail=True, methods=["post"])`

B. `@action(detail=False)` on a method named `issue`

C. An `issue` field on the serializer

D. A new `path()` entry pointing at the viewset

Answer: A

Explanation: @action adds a custom endpoint, and the router generates its URL from the method name. detail=True makes the action work on one object, giving books/<pk>/issue/, and methods limits it to POST requests.

### Full Stack Development using Python - MCQ - 7.1.19

Difficulty: Easy

Topic: Filtering and search

A client requests `/api/books/?search=narayan` against a viewset with `search_fields = ["title", "author__name"]`. Which books are returned?

A. Only books titled exactly `narayan`

B. All books, as search is case-sensitive

C. Only books by an author named exactly Narayan

D. Books whose title or author contains it

Answer: D

Explanation: SearchFilter looks for the term in every listed field, case-insensitively, and returns items matching any of them. author__name follows the relationship, so a search for an author's name finds their books.

### Full Stack Development using Python - MCQ - 7.1.20

Difficulty: Hard

Topic: 401 versus 403

Ravi, signed in with a valid token, tries to edit Meera's review and is refused. An anonymous client trying to post a review is also refused. Which codes apply?

A. Both 403

B. Ravi 401; anonymous 403

C. Ravi 403; anonymous 401

D. Both 401, as neither may write reviews

Answer: C

Explanation: 401 means no valid credentials were sent, so the server does not know who is asking. 403 means the server knows the user but they are not allowed to do this, as with Ravi editing someone else's review.
