# Unit 2 - API Contracts and Input Validation - MCQ Set 1

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - C.S.Q` where **C** is the chapter number running across the whole course, **S** is the set, and **Q** is the question number.

| Chapter number | Course chapter |
| --- | --- |
| 3 | 2.1 Request Validation with Pydantic |
| 4 | 2.2 Designing Robust API Contracts |

**Set 1 is the upload set: ten questions per chapter, covering every subtopic in that chapter.**

## Subtopic coverage

**Chapter 3** (8 subtopics, 10 questions)

| Subtopic | Covered by |
| --- | --- |
| `pydantic-models` | 3.1.1 |
| `fields-and-validation-rules` | 3.1.2, 3.1.9 |
| `nested-and-collection-models` | 3.1.3 |
| `custom-validation` | 3.1.4 |
| `request-and-response-schemas` | 3.1.5 |
| `response-models` | 3.1.6, 3.1.10 |
| `serialization-and-model-configuration` | 3.1.7 |
| `validation-errors` | 3.1.8 |

**Chapter 4** (9 subtopics, 10 questions)

| Subtopic | Covered by |
| --- | --- |
| `resource-oriented-api-design` | 4.1.1 |
| `http-methods-and-update-semantics` | 4.1.2 |
| `api-errors-and-exception-handling` | 4.1.3, 4.1.10 |
| `api-pagination` | 4.1.4 |
| `filtering-sorting-and-search` | 4.1.5 |
| `openapi-contracts` | 4.1.6 |
| `api-versioning` | 4.1.7 |
| `idempotent-apis` | 4.1.8 |
| `forms-and-file-uploads` | 4.1.9 |

## Question type mix

No question asks what a snippet prints. The types used are: fault attribution across two modules, constraint selection, error-location reading, validator defect spotting, field placement across three models, leak prediction, naming and format choice, refusal interpretation, address design, update-semantics judgement, error-envelope evaluation, page-boundary reasoning, injection reasoning, compatibility classification, versioning judgement, retry-safety design, and upload-handling evaluation.

---

# Chapter 3 - Request Validation with Pydantic

## FastAPI - MCQ - 3.1.1

**description**
A stationery service accepts an order as a plain dictionary. A client sends `"quantity": "3"` as text rather than a number. The order is stored and displayed correctly, and a week later the invoicing module raises an error on the line `quantity * unit_price`, where `unit_price` is `40`.

Which statement best describes what happened?

- **option1** The invoicing module contains a defect, since it assumed a type it never checked
- **option2** The mistake entered at the door and surfaced later in code that is correct
- **option3** The storage layer should have rejected the value before it was ever written
- **option4** The display module hid the fault by converting the value back into a string

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** pydantic-models

**explanation**
Nothing objected at the point the bad value arrived, so it was accepted, stored and shown without complaint, and the failure appeared in a line that is perfectly reasonable. That is the characteristic shape of missing validation: the traceback points at innocent code a long way from the cause. Declaring the field as a whole number refuses the request at the boundary, which is the only place the caller can still be told.

## FastAPI - MCQ - 3.1.2

**description**
A model declares `nickname: str = None` for an optional field that may legitimately hold nothing.

What is wrong with that declaration?

- **option1** A default value may not be supplied at all for a field declared as text
- **option2** The field becomes required, because a default of nothing does not count
- **option3** The default is evaluated once, so every model shares the same value
- **option4** It declares a text field whose default is not text, a contradiction

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** fields-and-validation-rules

**explanation**
The annotation promises text and the default supplies something that is not text. Permitting an absent value requires saying so in the type, as `str | None = None`, which states that nothing is a legitimate value rather than smuggling it past the declaration. Defaults are perfectly allowed on text fields, the field is optional rather than required, and shared mutable defaults are a separate problem affecting lists and dictionaries.

## FastAPI - MCQ - 3.1.3

**description**
A model declares `items: list[Item]`, and a caller sends forty items. The refusal reports a failure located at `('items', 1, 'quantity')` and a second at `('items', 2, 'dish_id')`.

What do those two entries tell the caller?

- **option1** The second item has a bad quantity and the third is missing a field
- **option2** The first item has a bad quantity and the second is missing a field
- **option3** Items one and two failed, and the remaining items were never checked
- **option4** One item failed twice, once on quantity and once on the dish identifier

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** nested-and-collection-models

**explanation**
The location reads as a path, and the integers in it are list indices counting from zero, so index 1 is the second element and index 2 is the third. Validation does not stop at the first fault; it checks the whole structure and reports everything, which is what lets a caller sending forty items fix both problems in one attempt rather than discovering them one request at a time.

## FastAPI - MCQ - 3.1.4

**description**
A developer writes a validator to normalise a coupon code:

```python
@field_validator("coupon")
@classmethod
def upper(cls, value: str) -> str:
    value.upper()
```

Requests are accepted, and every stored coupon is empty.

What is the defect?

- **option1** `upper` is applied to a value that has not yet been converted to text
- **option2** Rejection must be signalled by returning `False`, which this never does
- **option3** The method does not return anything, so the field is set to nothing
- **option4** The validator is registered after the field, so it runs too late to apply

**answer** 3
**difficulty** easy
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** custom-validation

**explanation**
Whatever a validator returns becomes the stored value, and a method with no return statement returns `None`, so the field is silently emptied. Adding `return value.upper()` fixes it. Validators run after type conversion, so the value is already text. Rejection is signalled by raising `ValueError`, never by returning a boolean, and registration order is not involved.

## FastAPI - MCQ - 3.1.5

**description**
A team is designing three models for an order: what a caller may send, what the system stores, and what may be returned. The order carries a dish, a quantity, a delivery note, a server-assigned order number, a cost price used for margin reporting, and the account the order belongs to.

Which placement is correct?

- **option1** All six on the input model, and the output model omits only the cost price
- **option2** Input carries the dish, quantity, note and account; output adds the order number
- **option3** Input carries all but the order number; storage and output carry everything
- **option4** Input carries dish, quantity and note; output adds the order number, not the cost

**answer** 4
**difficulty** hard
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** request-and-response-schemas

**explanation**
The input model carries only what a caller genuinely chooses, so it excludes anything the server owns: the order number it assigns, the cost price it calculates and, above all, whose account this is, since accepting that from the caller lets anybody place an order against somebody else. Storage holds everything, because that is what a record is. The output adds the server-assigned number and withholds the cost price, which is nobody's business outside the company.

## FastAPI - MCQ - 3.1.6

**description**
A handler ends with `return USERS[user_id]`, and the stored record has grown a `password_hash` column added by a database change nobody linked to this endpoint. The endpoint declares no response model.

What does the caller receive, and what would have prevented it?

- **option1** Only the declared fields, because unknown columns are dropped automatically
- **option2** The whole record including the hash; a response model would list what may leave
- **option3** An error, because the handler returns a type the framework cannot serialise
- **option4** The whole record; the remedy is to strip the field inside the handler itself

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** response-models

**explanation**
Nobody wrote a line sending a hash; a natural line returned a record that quietly acquired a field. Without a response model the whole thing goes out. A response model states what may leave, so a field it does not mention cannot escape, and no review or notification is needed. Stripping inside the handler fixes one endpoint and leaves every other endpoint returning a user exposed.

## FastAPI - MCQ - 3.1.7

**description**
A partner requires field names in the form `dishId`, while the team wants `dish_id` throughout its own code and tests.

Which arrangement satisfies both?

- **option1** Declare an alias for the field and enable population by the Python name as well
- **option2** Maintain two model classes, one for the partner and one for internal callers
- **option3** Rename the attribute to `dishId` and accept the spelling across the codebase
- **option4** Convert the names in a middleware that rewrites bodies as they pass through

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** serialization-and-model-configuration

**explanation**
An alias lets the external name be accepted and produced, while enabling population by the Python name means your own code and tests keep using `dish_id`. One model then serves both audiences, with the output naming chosen at the point of use. Two classes duplicate every future change, renaming surrenders the internal convention, and rewriting bodies in middleware puts the mapping somewhere nobody will look for it.

## FastAPI - MCQ - 3.1.8

**description**
A caller receives a `422` whose detail contains a single entry located at `('body',)`, with no field name after it.

What does that indicate, and what should the caller check?

- **option1** A required field is missing; the caller should compare the body against the model
- **option2** Several fields failed at once; the caller should read the remaining entries first
- **option3** The body never became structured data; the format or the content header is wrong
- **option4** The body was valid and too large; the caller should split it across two requests

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** validation-errors

**explanation**
A refusal that names no field means parsing never produced an object to examine, so checking field names is wasted effort. The usual causes are a body that is not valid JSON, such as a truncated request, or a body sent without the header announcing it as JSON. A missing field would be located at the field, several failures would produce several entries, and a size limit produces a different status entirely.

## FastAPI - MCQ - 3.1.9

**description**
A review service declares `body: str` with no upper limit. A client submits a review of forty megabytes. The request is accepted, and the failure appears later when a database column refuses the value.

Which constraint addresses this, and what does it actually buy?

- **option1** A pattern, which restricts the review text to a fixed and predictable format
- **option2** A minimum length, which stops the empty submissions that cause the same fault
- **option3** A required marker, since the field being optional is what permits any size
- **option4** A maximum length, which turns a failure deep inside into a refusal at the door

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** fields-and-validation-rules

**explanation**
A text field with no upper limit accepts whatever is sent, and something downstream eventually objects: a column, a log line, a page that takes a minute to render. A maximum length is a protection rather than tidiness, because it moves an unpredictable failure deep inside the system to a clear refusal the caller can act on. A pattern is wrong for free text with real variation, and neither a minimum nor a required marker bounds the size.

## FastAPI - MCQ - 3.1.10

**description**
A response model for an order declares a `status` field. A developer removes it while tidying, on the grounds that no code inside the service reads it.

Why is that reasoning unsound?

- **option1** The field is still stored, so removing it from the model wastes the column
- **option2** An output model is published, so removing a field breaks every caller reading it
- **option3** Removing a field from a model is refused unless the database column goes too
- **option4** The field will reappear anyway, since the handler still returns the whole record

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** response-models

**explanation**
An output model is part of what has been published to callers, and what your own service reads is irrelevant to that. Removing a field breaks every consumer that reads it, which makes it a deliberate decision about compatibility rather than a tidying change. The stored column is unaffected, nothing refuses the edit, and the response model is precisely what stops the handler's extra fields from going out.

---

# Chapter 4 - Designing Robust API Contracts

## FastAPI - MCQ - 4.1.1

**description**
A service exposes these addresses:

```
POST /createInvoice
GET  /invoice/list
POST /invoice/4471/markPaid
GET  /getInvoicesByCustomer/88
```

Which redesign follows resource-oriented conventions?

- **option1** `POST /invoices/create`, `GET /invoices/list`, `PATCH /invoices/4471/paid`
- **option2** `POST /invoice`, `GET /invoice`, `PATCH /invoice/4471`, `GET /invoice?customer=88`
- **option3** `POST /invoices`, `GET /invoices`, `PATCH /invoices/4471`, `GET /invoices?customer=88`
- **option4** `POST /invoices`, `GET /invoices/all`, `PUT /invoices/4471/status`, `GET /customers/88`

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** resource-oriented-api-design

**explanation**
Collections are plural, paths contain no verbs, and marking an invoice paid is a change of state on the invoice rather than an endpoint of its own. Filtering by customer is a narrowing of the same collection, so it belongs in the query string. The first keeps `create` and `list` in paths, the second uses a singular collection, and the fourth adds `all` and returns a customer where invoices were asked for.

## FastAPI - MCQ - 4.1.2

**description**
A menu service offers `PUT /dishes/{id}` and implements it by updating only the fields present in the body, leaving the others untouched. A caller who has read the documentation sends a body omitting `is_vegetarian`, expecting the flag to be cleared.

What is the problem with this implementation?

- **option1** The endpoint behaves as `PATCH` while its method promises full replacement
- **option2** `PUT` may not be used on an existing resource, only on one being created
- **option3** Omitting a field is invalid in `PUT`, so the request should have been refused
- **option4** The caller misread the documentation, since `PUT` never clears any field

**answer** 1
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** http-methods-and-update-semantics

**explanation**
`PUT` means replace this with exactly what I am sending, so an omitted field is an instruction to clear it. Implementing it as a partial update works, and the first caller who relies on `PUT` clearing a field is confused in a way they cannot debug from outside the service. Either honour the method or offer `PATCH` instead. `PUT` is the normal method for replacing an existing resource, and omission is meaningful rather than invalid.

## FastAPI - MCQ - 4.1.3

**description**
A service returns failures in four different shapes depending on which handler produced them. Support wants to add a request identifier to every error response so failures can be traced.

Which arrangement makes that a single change?

- **option1** Add the identifier to each handler's error response, guided by a written checklist
- **option2** Return the identifier in a response header, so no error body needs to change
- **option3** Ask callers to send their own identifier and echo it back in whatever shape arrives
- **option4** Raise typed exceptions and build every error body in one place that handles them

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
When one function produces every error response, adding a field is one edit and every error in the service gains it. Written out at each site it is twenty edits and one that gets missed, which is how four shapes arose in the first place. A header helps a little and leaves the four shapes in place, and asking callers to supply an identifier does not give support one for the failures where no caller sent it.

## FastAPI - MCQ - 4.1.4

**description**
A nightly export reads orders in pages of one hundred using an offset, sorted by creation time. Orders are being placed while the export runs. The finished file contains one order twice and is missing another.

What explains both faults?

- **option1** The page size is too large, so the final page overlaps the one before it
- **option2** Rows shifted between pages as new orders were inserted during the run
- **option3** The export read the same page twice because the offset failed to advance
- **option4** Two orders share a creation time, so the database returned one of them twice

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** api-pagination

**explanation**
An offset counts positions in a result that is being recalculated on every request. An insertion before the current position pushes every later row down by one, so a row that was at position 100 moves to 101 and is read again, while an unlucky one is stepped over. Both symptoms come from the same cause. Page size does not create overlap, and a repeated offset would duplicate a whole page rather than a single order.

## FastAPI - MCQ - 4.1.5

**description**
A dishes endpoint accepts `?sort_by=` and passes the value straight into the database query as the column to order by. A reviewer objects.

What is the strongest reason, and the remedy?

- **option1** The value names a column, so it must come from a fixed set the service defines
- **option2** Sorting is expensive, so the parameter should be limited to indexed columns only
- **option3** The parameter should be named `order_by`, which is the widespread convention
- **option4** Sorting belongs in the client, since the service cannot know the caller's intent

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** filtering-sorting-and-search

**explanation**
Any parameter whose value ends up naming a field, a column, a table or an operation must be checked against a set you wrote down, because otherwise the caller is choosing part of your query. Beyond the injection risk, it also exposes columns you never meant to sort by and turns every internal rename into a broken contract. Cost and naming are lesser concerns, and sorting a large collection in the client requires sending all of it.

## FastAPI - MCQ - 4.1.6

**description**
A team is reviewing four proposed changes before a release:

1. Adding an optional query parameter to an existing endpoint.
2. Lowering a quantity field's maximum from ten to three.
3. Adding a new field to a response body.
4. Making an existing optional input required.

Which are breaking changes for existing callers?

- **option1** Only the fourth, since the others leave every existing request still valid
- **option2** The second and fourth, and the third for callers that validate responses strictly
- **option3** The second, third and fourth, since only adding an optional input is ever safe
- **option4** All four, because any change to a published contract breaks somebody

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** openapi-contracts

**explanation**
Tightening a constraint is breaking even though nothing was removed: a request that worked yesterday is refused today and the caller sees no change in their own code. Making an optional input required breaks anybody who omitted it. Adding a response field is safe for callers that ignore what they do not recognise, which is most, and breaks the ones that validate strictly, so it is worth knowing which kind you have. An optional query parameter breaks nobody.

## FastAPI - MCQ - 4.1.7

**description**
A service needs to rename a response field from `cost` to `total_price`. The team is deciding whether this requires a new version of the API.

Which approach should be tried first?

- **option1** Publish a new version immediately, since renaming a field is always breaking
- **option2** Rename it and tell callers, since a rename is visible in the generated document
- **option3** Return both fields for a period, mark the old one deprecated, and remove it later
- **option4** Keep the old name and add the new meaning to it, avoiding any change at all

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** api-versioning

**explanation**
A rename is breaking done directly and does not have to be done directly. Sending both names, announcing the deprecation and removing the old one once callers have moved costs one duplicated field for a while and breaks nobody. A whole new version of a service for one field is a bad trade and should be reserved for changes with no such path, such as a restructured resource. Renaming and announcing it still breaks every caller on the day.

## FastAPI - MCQ - 4.1.8

**description**
A payments endpoint accepts an idempotency key. A client sends a key, the reply is lost, and the client retries with the same key. Later, a different client bug sends the same key with a completely different body.

How should the endpoint respond in each case?

- **option1** Both should return the first stored response, since the key identifies the request
- **option2** Both should be refused, since any key may be presented only once in any case
- **option3** The retry gets `201` again; the differing body is treated as a separate request
- **option4** The retry gets the stored response with `200`; the differing body is a conflict

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** idempotent-apis

**explanation**
A key identifies an intention, so the honest retry receives exactly what the original produced, including the same identifier, and the status is `200` rather than `201` because nothing was created this time. The same key carrying a different body means two intentions were given one key, and returning the first response would be misleading, so a refusal naming the conflict is correct. That requires storing a fingerprint of the original body alongside the response.

## FastAPI - MCQ - 4.1.9

**description**
An upload endpoint saves each file under the name the client supplied. A file arrives named `../../etc/passwd`, and it is accepted.

Which single change removes this class of problem most completely?

- **option1** Generate your own filename and keep the supplied one only as a plain label
- **option2** Strip every occurrence of `..` and `/` from the filename before saving it
- **option3** Reject any filename containing characters outside letters, digits and dots
- **option4** Store uploads on a separate disk so a traversal cannot reach system files

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** forms-and-file-uploads

**explanation**
Never using the caller's filename removes the problem rather than filtering for it, and filtering is harder than it looks once encodings and alternative separators are considered. Generating your own name means no supplied text ever reaches the filesystem. Stripping and character rules are attempts to guess every hostile form in advance, and a separate disk narrows the damage while leaving the endpoint under the caller's control.

## FastAPI - MCQ - 4.1.10

**description**
An error response reports a single message, `"validation failed"`, when a request contained two faults: a quantity above its maximum and a missing dish identifier inside the fourth item.

Which two properties should the response have instead?

- **option1** A stack trace and the offending values, so support can reproduce it exactly
- **option2** A separate response per fault, so the caller handles them one at a time
- **option3** Every fault listed, each located, and a stable code the client can branch on
- **option4** A human message only, since codes and locations are internal implementation

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
Collapsing several faults into one message means the caller fixes one thing, resends and learns about the next, which is a round trip per mistake. Each fault also needs a location, so a failure inside a nested list reads as something like `items.3.dish_id`. The code matters because a client that behaves differently for a missing order and a permission failure needs something reliable to branch on: statuses are too coarse and messages get reworded. A stack trace exposes internals to the caller.
