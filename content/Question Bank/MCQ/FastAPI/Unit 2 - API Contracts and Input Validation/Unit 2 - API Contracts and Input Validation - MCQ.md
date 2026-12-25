# Unit 2 - API Contracts and Input Validation - MCQ

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - U.S.Q`
**Set 1 (questions 1 to 10) is the upload set.** It covers all 17 subtopics of this unit.
**Set 2 (questions 11 to 30) is the reserve bank.**

## Subtopic coverage in the upload set

| Subtopic | Covered by |
| --- | --- |
| `pydantic-models` | 2.1.1 |
| `fields-and-validation-rules` | 2.1.2 |
| `nested-and-collection-models` | 2.1.3 |
| `custom-validation` | 2.1.3 |
| `request-and-response-schemas` | 2.1.4 |
| `response-models` | 2.1.4 |
| `serialization-and-model-configuration` | 2.1.5 |
| `validation-errors` | 2.1.5 |
| `resource-oriented-api-design` | 2.1.6 |
| `http-methods-and-update-semantics` | 2.1.6 |
| `api-errors-and-exception-handling` | 2.1.7 |
| `api-pagination` | 2.1.8 |
| `filtering-sorting-and-search` | 2.1.8 |
| `openapi-contracts` | 2.1.9 |
| `api-versioning` | 2.1.9 |
| `idempotent-apis` | 2.1.10 |
| `forms-and-file-uploads` | 2.1.10 |

## Question type mix

No question in this set asks "what will the code print". The types used are: model design selection, defect spotting in a validation rule, schema-separation reasoning, error-payload interpretation, status-code selection, design evaluation, boundary reasoning, pagination trade-off evaluation, ownership-and-scope reasoning, idempotency-safety judgement, contract-drift detection, and file-validation fault attribution.

---

# Set 1

## FastAPI - MCQ - 2.1.1

**description**
A campus store's checkout endpoint currently reads `item_id` and `quantity` as two separate function parameters, and the team is adding six more fields to the same request over the next month: a delivery slot, a gift note, a coupon code, and three others.

Which change addresses the actual problem with continuing to add parameters one at a time?

- **option1** Split the checkout into two separate endpoints, one for the original two fields and one for the rest
- **option2** Keep adding parameters, since FastAPI reads each one independently regardless of how many there are
- **option3** Move the extra fields into the URL as query parameters, since the body is already getting large
- **option4** Group every field into one Pydantic model

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** pydantic-models

**explanation**
Each new parameter added directly to a function signature is one more place validation rules, types, and defaults have to be kept consistent by hand, and nothing ties the nine fields together as one coherent request. A Pydantic model states the whole shape once, validated as a unit, which is the entire reason chapter 2.1 introduces it before any of the specific rules built on top of it. Query parameters are for narrowing or filtering a request, not for carrying the data of a checkout, and splitting into two endpoints only recreates the same problem twice.

## FastAPI - MCQ - 2.1.2

**description**
A dormitory maintenance request form declares:

```python
class RequestIn(BaseModel):
    room_number: int = Field(ge=100, le=499)
    urgency: int = Field(ge=1, le=5)
```

A submission arrives as `{"room_number": 250, "urgency": "3"}`.

What happens to the `urgency` value, and why?

- **option1** The request is rejected, because `"3"` is a string and the field expects an integer
- **option2** It is accepted and converted to the integer `3`
- **option3** It is accepted and stored as the string `"3"`, since JSON does not distinguish text from numbers
- **option4** It is accepted, but only because `ge` and `le` apply solely to `room_number` and not to `urgency`

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** fields-and-validation-rules

**explanation**
A JSON string that reads as a whole number converts to the declared type without ambiguity, which is exactly the coercion behaviour that also applies to path and query values arriving as text. Once converted, `3` sits comfortably inside `Field(ge=1, le=5)`, so the constraint is checked against the number, not the original string. Rejecting it outright would be too strict for a rule that exists specifically to accept sensibly convertible input; a value like `"three"` or `"9"` is what the constraint is there to refuse.

## FastAPI - MCQ - 2.1.3

**description**
An order model accepts a list of items, each with a `dish_id` and a `quantity`, and one submitted order has a `quantity` of 0 on its second item.

```json
{"student": "Ravi", "items": [{"dish_id": "veg-thali", "quantity": 2}, {"dish_id": "raita", "quantity": 0}]}
```

Which detail in the resulting error payload tells a client exactly which item failed, and what general rule does this illustrate about validating nested data?

- **option1** The `msg` field alone identifies it, since it restates the failing value in words
- **option2** The `loc` field contains the list index `1` alongside `"items"` and `"quantity"`
- **option3** Nothing in the payload distinguishes which item failed, since Pydantic reports only the first-level field name
- **option4** The `type` field contains the index, since `loc` is reserved for top-level field names only

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** nested-and-collection-models, custom-validation

**explanation**
`loc` is a path read left to right, and for a list it includes the numeric position of the failing entry alongside the field name inside it, which is what makes a single bad value locatable even inside a list of several similar objects. This is the same mechanism that lets a custom validator report a specific cross-field problem rather than a vague "invalid input," since Pydantic walks into nested models and collections the same way it walks into a flat one. `msg` explains the rule that was broken, but only `loc` says where.

## FastAPI - MCQ - 2.1.4

**description**
A library API accepts a `BookIn` model to create a record and currently reuses the same model, `Book`, for the response, which includes an `internal_acquisition_cost` field the library staff enters at creation time.

What is the risk in reusing one model for both directions, and what is the standard fix?

- **option1** The risk is that responses leak `internal_acquisition_cost`; the fix is a separate output model
- **option2** There is no risk, since Pydantic models are read-only once validation succeeds
- **option3** The risk is that creation becomes slower; the fix is to validate the output model less strictly than the input model
- **option4** The risk is that the field cannot be stored at all; the fix is to remove it from the database schema entirely

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** request-and-response-schemas, response-models

**explanation**
A single model used for both what a caller may send and what every caller receives back inherits every field from whichever side needs it, so a value meant only for internal use ends up visible to anyone who reads the response. Declaring a distinct output model, and a `response_model` on the route, filters the response to only the fields that model lists, regardless of what the handler's return value happens to contain. The fix is not about validation strictness or storage; it is about the response shape being a separate, deliberate declaration from the input shape.

## FastAPI - MCQ - 2.1.5

**description**
A partner integration sends camelCase field names, `orderId` and `studentName`, to an endpoint whose Pydantic model uses `order_id` and `student_name`, matching the rest of the codebase's Python conventions. The team wants to accept the partner's camelCase names without renaming every field in their own code.

Which configuration achieves this?

- **option1** Rename every internal field to camelCase, since Pydantic cannot accept two different names for the same field
- **option2** Add a query parameter that tells the server which naming convention the request uses
- **option3** Declare an alias on each field for the camelCase name, and allow the original Python name too
- **option4** Accept the request as a raw dictionary and rename the keys manually before validation

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** serialization-and-model-configuration, validation-errors

**explanation**
`Field(alias=...)` lets a model accept the wire-facing name a partner actually sends, while the Python attribute keeps the name your own codebase already uses, and `populate_by_name=True` allows both spellings so internal code and tests are not forced onto the partner's convention. Handling this by renaming internal fields would ripple through the rest of the codebase for one partner's preference, and parsing a raw dictionary manually throws away the validation and clear error reporting a declared model provides for free.

## FastAPI - MCQ - 2.1.6

**description**
A hostel maintenance API exposes these four endpoints for the same underlying resource, and a new engineer is asked to guess what each one does before reading any documentation:

```
POST /createTicket
POST /closeTicket?ticketId=4471
GET  /fetchAllTickets
PUT  /updateTicketPriority?ticketId=4471
```

Which redesign follows resource-oriented conventions and also fixes a method choice that misrepresents what its request actually does?

- **option1** `POST /tickets`, `PATCH /tickets/4471`, `GET /tickets`, `PATCH /tickets/4471`, using the same route for closing and updating priority
- **option2** `POST /tickets`, `DELETE /tickets/4471`, `GET /tickets`, `PUT /tickets/4471`, since closing a ticket removes it from the active list
- **option3** `POST /ticket`, `POST /ticket/4471/close`, `GET /ticket`, `POST /ticket/4471/priority`, keeping the original action verbs but adding an id
- **option4** `POST /tickets`, `PATCH /tickets/4471`, `GET /tickets`, `PATCH /tickets/4471`, using PATCH for both actions

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** resource-oriented-api-design, http-methods-and-update-semantics

**explanation**
Closing a ticket changes one field, its status, so it is a partial update, `PATCH`, on the ticket resource, not a deletion; the ticket still exists and still has a history worth keeping. Naming both the collection and the item consistently as `/tickets` and `/tickets/4471` lets a caller guess the address from the pattern, and using `PATCH` for both closing and reprioritising is honest about neither operation replacing the entire record. Treating close as `DELETE` would destroy a record that should remain queryable, and keeping action verbs in the path recreates the original problem with tidier spelling.

## FastAPI - MCQ - 2.1.7

**description**
A clinic's booking service has two custom exceptions, `SlotTakenError` and `PatientNotFoundError`, each with its own registered `@app.exception_handler`, both returning the shape `{"error": {"code": ..., "message": ..., "detail": ...}}`. A third failure, a `KeyError` raised deep inside a helper function nobody anticipated, has no handler registered for it.

What does the caller receive for the `KeyError`, and why is this the correct behaviour rather than a gap to patch?

- **option1** A 500 with no envelope at all, since it was never wrapped by a handler
- **option2** The same `{"error": {...}}` shape, because FastAPI applies the closest matching handler by default
- **option3** A 422, because any exception raised while processing a request is treated as a validation failure
- **option4** The request hangs indefinitely, because no handler exists to produce a response

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
A genuine bug, an exception nobody wrote a handler for, is exactly the case that should surface as a plain 500 with a full traceback in the server's own logs, because dressing every unexpected failure up in the same clean envelope as a deliberate business error would hide the difference between "the caller did something the API correctly refused" and "something in the code is broken." Registering a catch-all handler for `Exception` itself would swallow that signal. The 422 status is reserved for validation failures specifically, and nothing here would cause a request to hang.

## FastAPI - MCQ - 2.1.8

**description**
A directory of course reviews grows past forty thousand rows. A listing endpoint accepts `page` and `page_size`, computing an offset as `(page - 1) * page_size`, and separately accepts a `subject` filter and a `sort` parameter.

A support ticket reports that a review a user just submitted appears on page 3 one day and on page 2 the next, without the user changing anything.

What causes this, and which change addresses it directly?

- **option1** The `sort` parameter is broken; removing sorting entirely will stabilise the page contents
- **option2** This is expected and harmless, since page numbers are only ever an approximate guide
- **option3** The `subject` filter is being applied inconsistently between requests; validating it more strictly will fix the drift
- **option4** Offset paging shifts which rows land on a page as rows are inserted ahead of it; a cursor avoids this

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** api-pagination, filtering-sorting-and-search

**explanation**
Offset paging defines a page by position, not by identity, so an insert ahead of a given offset shifts every row after it by one, which is exactly what makes a specific review drift between pages as new reviews are added between requests. A cursor keyed on the last seen id, `WHERE id > :last_id`, instead defines a page by "everything after this specific point," so previously seen rows never move regardless of what else is inserted. Neither sorting nor the subject filter caused this drift, and treating it as harmless ignores a real, fixable correctness problem.

## FastAPI - MCQ - 2.1.9

**description**
A weather API's `v1` and `v2` are both live in production. A mobile client still pinned to `v1` expects a `temperature` field in Celsius; `v2` renamed it to `temperature_celsius` and added a new `temperature_fahrenheit` field for a different client base.

Which statement about serving both versions is accurate?

- **option1** Both versions must share one route, since OpenAPI can only describe one response shape per path
- **option2** `v1` and `v2` can be served as two distinct routers, each with its own response model
- **option3** The mobile client must be forced to upgrade immediately, since a single API cannot expose two different field names for related data
- **option4** `v2`'s new field name is a bug, since a versioned API is only allowed to add fields, never rename them

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** openapi-contracts, api-versioning

**explanation**
URL-prefix versioning mounts each version as its own set of routes, each with its own response model, so `v1`'s callers keep receiving exactly the shape they were built against while `v2`'s callers see the renamed and expanded shape, and OpenAPI describes each version's paths independently rather than trying to unify them into one document. Forcing an immediate upgrade defeats the entire purpose of versioning, which exists precisely so existing integrations are not broken by a change made for new ones. Renaming a field is a legitimate reason to introduce a new version rather than something versioning forbids.

## FastAPI - MCQ - 2.1.10

**description**
A checkout endpoint accepts an `Idempotency-Key` header and, on first use, creates an order and stores the response against that key; a repeated request with the same key returns the stored response without creating a second order.

A student's client retries a checkout after a timeout, reusing the same key, but this time the request body describes a different dish than the original attempt.

What should the endpoint do, and why?

- **option1** Reject the request with an error, since a reused key with a different body is not a genuine retry
- **option2** Create a second order for the new dish, since a different body means a genuinely different request
- **option3** Silently return the response for the original dish, since the key alone is what identifies a retry
- **option4** Overwrite the stored response with the new dish's result, since the newest request should always take precedence

**answer** 1
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** idempotent-apis

**explanation**
A genuine retry sends the same key with the same body, and the point of idempotency is recognising that exact case and returning the original result rather than repeating the effect. A different body under the same key is neither a clean retry nor a clearly intended second order; it is a signal that something is wrong, a bug, a reused key, or a client-side mistake, and the safe response is a 422 naming the conflict rather than guessing which of the two bodies the caller actually meant. Silently keeping the old result or silently overwriting it both resolve an ambiguity the server has no real basis for resolving on the caller's behalf.

---

# Set 2

## FastAPI - MCQ - 2.2.11

**description**
A form field is declared as `age: int = Field(ge=0, le=120)`, and a submission sends `age: 25.5`.

What happens, and why?

- **option1** It is accepted and truncated to `25`, since FastAPI rounds fractional numbers down to fit an integer field
- **option2** It is accepted as `25.5`, since the `ge`/`le` bounds are the only constraints actually enforced
- **option3** It is rejected, since `25.5` is not a whole number and cannot become an `int` without losing information
- **option4** It is accepted and stored as the string `"25.5"`, since validation failures fall back to text

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** fields-and-validation-rules

**explanation**
Coercion is only allowed when it does not lose information, and a numeric string like `"25"` converting to `25` is safe in exactly that sense; `25.5` converting to `25` would silently discard the fractional part, which is not the same kind of safe conversion, so Pydantic rejects it rather than guessing which rounding the caller intended. The field never reaches the `ge`/`le` check at all, because type coercion fails first.

## FastAPI - MCQ - 2.2.12

**description**
A signup form validates a `password` and a `confirm_password` field, each individually satisfying a minimum length on its own.

Which approach correctly enforces that the two fields must match each other?

- **option1** A model-level validator that reads both fields together and raises if they differ
- **option2** A `Field` constraint on `password` alone, since Pydantic constraints can reference sibling fields automatically
- **option3** Two separate `Field` constraints, one on each field, each checking the other's value
- **option4** Renaming both fields to the same name, so Pydantic treats them as one value

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** custom-validation

**explanation**
A rule spanning more than one field cannot be expressed as a constraint attached to a single field, since a single field's validator only ever sees that field's own value. A model-level validator runs after the individual fields are parsed and has access to the whole model, which is exactly what is needed to compare two already-validated values against each other. Two fields cannot share one name in the same model.

## FastAPI - MCQ - 2.2.13

**description**
An inventory API declares a nested model where a `Warehouse` contains a list of `Shelf` objects, each `Shelf` containing a list of `Item` objects. A submitted warehouse has a valid shelf at index 0 and, at index 1, an item at index 2 with a negative `quantity`.

Which `loc` value would appear in the resulting error?

- **option1** `["body", "quantity"]`, since only the final field name matters
- **option2** `["body", "shelves", 1, "items", 2, "quantity"]`
- **option3** `["body", "Warehouse", "Shelf", "Item"]`, naming each model class in the chain
- **option4** `["body", "shelves"]`, since the error is reported at the first list level only

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** nested-and-collection-models

**explanation**
`loc` traces the full path to the offending value regardless of how many levels of nesting separate it from the request body, alternating field names with numeric list indices exactly as deep as the structure goes. Reporting only the final field name or only the first list level would make it impossible to find the one bad item among potentially many shelves and many items per shelf, which defeats the entire point of a precise error location.

## FastAPI - MCQ - 2.2.14

**description**
A `ProductOut` response model omits an `internal_supplier_id` field that exists in the database row a handler fetches and returns unmodified.

What determines whether `internal_supplier_id` reaches the caller?

- **option1** The database query, since a query joining extra columns automatically excludes them from the response
- **option2** The client's request, since a caller who does not ask for the field will not receive it
- **option3** The declared response model, which filters the returned object to only its declared fields
- **option4** Nothing filters it; any field present on the returned object is sent to every caller

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** response-models

**explanation**
A `response_model` acts as a filter on the way out: whatever the handler returns, only the fields the model declares are serialised into the response body, and a field silently present on the underlying object because of how it was fetched is exactly the kind of leak this filtering exists to prevent. The database query does not know anything about response shaping, and nothing about the client's own request narrows what the server chooses to send back.

## FastAPI - MCQ - 2.2.15

**description**
A `CreatedAt` field on an internal model is a Python `datetime` object. A response including it is serialised to JSON without any special configuration.

What form does the value take in the JSON response, and what property of that form matters most for a client in a different timezone?

- **option1** An ISO 8601 string, which encodes the date, time, and order unambiguously regardless of which locale reads it
- **option2** A Unix timestamp in seconds, which is timezone-neutral but not human-readable
- **option3** A locale-formatted string like `19/08/2026`, which every client is expected to parse using its own regional convention
- **option4** A nested object with separate `year`, `month`, and `day` fields, since JSON cannot represent a single date value directly

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** serialization-and-model-configuration

**explanation**
JSON has no dedicated date type, so a `datetime` must be converted to some agreed representation, and Pydantic's default is an ISO 8601 string, unambiguous about year, month, day and ordering no matter which country reads it. A locale-formatted string like `19/08/2026` is exactly the ambiguity ISO 8601 avoids, since the same string means two different real dates depending on the reader's own convention. Neither a raw timestamp nor a decomposed object is the default behaviour here.

## FastAPI - MCQ - 2.2.16

**description**
A validation failure returns:

```json
{"detail": [{"type": "missing", "loc": ["body", "email"],
             "msg": "Field required", "input": {}}]}
```

A developer reading this concludes the client sent an empty request body entirely.

Is that conclusion correct, and what does the payload actually establish?

- **option1** Correct, since `"input": {}` always means the whole body was empty
- **option2** Correct, since a `"missing"` type only ever occurs when no body was sent at all
- **option3** Not necessarily; `"input": {}` reflects only that one field's location, not the whole body
- **option4** Not correct, and the payload actually proves the request never reached the server

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** validation-errors

**explanation**
`"loc": ["body", "email"]` narrows the problem to one specific field being absent from the body, and `"input": {}` here reflects what a debugging tool chooses to show for a field that was never present, not a claim about the entire request payload. A body containing several other valid fields but missing `email` produces exactly this error. Reaching for "the whole body was empty" from this payload alone overstates what the evidence actually shows.

## FastAPI - MCQ - 2.2.17

**description**
A cafeteria menu API exposes:

```
GET  /menu/today
POST /menu/markUnavailable
GET  /getMenuHistory
```

Which single change most improves how guessable this API is, without altering what any endpoint actually does?

- **option1** Add authentication to all three endpoints so each one verifies its caller
- **option2** Combine all three into a single endpoint distinguished by a `type` query parameter
- **option3** Convert all three endpoints to `POST`, since `POST` is the most flexible method available
- **option4** Rename the endpoints around the resources they act on, such as `GET /menu`, `PATCH /menu/{item_id}`

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** resource-oriented-api-design

**explanation**
Naming endpoints after the resource they represent, `menu`, and expressing the operation through the HTTP method and path rather than a verb baked into the address, is what lets a caller predict an unfamiliar endpoint from a pattern already learned elsewhere in the API. Authentication is a separate concern from naming, converting everything to `POST` erases the information the method itself carries, and merging distinct resources behind one endpoint with a type flag recreates the guessing problem in a different form.

## FastAPI - MCQ - 2.2.18

**description**
A student profile endpoint supports `PUT /students/{id}` with a model containing `name`, `email`, and `hostel`. A client sends a `PUT` with only `name` and `email`, intending to leave `hostel` unchanged, but the stored `hostel` becomes the model's default value afterward.

What caused this, and which method would have avoided it?

- **option1** `PUT` replaces the whole resource, so an omitted field resets to its default; `PATCH` avoids this
- **option2** This is a database bug unrelated to the HTTP method chosen
- **option3** `PUT` should have been rejected outright, since it never accepts partial data under any configuration
- **option4** The client's JSON was malformed, which is why `hostel` was not preserved

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** http-methods-and-update-semantics

**explanation**
`PUT` means full replacement: the resource becomes exactly what the request describes, so a field the caller omits is treated as absent rather than as "leave this alone," and it falls back to the model's default. `PATCH`, combined with `model_dump(exclude_unset=True)`, updates only the fields actually present in the request, which is the correct choice whenever a client should be able to change part of a resource without restating the rest. Nothing here indicates malformed JSON or a database-layer bug.

## FastAPI - MCQ - 2.2.19

**description**
An order-cancellation endpoint is called for an order that does not exist, for an order that belongs to a different student than the caller, and for an order that has already been delivered.

Which set of status codes reflects the correct outcome for each case, checked in the order existence, then ownership, then state?

- **option1** 404, 404, 404, since all three represent an order the caller cannot cancel
- **option2** 403, 403, 409, treating a missing order the same as one belonging to someone else
- **option3** 400, 400, 400, since all three are malformed requests from the caller's perspective
- **option4** 404, 403, 409, one code per distinct reason

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** http-methods-and-update-semantics

**explanation**
Each of these represents a genuinely different reason the operation cannot proceed, and collapsing them into one status code discards information a client needs to act correctly. A missing order is 404. An order that exists but belongs to someone else is 403, since existence is confirmed but permission is not, checked deliberately after existence and before state so identity is never revealed for something that does not exist at all. An order that exists, belongs to the caller, but is already delivered is 409, a conflict between the request and the resource's current state, not a permissions or existence problem.

## FastAPI - MCQ - 2.2.20

**description**
An exception handler is registered for a custom `PaymentDeclinedError`, returning `{"error": {"code": "payment_declined", ...}}` with status 402. Separately, `RequestValidationError`, FastAPI's built-in validation exception, has no custom handler registered.

What shape does a validation failure take compared to a declined payment, and is this consistent with a single, predictable error contract?

- **option1** Both return the identical envelope automatically, since FastAPI unifies all error types by default
- **option2** Both return `{"error": {"code": "payment_declined", ...}}`, since the first registered handler applies to every exception
- **option3** The validation failure is silently dropped, since only registered handlers produce any response at all
- **option4** The validation failure returns FastAPI's default `{"detail": [...]}` shape, not the custom envelope

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
Each exception type is handled independently; registering a handler for `PaymentDeclinedError` says nothing about how `RequestValidationError` is handled, so without its own registered handler it still produces FastAPI's built-in `{"detail": [...]}` shape. A client committed to one predictable envelope across the entire API needs a handler registered for every exception type that can actually occur, validation failures included, reshaping the built-in payload's useful contents, like the failing field, into the same envelope everything else uses.

## FastAPI - MCQ - 2.2.21

**description**
A reporting endpoint returns every row of a table with no `limit` or pagination of any kind, on the reasoning that "no client has ever asked for more than a hundred rows."

What is the most serious risk in shipping this endpoint as designed, independent of whether any client has misused it yet?

- **option1** The response will fail OpenAPI documentation generation, since an unbounded list has no declared shape
- **option2** A single request can force the database to return an unbounded amount of data
- **option3** The endpoint cannot be tested, since test frameworks require a fixed response size
- **option4** Nothing is at risk as long as current clients behave reasonably

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** api-pagination

**explanation**
An endpoint with no upper bound on how much it can return is one request away from a resource-exhaustion problem, whether that request comes from a careless script, a growing dataset nobody re-evaluated, or deliberate abuse; the risk exists in the design itself, independent of how well-behaved every client has been so far. Declaring a maximum page size enforces and documents the ceiling at once. The other two claims about testing and documentation are not accurate obstacles this design creates.

## FastAPI - MCQ - 2.2.22

**description**
A course catalogue endpoint lets a caller filter by `department` using a query parameter that is applied directly against the entire courses table, with no scoping to which department the caller themselves belongs to.

A student from the History department successfully retrieves detailed enrollment counts for the Computer Science department by passing `?department=computer-science`.

What is the actual defect here, and is it a filtering problem or an authorization problem?

- **option1** A filtering problem: the `department` parameter should be validated against a fixed list of allowed values
- **option2** Not a defect: any authenticated caller is entitled to see any department's enrollment data
- **option3** An authorization problem: the filter runs against every department's data instead of one scoped to the caller
- **option4** A performance problem: the query should be paginated to reduce how much data one request can retrieve

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** filtering-sorting-and-search

**explanation**
The filter itself works exactly as written; the defect is that it was applied to a collection spanning every department rather than one already scoped to what this specific caller is entitled to see. A syntactically valid filter value is not the same as an authorized request, and validating `department` against a list of real department names would not change who is allowed to query which one. This is a scoping and authorization gap, not a filtering-syntax or performance issue.

## FastAPI - MCQ - 2.2.23

**description**
A `Dish` Pydantic model, used to validate responses from a raw, unstructured endpoint during a contract review, reports a mismatch on two fields: `name` and `price`.

What does this comparison actually establish about the raw endpoint?

- **option1** That the raw endpoint is broken and is returning JSON that cannot be parsed at all
- **option2** That the `Dish` model itself contains a bug and needs its field types corrected
- **option3** That the raw endpoint's actual response has drifted from the contract the `Dish` model declares
- **option4** Nothing verifiable here, since a model can only validate data that it constructed itself

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** openapi-contracts

**explanation**
Using a Pydantic model to validate an already-received response is exactly how contract drift is caught: the model expresses what the documented, agreed shape should be, and a mismatch on specific fields shows precisely where a real response has diverged from that shape, whether through a rename, a type change, or a dropped field. This says nothing about whether the raw JSON itself is malformed, and it is evidence of a real-world mismatch rather than a defect in the model doing the checking.

## FastAPI - MCQ - 2.2.24

**description**
A public API pins its behaviour to a specific date using a `Tiffin-Version: 2026-08-01` request header rather than a `/v1`, `/v2` URL prefix.

What does date-based header versioning offer that URL-prefix versioning does not, and what must the server still guarantee either way?

- **option1** It lets an integration pin to a specific date without a new URL per change, but every promised date must still work
- **option2** It offers nothing different; the two approaches are functionally identical in every respect
- **option3** It removes the need to maintain old behaviour at all, since the header only affects documentation, not behaviour
- **option4** It requires clients to upgrade immediately whenever the header's date changes

**answer** 1
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** api-versioning

**explanation**
A dated header lets a provider introduce many small, incremental changes without minting a new URL prefix for each one, since a client's pinned date selects the exact behaviour it was built against. That convenience does not remove the underlying obligation of any versioning scheme: whatever behaviour was promised for a given version, URL-based or date-based, must keep working for as long as that version is supported, or the versioning scheme is not actually protecting existing integrations.

## FastAPI - MCQ - 2.2.25

**description**
A checkout endpoint checks an `Idempotency-Key` against a stored dictionary of previously seen keys and their responses, kept in a plain Python dictionary inside the running process.

What operational limitation does this specific storage choice introduce, independent of the idempotency logic itself being correct?

- **option1** None; a Python dictionary is a fully adequate store for idempotency keys in any deployment
- **option2** It only works within one running process; another instance or a restart would not see the same keys
- **option3** It causes every request to that endpoint to run twice, regardless of whether a key was reused
- **option4** It prevents the endpoint from ever returning a 201 status code

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** idempotent-apis

**explanation**
An in-memory dictionary is scoped to one running process; a second instance behind a load balancer has its own separate, empty dictionary, and a restart of the same process loses everything recorded so far, so a genuine retry routed to a different instance, or arriving after a restart, would not be recognised as a retry at all. A real deployment needs a shared store, such as a database table or a cache like Redis, that every instance and every restart can read consistently. The idempotency logic itself being correct does not fix this separate, operational gap.

## FastAPI - MCQ - 2.2.26

**description**
An upload endpoint checks `photo.content_type == "image/png"` before accepting a file, and rejects anything else with a 415. A submitted file is named `thali.png`, declares `Content-Type: image/png`, but its actual bytes are a shell script.

Does this check catch the disguised file, and what should a safer check examine instead?

- **option1** Yes, since the declared content type is checked against an explicit allow-list
- **option2** No; both are client-supplied, so a safer check reads the file's leading bytes
- **option3** No, but only because the filename extension should have been checked instead of the content type
- **option4** Yes, but only for uploaded files that are smaller than a certain declared size

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** forms-and-file-uploads

**explanation**
`photo.content_type`, like the filename, is metadata the client supplies in the multipart form and can set to whatever it likes; it says nothing about what the uploaded bytes actually are, so a disguised file passes the check by simply lying about its type, exactly as the attack this lesson describes exploits. Checking the file extension has the identical problem, since a filename is just as easy to fake as a header. The dependable check reads the file's own leading bytes, its real signature, since real PNG and JPEG files begin with a fixed, well-known byte sequence a script does not.

## FastAPI - MCQ - 2.2.27

**description**
A gallery upload endpoint accepts `list[UploadFile]` with an application-level cap of at most 3 files per request and at most 5 megabytes per individual file, both enforced in the handler.

Why are both limits necessary, rather than just one of them?

- **option1** The count limit bounds how many files one request can send; the size limit bounds how large each one can be
- **option2** They are redundant; either limit alone would fully prevent resource exhaustion
- **option3** Only the per-file size limit matters, since FastAPI already caps the number of files in any multipart request
- **option4** Only the file-count limit matters, since individual file sizes are capped by the HTTP specification itself

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** forms-and-file-uploads

**explanation**
A count limit alone would still allow a small number of enormous files to exhaust memory or disk, and a size limit alone would still allow an unbounded number of small files to add up to the same problem; each limit closes a different avenue to the same resource-exhaustion outcome pagination's own uncapped-list lesson already described. Neither FastAPI nor the HTTP specification imposes either of these caps automatically; both are the application's own responsibility to declare and enforce.

## FastAPI - MCQ - 2.2.28

**description**
A `DeliveryOut` model declares `order_id`, `delivered_on: date`, and `note: str | None = None`, with `response_model_by_alias=True` and aliases mapping to camelCase names. A route builds a `DeliveryOut` and returns it directly.

What does the response body's field names and the `delivered_on` value's format both depend on?

- **option1** The field names depend on `response_model_by_alias`, using the aliases when true; the date's format is fixed regardless of any setting, always the underlying Python `repr`
- **option2** The field names depend on `response_model_by_alias`, using the aliases when true; the date is serialised as an ISO 8601 string by default
- **option3** Neither depends on configuration; both are always the raw Python attribute names and the raw `datetime.date` object
- **option4** The field names are always the Python attribute names regardless of alias settings; only the date format is configurable

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** serialization-and-model-configuration

**explanation**
`response_model_by_alias=True` is what makes the outgoing JSON use each field's alias, camelCase in this case, rather than its Python attribute name; without it, the response would use the Python names even though aliases were declared for input. Separately, a `date` value has no native JSON representation, so it is converted to an ISO 8601 string by default, independent of whatever the alias setting does to the field names, since the two settings govern different parts of serialisation entirely.

## FastAPI - MCQ - 2.2.29

**description**
A retail API's `/orders` collection endpoint reads `GET /orders?customer_id=88213`, applied against a table containing every customer's orders, with no additional check on whether the caller is customer 88213 or someone else entirely.

Which describes the actual gap, and which chapter concept closes it?

- **option1** The gap is a missing 404 for an unknown customer id; adding existence checking closes it
- **option2** The gap is a missing pagination limit; adding one resolves the underlying problem
- **option3** There is no gap, since the filter behaves exactly as documented
- **option4** The gap is a valid filter reaching any customer's data; the fix scopes the query to the caller

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** filtering-sorting-and-search

**explanation**
The filter is not malfunctioning; it does exactly what a `customer_id` filter is supposed to do, which is precisely the problem, since nothing stops a caller from supplying an id that is not their own and retrieving someone else's orders as a result. The fix is not documentation, existence checking, or pagination; it is deriving the customer scope from the caller's own verified identity rather than trusting a value the request itself supplies, the same class of gap this chapter's filtering-and-search lesson names directly.

## FastAPI - MCQ - 2.2.30

**description**
A payments endpoint declares two custom exceptions, `InsufficientBalanceError` and `AccountFrozenError`, each mapped by its own handler to a distinct HTTP status and a distinct `code` inside the shared `{"error": {"code", "message", "detail"}}` envelope.

Six months later, a client's integration begins branching on the exact wording of the `message` field to decide how to react to each failure.

What does this reveal about which parts of the envelope are meant to be stable, and which are not?

- **option1** Nothing is meant to be stable; every field may change at any time without notice
- **option2** `message` is the stable contract, since it is the most descriptive field; `code` is an internal implementation detail
- **option3** `code` is meant to stay stable for client logic to branch on; `message` is free to be reworded
- **option4** Both `code` and `message` must remain byte-for-byte identical forever, since either one could be in use by some client

**answer** 3
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
The whole reason a stable `code` sits alongside a freely rewordable `message` is to give client code something safe to branch on that will not change even as the human-facing wording is improved for clarity over time. A client parsing `message` has built its logic against a field the contract never promised to keep fixed, and the very next wording improvement will break it silently, which is exactly the failure this design was meant to prevent for anyone using `code` as intended instead.
