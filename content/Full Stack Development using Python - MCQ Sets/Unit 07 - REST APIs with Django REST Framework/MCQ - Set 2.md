# Unit 7: REST APIs with Django REST Framework - Set 2

### Full Stack Development using Python - MCQ - 7.2.1

Difficulty: Easy

Topic: APIs versus HTML views

A college library adds an Android app and a kiosk. Why does it build a web API rather than more HTML pages?

A. The clients want data, not pages

B. HTML pages cannot show book titles

C. APIs need no database

D. Android cannot send HTTP requests

Answer: A

Explanation: An API exposes the application's data, usually as JSON, through URLs that any client can call. Each client then displays the data in its own way, instead of receiving server-built HTML.

### Full Stack Development using Python - MCQ - 7.2.2

Difficulty: Easy

Topic: Collection versus item URLs

Which request creates a new book?

A. `POST /api/books/3/`

B. `GET /api/books/new/`

C. `POST /api/books/`

D. `PUT /api/books/`

Answer: C

Explanation: New items are created by sending POST to the collection URL. The server assigns the new book's ID and returns 201 Created with the book, including that ID. POST to an item URL is not used for creation.

### Full Stack Development using Python - MCQ - 7.2.3

Difficulty: Medium

Topic: 405 on collections

A client sends `DELETE /api/books/` to an API that allows deleting only single books. What should it get back?

A. 204 No Content

B. 405 Method Not Allowed

C. 400 Bad Request with a list of book IDs

D. 404 Not Found

Answer: B

Explanation: 405 says the URL exists but does not support this method. The response's Allow header lists the methods it does accept, which helps the client see what went wrong and which requests would work.

### Full Stack Development using Python - MCQ - 7.2.4

Difficulty: Medium

Topic: Content-Type for JSON bodies

A client posts JSON but forgets to declare its format, so it is sent as plain text. DRF replies `415 Unsupported Media Type`. Which header was missing?

A. `Accept: application/json`

B. `Accept: application/json; charset=utf-8`

C. `Authorization: Token ...`

D. `Content-Type: application/json`

Answer: D

Explanation: Content-Type tells the server how to read the request body. Without application/json, DRF cannot parse the body as JSON and refuses it with 415. Accept is about the format the client wants back.

### Full Stack Development using Python - MCQ - 7.2.5

Difficulty: Hard

Topic: API contracts

An Android app in students' phones reads `published_year`. A developer renames the field to `year` in the API. What happens?

A. Existing apps break until updated

B. DRF keeps both names for old clients

C. Only new books show the change

D. Apps adapt automatically to the new name

Answer: A

Explanation: An API is a contract with every client that uses it. Clients already installed still look for published_year and find nothing, so they break. This is why field names are chosen carefully and APIs are versioned once others depend on them.

### Full Stack Development using Python - MCQ - 7.2.6

Difficulty: Easy

Topic: Browsable API

A developer opens `http://127.0.0.1:8000/api/books/` in a browser and sees an HTML page with forms. Why not raw JSON?

A. The view has a template for books

B. DRF picks HTML for browsers

C. The API is broken and returns HTML

D. Browsers convert JSON to HTML

Answer: B

Explanation: DRF chooses the response format from the request's Accept header. A browser asks for HTML, so DRF returns its browsable API page showing the JSON with forms for trying requests.

### Full Stack Development using Python - MCQ - 7.2.7

Difficulty: Medium

Topic: ModelSerializer fields

Why list `fields = ["id", "title", "author"]` explicitly in a `ModelSerializer` instead of `"__all__"`?

A. Explicit lists make the API run faster

B. No accidental exposure

C. `"__all__"` is not accepted by DRF

D. `"__all__"` hides the `id` field

Answer: B

Explanation: With __all__, any field added to the model afterwards appears in the API automatically, possibly exposing or accepting data it should not. An explicit list keeps the API's shape under the developer's control.

### Full Stack Development using Python - MCQ - 7.2.8

Difficulty: Medium

Topic: Choice fields

A book's genre is a choices field stored as `"FIC"` with the label `"Fiction"`. A client sends `"genre": "Fiction"`. What happens?

A. It is saved as `"Fiction"`

B. It is converted to `"FIC"` automatically

C. A 400 error; the code is expected

D. It is saved as an empty string

Answer: C

Explanation: A ModelSerializer turns a choices field into a ChoiceField that accepts only the stored codes. The label Fiction is not one of them, so validation fails with an error on the genre field.

### Full Stack Development using Python - MCQ - 7.2.9

Difficulty: Medium

Topic: validate_<field>

```python
def validate_title(self, value):
    if value.strip().lower() == "test":
        raise serializers.ValidationError("Use a real title.")
    return value.strip()
```

What is stored for the title `"  Mr. Sampath  "`?

A. `"  Mr. Sampath  "`

B. `"Mr. Sampath"`

C. `"mr. sampath"`

D. Nothing; a 400 is returned

Answer: B

Explanation: A validate_<field> method checks one field and returns the value to use. This one strips the spaces before returning it, so the cleaned title is what gets saved. A title of test would be rejected instead.

### Full Stack Development using Python - MCQ - 7.2.10

Difficulty: Hard

Topic: non_field_errors

A serializer's `validate(self, data)` method rejects a book whose published year is before its author's birth year. Under which key does the error appear?

A. `author`

B. `published_year` and `author` both

C. `non_field_errors`

D. `published_year`

Answer: C

Explanation: Errors raised from validate, which checks fields together, belong to no single field. DRF reports them under non_field_errors, separate from the per-field error lists, so a front end can show it above the form.

### Full Stack Development using Python - MCQ - 7.2.11

Difficulty: Medium

Topic: StringRelatedField

A review serializer shows the reviewer with `StringRelatedField`. A client tries to send `"reviewer": 2` with a new review. What happens to that value?

A. It is ignored

B. It is shown as the user's name

C. A 400 error is raised for the field

D. The reviewer is set to user 2

Answer: A

Explanation: StringRelatedField displays the related object's __str__ and is read-only, so incoming values for it are ignored. Setting the reviewer has to happen elsewhere, for example in perform_create.

### Full Stack Development using Python - MCQ - 7.2.12

Difficulty: Hard

Topic: Reverse relations in serializers

An author serializer includes `books = BookBriefSerializer(many=True, read_only=True)`. Why does this work without a `books` field on `Author`?

A. It reads every book in the table

B. DRF creates the field on the model

C. It is the reverse relation

D. `many=True` adds a database column

Answer: C

Explanation: The ForeignKey from Book to Author was declared with related_name="books", which gives each author a books manager. The nested serializer reads that reverse relationship, and many=True makes it a list.

### Full Stack Development using Python - MCQ - 7.2.13

Difficulty: Hard

Topic: prefetch_related

A list endpoint nests each book's reviews. Which queryset loads them without one query per book?

A. `prefetch_related("reviews")`

B. `filter(reviews__isnull=False)`

C. `order_by("reviews")`

D. `select_related("reviews")`

Answer: A

Explanation: select_related works for single-object relationships through a join. A book has many reviews, so prefetch_related fetches all of them in one extra query and matches them to books in Python.

### Full Stack Development using Python - MCQ - 7.2.14

Difficulty: Medium

Topic: Nesting depth

Why is deep nesting usually kept out of list endpoints?

A. DRF forbids more than one level

B. Nested data cannot be paginated

C. Lists cannot contain objects

D. Responses get large and slow

Answer: D

Explanation: Every level of nesting adds data and often queries to each item, and list endpoints return many items. A common rule is one level of nesting at most in lists, keeping deeper detail for single-object endpoints.

### Full Stack Development using Python - MCQ - 7.2.15

Difficulty: Easy

Topic: request.data

In a DRF view, where is the parsed JSON body of a `POST` request found?

A. `request.GET`

B. `request.POST`

C. `request.body.json`

D. `request.data`

Answer: D

Explanation: DRF's Request parses the request body according to its content type and exposes the result as request.data, a dictionary-like object, for JSON as well as form data, so the view does not parse the body itself.

### Full Stack Development using Python - MCQ - 7.2.16

Difficulty: Medium

Topic: APIView missing methods

An `APIView` subclass defines `get` and `post` only. A client sends `PATCH`. What happens?

A. The `post` method handles it

B. 405 Method Not Allowed

C. 200 with no changes made

D. 500, as the method is missing

Answer: B

Explanation: An APIView calls the method that matches the request. Any HTTP method without a matching method on the class automatically receives 405, with no code needed to say so. Defining a patch method would be the way to allow it.

### Full Stack Development using Python - MCQ - 7.2.17

Difficulty: Easy

Topic: get_object_or_404 in DRF

A DRF view calls `get_object_or_404(Author, pk=pk)` for a missing author. What does the client receive?

A. A JSON 404 response

B. An HTML 404 page

C. An empty 200 response

D. A 500 server error

Answer: A

Explanation: get_object_or_404 raises Http404, and DRF converts it into a 404 response rendered as JSON, consistent with the rest of the API, so clients handle every error in the same way.

### Full Stack Development using Python - MCQ - 7.2.18

Difficulty: Medium

Topic: get_queryset

A books endpoint should honour `?author=2`. Which hook on a generic view fits?

A. Add `author` to `INSTALLED_APPS`

B. Override `get_queryset`

C. Set `serializer_class` per request

D. Override `perform_create`

Answer: B

Explanation: get_queryset chooses which objects the view works with, and can read self.request.query_params to filter them, for example by author. perform_create is for adding data when saving.

### Full Stack Development using Python - MCQ - 7.2.19

Difficulty: Hard

Topic: Choosing a view style

An endpoint returns summary statistics, such as books issued per day, rather than CRUD on a model. Which style fits best?

A. `APIView`

B. `ListCreateAPIView`

C. `ReadOnlyModelViewSet`

D. `ModelViewSet`

Answer: A

Explanation: Generic views and viewsets assume standard operations on a model's objects. An endpoint that does something non-standard is clearer as an APIView, where the method's code says exactly what happens.

### Full Stack Development using Python - MCQ - 7.2.20

Difficulty: Medium

Topic: ReadOnlyModelViewSet

Authors are registered with a `ReadOnlyModelViewSet`. A client posts a new author to `/api/authors/`. What happens?

A. 201, as the router adds `create`

B. 405 Method Not Allowed

C. 404, as the URL does not exist

D. 400, as authors need a name

Answer: B

Explanation: A ReadOnlyModelViewSet provides only list and retrieve. The router maps POST on the list URL to create, which this viewset lacks, so the request is refused with 405. Listing authors with GET still works.

### Full Stack Development using Python - MCQ - 7.2.21

Difficulty: Hard

Topic: basename

A viewset overrides `get_queryset` and has no `queryset` attribute. Registering it fails until `basename="book"` is added. Why?

A. `basename` sets the database table

B. `basename` turns on pagination

C. Viewsets without `queryset` cannot list

D. URL names come from `queryset`

Answer: D

Explanation: A router names the generated URLs, such as book-list and book-detail, from the model of the viewset's queryset attribute. Without that attribute it cannot work out a name, so basename supplies it.

### Full Stack Development using Python - MCQ - 7.2.22

Difficulty: Medium

Topic: 409 Conflict

An `issue` action refuses to issue a book with no copies left and returns 409. What does 409 communicate?

A. The data has the wrong format

B. The client is not signed in

C. The URL has no such book

D. A clash with current state

Answer: D

Explanation: 409 Conflict means the request is reasonable in itself but clashes with the resource's current state, here a book with no copies remaining. The same request could succeed once a copy is returned.

### Full Stack Development using Python - MCQ - 7.2.23

Difficulty: Easy

Topic: django-filter

`filterset_fields = {"published_year": ["gte", "lte"]}` is set on a viewset. Which query string asks for books published from 2000 onwards?

A. `?gte=published_year:2000`

B. `?filter=published_year__gte`

C. `?published_year__gte=2000`

D. `?published_year>=2000`

Answer: C

Explanation: django-filter turns each listed lookup into a query parameter named like an ORM lookup. published_year__gte=2000 becomes filter(published_year__gte=2000) on the queryset, so the database does the filtering.

### Full Stack Development using Python - MCQ - 7.2.24

Difficulty: Easy

Topic: ordering_fields

A viewset uses `OrderingFilter` with `ordering_fields = ["title", "published_year"]`. A client sends `?ordering=copies`. What happens?

A. Books are sorted by copies

B. A 500 error occurs

C. The ordering is not applied

D. The field is added to the list

Answer: C

Explanation: OrderingFilter accepts only the fields listed in ordering_fields, so clients cannot sort by fields the API did not intend to expose. An unlisted field is simply not used for sorting.

### Full Stack Development using Python - MCQ - 7.2.25

Difficulty: Easy

Topic: Pagination response

With `PageNumberPagination` on and a page size of 5, a filter matches 12 books. What is `count` in the response for page 1?

A. 11

B. 12

C. 10

D. 15

Answer: B

Explanation: count is the total number of matching items across all pages, not the number on the current page. A front end uses it to show the total, and the next and previous links to move between pages.

### Full Stack Development using Python - MCQ - 7.2.26

Difficulty: Medium

Topic: Pagination and filters

A client fetches `/api/books/?genre=FIC&page=1` and then follows the response's `next` link. What does the second page contain?

A. More fiction books

B. Books of every genre

C. The first page again

D. A 404, as filters are dropped

Answer: A

Explanation: The next link keeps the other query parameters, including the genre filter. Moving through the pages of a filtered list therefore stays filtered, and count still reflects only the matching books.

### Full Stack Development using Python - MCQ - 7.2.27

Difficulty: Medium

Topic: Postman tests

A Postman `POST` request has a test script that saves the new book's `id` into a variable. Why is this useful?

A. Postman needs IDs to send `POST`

B. It makes the `POST` run twice

C. It deletes the book after the run

D. Requests that follow can use it

Answer: D

Explanation: Saving the created ID into a variable lets the following requests read, update and delete that same book, so a collection can test the whole life of one record in order without hard-coding any ID.

### Full Stack Development using Python - MCQ - 7.2.28

Difficulty: Hard

Topic: Rigid API tests

A Postman test checks that `GET /api/books/` returns exactly 5 books. It fails after a librarian adds a sixth book. What is the better test?

A. Remove the test from the collection

B. Delete the sixth book before each run

C. Check rules that always hold

D. Change the expected count to 6

Answer: C

Explanation: Tests that depend on exact data in a shared database break whenever the data changes. Checking rules that should always hold, such as returning a list in which every book has a title, or creating the data being checked, keeps the tests meaningful.

### Full Stack Development using Python - MCQ - 7.2.29

Difficulty: Easy

Topic: Token header

How does a client send a DRF token on each request?

A. `?token=<token>` in the URL

B. `Content-Type: application/json; Token <token>`

C. `Cookie: token=<token>`

D. `Authorization: Token <token>`

Answer: D

Explanation: DRF's token authentication reads the Authorization header, containing the word Token, a space and the token. Tokens are never put in URLs, which end up in logs and browser history.

### Full Stack Development using Python - MCQ - 7.2.30

Difficulty: Hard

Topic: Object-level permissions

A custom permission's `has_object_permission` returns `True` for safe methods and `obj.reviewer == request.user` otherwise. What can Ravi do with Meera's review?

A. Only read it

B. Nothing at all, not even read it

C. Edit it but not delete it

D. Anything, as he is signed in

Answer: A

Explanation: SAFE_METHODS such as GET always pass, so anyone can read the review. Changing or deleting it requires the reviewer to be the current user, which is false for Ravi, so he receives 403.
