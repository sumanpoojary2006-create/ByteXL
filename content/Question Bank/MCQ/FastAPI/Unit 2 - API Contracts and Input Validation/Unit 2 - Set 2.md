# Unit 2 - API Contracts and Input Validation - MCQ Set 2

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - C.S.Q` where **C** is the chapter number running across the whole course, **S** is the set, and **Q** is the question number.

| Chapter number | Course chapter |
| --- | --- |
| 3 | 2.1 Request Validation with Pydantic |
| 4 | 2.2 Designing Robust API Contracts |

**Set 2 is the reserve bank: twenty questions per chapter.**
Every subtopic in Set 1 has at least two replacements here, so any Set 1 question can be swapped out without losing coverage. No scenario is reused from Set 1.

## Subtopic coverage

**Chapter 3** (8 subtopics, 20 questions)

| Subtopic | Covered by |
| --- | --- |
| `pydantic-models` | 3.2.11, 3.2.12 |
| `fields-and-validation-rules` | 3.2.13, 3.2.14, 3.2.15 |
| `nested-and-collection-models` | 3.2.16, 3.2.17, 3.2.18 |
| `custom-validation` | 3.2.19, 3.2.20, 3.2.21 |
| `request-and-response-schemas` | 3.2.22, 3.2.23 |
| `response-models` | 3.2.24, 3.2.25, 3.2.26 |
| `serialization-and-model-configuration` | 3.2.27, 3.2.28 |
| `validation-errors` | 3.2.29, 3.2.30 |

**Chapter 4** (9 subtopics, 20 questions)

| Subtopic | Covered by |
| --- | --- |
| `resource-oriented-api-design` | 4.2.11, 4.2.12 |
| `http-methods-and-update-semantics` | 4.2.13, 4.2.14 |
| `api-errors-and-exception-handling` | 4.2.15, 4.2.16, 4.2.17 |
| `api-pagination` | 4.2.18, 4.2.19 |
| `filtering-sorting-and-search` | 4.2.20, 4.2.21 |
| `openapi-contracts` | 4.2.22, 4.2.23 |
| `api-versioning` | 4.2.24, 4.2.25 |
| `idempotent-apis` | 4.2.26, 4.2.27, 4.2.28 |
| `forms-and-file-uploads` | 4.2.29, 4.2.30 |

---

# Chapter 3 - Request Validation with Pydantic

## FastAPI - MCQ - 3.2.11

**description**
A developer building a model asks where the validation is triggered, expecting a `validate()` call somewhere in the handler.

What actually causes the checking to happen?

- **option1** Constructing the object, which either succeeds or raises without producing one
- **option2** The first attribute access, which resolves the field and checks it at that point
- **option3** Calling `model_dump()`, which walks the fields and reports the failures found
- **option4** The response being built, since the check runs as the object is serialised

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** pydantic-models

**explanation**
Creating the object is the check. If the line returns an object at all, every rule the class declares has already been satisfied, and if the data does not match then no object exists and an exception was raised instead. There is nothing to remember to call. `model_dump` converts an object that is already valid, and neither attribute access nor serialisation performs the checking.

## FastAPI - MCQ - 3.2.12

**description**
Two developers debate whether to read an incoming order as a plain dictionary or as a declared model. One argues that a dictionary is simpler because it needs no class.

Which advantage of the model is most relevant to correctness rather than to style?

- **option1** Fields are reached with a dot, which reads more naturally than square brackets
- **option2** A model can be given methods, so behaviour lives beside the data it works on
- **option3** A mistyped field name is caught as you type rather than when the line runs
- **option4** A model prints more helpfully in a terminal while a program is being debugged

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** pydantic-models

**explanation**
A mistyped attribute is flagged by an editor immediately, while a mistyped dictionary key is discovered when that line runs, which may be in front of a user. That is a difference in when faults are found rather than in how the code looks. The remaining three are genuine benefits and all of them are about convenience and readability.

## FastAPI - MCQ - 3.2.13

**description**
A model declares `servings: int = 1` and `nickname: str | None = None`.

Which statement about these two fields is accurate?

- **option1** Both are optional, and both may legitimately be set to nothing by a caller
- **option2** Both are required, since supplying a default does not make a field optional
- **option3** `servings` is optional and can never hold nothing; `nickname` may hold nothing
- **option4** `servings` may hold nothing, because any field with a default accepts it

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** fields-and-validation-rules

**explanation**
A default makes a field optional, so both may be left out. What a field may *hold* is decided by the type: `servings` is declared as a whole number, so nothing is not a permitted value and leaving it out yields `1`. Only `nickname` admits nothing, because `| None` says so explicitly. Optional and nullable are separate properties and it is worth keeping them apart.

## FastAPI - MCQ - 3.2.14

**description**
A team adds `pattern` to an email field to reject addresses that are not well formed. Support then receives complaints from people whose addresses are refused, and the addresses turn out to be valid.

What is the lesson?

- **option1** The pattern should be applied after the value has been normalised to lower case
- **option2** Patterns must be compiled once, or the matching becomes unreliable at load
- **option3** The field should carry a maximum length as well, so the pattern has less to match
- **option4** Real addresses vary more than most patterns allow, so a wrong one is worse

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** fields-and-validation-rules

**explanation**
A pattern is right for a value with a genuinely fixed format, such as a product code or a postcode, and wrong for anything with real-world variation. A pattern that rejects valid addresses is worse than no pattern at all, because the person affected can do nothing about it and simply leaves. Case, compilation and length are all beside the point here.

## FastAPI - MCQ - 3.2.15

**description**
A field is declared `quantity: int = Field(gt=0, le=20)`. Four requests arrive carrying `0`, `1`, `20` and `21`.

Which are accepted?

- **option1** Only `1`, since the other three all sit on or beyond a declared boundary
- **option2** `0`, `1` and `20`, because `gt` and `le` both include the stated value
- **option3** `1` and `20`, because the lower bound excludes zero and the upper includes twenty
- **option4** `1`, `20` and `21`, because the upper bound is the first value that is refused

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** fields-and-validation-rules

**explanation**
`gt` means strictly greater than, so zero is refused and one is the smallest accepted value. `le` means less than or equal, so twenty is accepted and twenty-one is not. The distinction between the inclusive and exclusive forms is the whole content of the declaration, and reading it wrongly produces a boundary that is off by one in a way tests rarely catch.

## FastAPI - MCQ - 3.2.16

**description**
A model declares `address: Address`, where `Address` is itself a model. A request body arrives whose `address` value is an ordinary JSON object.

What does the handler receive?

- **option1** An `Address` object, converted and checked, with attribute access available
- **option2** The original dictionary, since nested values are passed through untouched
- **option3** An `Address` object only if the handler asks for the conversion explicitly
- **option4** A dictionary whose values have been checked but whose type is unchanged

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** nested-and-collection-models

**explanation**
Plain dictionaries go in, because that is what reading a request body produces, and real objects come out. Each nested value is converted into the declared model and checked on the way, so the handler works with attribute access all the way down. `model_dump()` turns the whole tree back into dictionaries when that is what you need.

## FastAPI - MCQ - 3.2.17

**description**
A service accepts a set of extras where the keys are dish identifiers chosen by the customer, so the names cannot be known in advance. A developer proposes declaring a model for them.

What should be declared instead, and why?

- **option1** A list of models, each holding a key and a value, since keys must be fields
- **option2** A model with a catch-all field that collects whatever names happen to arrive
- **option3** A plain string, with the service parsing the pairs out of it after validation
- **option4** A dictionary type, because the keys are themselves data rather than field names

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** nested-and-collection-models

**explanation**
A model is right when you know the field names in advance and can write them down, which is what makes them part of the design. When the keys are chosen by the caller they are data, and a dictionary type with declared key and value types is the honest declaration. A list of pairs is workable and more awkward for callers, and parsing a string by hand discards the checking entirely.

## FastAPI - MCQ - 3.2.18

**description**
A model declares `items: list[Item]` with at least one item required. A caller sends an empty list, and the refusal locates the failure at `('items',)` with no index after it.

Why is there no index?

- **option1** Indices are omitted whenever more than one element would have failed the check
- **option2** The problem is the list itself rather than anything in it, so nothing is indexed
- **option3** The index is always dropped for the first failure reported in any response
- **option4** An empty list is not structured data, so no location can be produced for it

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** nested-and-collection-models

**explanation**
The location reads as a path to the thing at fault. A bad value inside an element points at the field, the element number and the field within it. An empty list has no element to blame, so the path stops at the field itself, which tells the caller the list as a whole is the problem. Indices are not dropped by position or by count.

## FastAPI - MCQ - 3.2.19

**description**
A validator must reject a delivery slot that falls outside working hours.

How should the rejection be signalled?

- **option1** Raise `ValueError`, which is folded into the same structure as the built-in checks
- **option2** Return `False`, which the framework reads as the value having failed its check
- **option3** Raise `ValidationError` directly, so the response carries the right status code
- **option4** Return `None`, which marks the field as unusable and stops the request there

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** custom-validation

**explanation**
Raising `ValueError` is the mechanism, and it is caught and folded into the same structure as every built-in check, so a custom rule and a missing field produce responses of the same shape. Returning `False` stores the value `False` in the field. Returning `None` empties it silently. Raising the framework's own error type directly is not the supported route.

## FastAPI - MCQ - 3.2.20

**description**
A validator on a field declared `int` begins by checking whether the value it received is text, and converts it if so.

What is wrong with that defensive step?

- **option1** Nothing, since a validator should never assume anything about its input
- **option2** Conversion inside a validator is refused, because the type is already fixed
- **option3** A validator runs after conversion, so the value is already a whole number
- **option4** The check runs on every request, which makes validation noticeably slower

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** custom-validation

**explanation**
Validators run after the declared type has been applied, so a validator on a whole-number field receives a whole number, and a value that could not become one has already caused the request to be refused. The defensive branch is unreachable, which is worse than merely wasteful, because it suggests the author expects a case that cannot occur and may hide a real misunderstanding. Nothing forbids conversion, and the cost is negligible.

## FastAPI - MCQ - 3.2.21

**description**
A validator rejects an invalid discount code with the message `"invalid input"`. A partner integrating with the service reports spending an afternoon on it.

What should the message have done?

- **option1** Named the internal rule that failed, so support can find it in the source quickly
- **option2** Said what was expected and what arrived, since it is read by whoever must fix it
- **option3** Given only a code, leaving the wording to whatever client displays the failure
- **option4** Echoed the whole request body, so the partner can see everything that was sent

**answer** 2
**difficulty** easy
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** custom-validation

**explanation**
The message is read by the person who has to fix the request, so it should say what was expected and what arrived. Naming an internal rule helps your team and not the partner. A code alone leaves the caller with nothing to act on when no client has been written yet. Echoing the whole body puts every submitted value into the reply and into any log recording replies, which is a poor default when a field may be sensitive.

## FastAPI - MCQ - 3.2.22

**description**
An input model for creating a booking includes a `customer_id` field, on the grounds that the service needs to know whose booking it is.

Why is that a serious mistake?

- **option1** The field duplicates information already present in the request's own address
- **option2** Identifiers should be text rather than numbers, so the type is wrong as declared
- **option3** The value will be ignored, since the framework strips unknown fields on input
- **option4** It lets any caller create a booking against somebody else's account by supplying it

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** request-and-response-schemas

**explanation**
Who the caller is must never appear on an input model, because anything on it is chosen by whoever sends the request. The identity comes from the credential presented, which the server establishes and the caller cannot forge by editing a body. The other three describe smaller issues, and the third is untrue: a declared field is read rather than stripped.

## FastAPI - MCQ - 3.2.23

**description**
A team has one model used for input, storage and output. A reviewer proposes splitting it into three.

Which pair of problems does the single model create?

- **option1** Slower validation, and a class too large for anybody to hold in their head
- **option2** Callers can set fields the server owns, and internal fields are returned to them
- **option3** Database columns and JSON names must match, and neither side may be renamed
- **option4** Optional fields become required, and required fields cannot be given defaults

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** request-and-response-schemas

**explanation**
The three models answer three different questions, and merging them means every field is simultaneously acceptable as input and permitted as output. So a caller can set an identifier, a status or a price the server is supposed to own, and a cost price or an internal note is returned to anybody who asks. Size and speed are minor, and neither renaming nor optionality is affected.

## FastAPI - MCQ - 3.2.24

**description**
A handler returns a record whose `quantity` is the string `"2"`, and the endpoint declares a response model where `quantity` is an `int`.

What does the caller receive?

- **option1** The number `2`, because the same conversion rules apply on the way out
- **option2** The string `"2"`, since a response model filters fields but does not convert them
- **option3** A `500`, because a response that does not match its model is a service defect
- **option4** The field omitted, since a value of the wrong type cannot be represented

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** response-models

**explanation**
A response model converts as well as filters, and the coercion rules that apply to an incoming body apply to an outgoing one, so an unambiguous string becomes the declared number. That is worth knowing in both directions: it tidies a reply, and it means a genuinely wrong type will be reported rather than quietly reaching the caller.

## FastAPI - MCQ - 3.2.25

**description**
An endpoint returns a partial view of a profile. The team wants the reply to distinguish between a field that holds no value and a field that is simply not part of this view.

Which setting expresses that?

- **option1** Declaring every field optional, so absent fields are represented as nothing
- **option2** Excluding unset fields, so only what was actually set appears in the reply
- **option3** Excluding fields whose value is nothing, so empty values never leave at all
- **option4** Declaring a second model, since one model cannot express a partial view

**answer** 2
**difficulty** hard
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** response-models

**explanation**
Excluding unset fields sends only what somebody actually set, which is exactly the distinction wanted: a field present with nothing in it means there is no value, and a field absent means it is not part of this view. Excluding by value collapses the two cases, since a field deliberately set to nothing disappears alongside one never set. Making everything optional does not carry the distinction, and a second model is unnecessary here.

## FastAPI - MCQ - 3.2.26

**description**
A team declares response models on endpoints that return payment records and account records, and leaves them off endpoints returning dishes and categories, reasoning that those hold nothing sensitive.

Why is that reasoning risky?

- **option1** Endpoints without a response model are noticeably slower to serialise
- **option2** The generated documentation cannot describe an endpoint with no declared model
- **option3** Callers cannot tell which endpoints are safe without reading the source
- **option4** Which records are sensitive changes over time, and nobody revisits old endpoints

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** response-models

**explanation**
A dish record today acquires a supplier cost or an internal margin next year, added by somebody who never read that endpoint, and it leaves silently because nothing states what may go out. Declaring a response model everywhere costs a few lines and removes the need for anybody to predict which records will become sensitive. The documentation point is real and is a smaller consequence of the same omission.

## FastAPI - MCQ - 3.2.27

**description**
A service must send monetary amounts and long identifiers to a partner in JSON.

Which pair of choices avoids the known pitfalls?

- **option1** Amounts as whole numbers of the smallest unit; identifiers as strings
- **option2** Amounts as decimal numbers rounded to two places; identifiers as numbers
- **option3** Amounts as strings with a currency symbol; identifiers as nested objects
- **option4** Amounts and identifiers both as numbers, with a note in the documentation

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** serialization-and-model-configuration

**explanation**
Fractions such as one tenth cannot be held exactly in the way most languages store decimals, so repeated arithmetic accumulates an error that shows up in a total somebody checked by hand; a whole number of paise removes fractions entirely. Identifiers beyond about sixteen digits lose precision in some readers, and nothing is lost by sending them as text because nobody does arithmetic on an identifier. A currency symbol inside the value forces every reader to parse it out.

## FastAPI - MCQ - 3.2.28

**description**
A team sends timestamps as `"03/09/2026 14:30"` in the local time of the office, and a partner in another country misreads several of them.

Which change fixes both the ordering and the ambiguity?

- **option1** Add a field naming the time zone the timestamps were recorded in
- **option2** Send the local time and require partners to apply the offset themselves
- **option3** Send `"2026-09-03T14:30:00Z"`, which is ordered largest first and states its zone
- **option4** Send a count of seconds since an agreed origin, removing text from the problem

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** serialization-and-model-configuration

**explanation**
The standard text form puts the largest unit first, so it sorts correctly as plain text and cannot be read day-first or month-first by mistake, and the trailing marker states the zone. Sending times in a universal zone and letting whatever displays them convert is the accompanying habit. A separate zone field asks every reader to combine two values correctly, and a count of seconds is unambiguous and unreadable by a person.

## FastAPI - MCQ - 3.2.29

**description**
A caller reads a refusal whose first location element is `query`, though they believe the value was sent in the body.

What have they learned?

- **option1** The service reads that field from the query string, so the documentation is wrong
- **option2** The body was rejected first, and the remaining checks fell back to the query string
- **option3** Locations name the model rather than the request, so `query` is a model name here
- **option4** Their request put the value in the query string, which is a fault in how they built it

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** validation-errors

**explanation**
The first element of a location is the part of the request the value came from: body, query, path, header or cookie. A caller who believes they are sending something in the body and reads `query` has learned something specific about how their client is built, from one word. Nothing falls back between parts of a request, and the location describes the request rather than a model.

## FastAPI - MCQ - 3.2.30

**description**
A team is deciding whether to keep the `input` field, which echoes the received value, in the validation errors their public service returns.

What is the argument for removing it?

- **option1** It makes responses larger, which matters on the mobile connections callers use
- **option2** A rejected value may be sensitive, and it is now in the reply and in the logs
- **option3** Callers already know what they sent, so the field can never tell them anything new
- **option4** It reveals which fields exist, letting somebody map the model by trial and error

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** validation-errors

**explanation**
Echoing the received value is genuinely useful while building and carries a cost on a service other people call: a refused password, token or identity number is now in the response body and in anything that records responses. Callers do not always know what they sent, since a client may have transformed it, so the field does inform. Size is trivial, and the field names are already public in the generated documentation.

---

# Chapter 4 - Designing Robust API Contracts

## FastAPI - MCQ - 4.2.11

**description**
A team is listing resources for a hospital service and has written down: patients, appointments, prescriptions, and a proposed `/dailySummary` endpoint that returns counts for a date.

Which observation about the summary is correct?

- **option1** It should be `/summaries/daily`, since every address must name a plural collection
- **option2** It is a report rather than a resource, and forcing it into the pattern helps nobody
- **option3** It must be removed, because an address that is not a resource cannot be offered
- **option4** It should be nested under patients, since the counts are derived from patient records

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** resource-oriented-api-design

**explanation**
Resource-oriented design covers most of a service and not all of it. A computed report is not a thing with an identity that can be fetched, replaced and deleted, and dressing it as one produces an address that misleads. Naming the exception honestly is better than a plural that names nothing. Nesting it under patients would claim it belongs to a particular patient.

## FastAPI - MCQ - 4.2.12

**description**
A team must decide whether reviews should be addressed as `/reviews/{id}` or only as `/dishes/{dish_id}/reviews/{id}`.

Which consideration decides it?

- **option1** The number of reviews expected, since deep nesting is slower to route
- **option2** Whether reviews are stored in their own table separate from dishes
- **option3** Whether a review is ever referred to on its own, without mentioning its dish
- **option4** Whether the team expects to add a third level of nesting at some later point

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** resource-oriented-api-design

**explanation**
A thing referred to independently deserves a top-level address; a thing that only ever exists inside another is a candidate for nesting. If somebody can sensibly link to a single review, it has an identity of its own and should be reachable without naming the dish, with the nested form kept as a listing. Storage layout, volume and future nesting are not what the address should be reporting.

## FastAPI - MCQ - 4.2.13

**description**
A service exposes `GET /subscriptions/{id}/renew`, which renews a subscription and charges the card on file. It works correctly in testing.

What will happen once it is in use, and why?

- **option1** Renewals will occur that nobody asked for, since anything may issue a `GET`
- **option2** Nothing, provided the address is never published in any documentation
- **option3** Renewals will fail intermittently, because `GET` requests may not carry a body
- **option4** Charges will be duplicated, because `GET` is retried automatically on failure

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** http-methods-and-update-semantics

**explanation**
`GET` carries a promise to change nothing, and a great deal of software relies on it: browsers fetching links in advance, link checkers, scanners, crawlers. Once a change sits behind one, every such visitor performs it. Keeping the address unpublished does not help, since it appears in logs and in a browser's history. The renewal needs no body, and automatic retrying is not the mechanism at work.

## FastAPI - MCQ - 4.2.14

**description**
A team implements `PATCH /profiles/{id}` and returns `204 No Content` with an empty body, reasoning that the caller already knows what it sent.

What does that cost the caller?

- **option1** Nothing, since `204` is the correct status for an update that succeeded
- **option2** A second request, because the status alone cannot report a successful update
- **option3** Knowledge of the resource's new state, which may differ from what was sent
- **option4** The ability to retry safely, since no identifier is returned to match against

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** http-methods-and-update-semantics

**explanation**
The caller knows what it sent and does not know what the resource now looks like: other fields may have changed as a consequence, a timestamp will have moved, a status may have been recalculated. Returning the updated resource saves a second request and removes a class of bug where the caller's copy drifts out of step. `204` is a legal status here, and a body would need to be genuinely absent rather than `{}` if it is used.

## FastAPI - MCQ - 4.2.15

**description**
A client needs to behave differently when an order is missing from when the caller lacks permission to see it. Both currently return `404` with the message `"not found"`.

What should the response carry so the client can branch reliably?

- **option1** A distinct status code for each, since the status is what clients are meant to read
- **option2** A longer message, worded so the two cases can be told apart by reading it
- **option3** The stack trace, which differs between the two and can be matched against
- **option4** A stable machine-readable code alongside the message, such as `order_not_found`

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
The status code is too coarse, because many different problems share a `404`, and messages are unreliable because they get reworded and translated. A stable code is the thing a client can branch on and is the field most often omitted. Returning `404` for a permission failure is itself a deliberate choice, made so that the existence of a record is not revealed. A stack trace should never reach a caller.

## FastAPI - MCQ - 4.2.16

**description**
A team is choosing the audience for the `message` field in their error responses.

Who should it be written for?

- **option1** The end user, since the message is likely to be displayed on a screen as it is
- **option2** A developer reading a failed response, with user-facing wording handled elsewhere
- **option3** The support team, so it should name the internal component that failed
- **option4** A log aggregator, so it should be terse and formatted for machine parsing

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
The message is for a person, and that person is a developer reading a failed response. A message safe to show directly to a user involves language, tone and translation, which the service is not well placed to decide, so the client owns that using the stable code. Naming internal components tells a caller about your architecture, and machine parsing is what the code field is for.

## FastAPI - MCQ - 4.2.17

**description**
A service catches every exception in a single handler and returns `500` with the message `"something went wrong"`, so that no internal detail can leak.

Which criticism is fair?

- **option1** Catching every exception is refused by the framework, so this cannot work
- **option2** The message should include the exception type, which reveals nothing sensitive
- **option3** Faults the caller could fix are reported as the service's own, so they cannot act
- **option4** A single handler is slower, since every exception passes through one function

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** api-errors-and-exception-handling

**explanation**
Collapsing everything into `500` tells every caller the service failed, including the ones who sent a bad field, asked for something that does not exist or lacked permission. Those are all things the caller can fix and now cannot see. Typed exceptions mapped to distinct statuses and codes give a useful answer while still keeping internals out. Exception types often do reveal implementation detail, and the performance point is negligible.

## FastAPI - MCQ - 4.2.18

**description**
An endpoint returns a bare JSON array of results and takes `limit` and `offset`. The team later wants to include the total number of matches.

Why is adding it awkward?

- **option1** A bare array has nowhere to put it, and wrapping the items now breaks every caller
- **option2** Totals cannot be computed without reading the whole collection on every request
- **option3** The total belongs in a header, and headers may not carry numeric values
- **option4** Adding a field to a response is always a breaking change for existing callers

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** api-pagination

**explanation**
A bare list leaves nowhere to put a total or a continuation, and changing the top level from an array to an object breaks every caller that reads it, which is why the envelope is worth having from the first version even when it holds only the items. Adding a field inside an existing object is normally safe; it is the change of shape that hurts.

## FastAPI - MCQ - 4.2.19

**description**
A collection is paginated with an offset and sorted by `city`, a column in which many rows share the same value.

What can go wrong, and why?

- **option1** Nothing, since the sort makes the order stable regardless of repeated values
- **option2** Rows may appear twice or be skipped, because rows sharing a value have no fixed order
- **option3** The sort will be rejected, because a column with repeated values cannot be ordered
- **option4** Only the last page is affected, since ties accumulate towards the end of the run

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** api-pagination

**explanation**
"The next ten" is meaningless unless the collection has a definite order, and a sort on a column with repeated values is not definite: rows sharing a value may come back in a different order on each request, so the same row can fall on two pages or on none. The remedy is to add a unique tie-breaker, usually the identifier, as a second sort key. This is the same failure as insertion during a run, from a different cause.

## FastAPI - MCQ - 4.2.20

**description**
A search endpoint accepts `?tag=` and callers need to filter by several tags at once.

How should that be expressed and declared?

- **option1** A single comma-separated value, split by the service after it has been received
- **option2** A JSON array encoded into the query string and then parsed out by the handler
- **option3** A request body on the search endpoint, since a query string holds one value per name
- **option4** The parameter repeated, with the declaration typed as a list to collect them

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** filtering-sorting-and-search

**explanation**
A query string permits the same name more than once, and declaring the parameter as a list is what collects them all; declared as a plain string, only one value survives, which is a quiet way to lose a filter. Comma separation works and forces every caller to escape commas inside values. Encoded JSON in a query string is awkward to write by hand, and a body on a read cannot be shared as a link.

## FastAPI - MCQ - 4.2.21

**description**
A caller filters with `?vegitarian=true`, misspelled. The service ignores parameters it does not recognise and returns the whole collection.

What does the caller conclude, and what is the design question?

- **option1** That every dish is vegetarian; the team must decide whether to refuse unknown filters
- **option2** That the filter is unsupported, since an unchanged result is a clear signal of that
- **option3** That the service is broken, so the remedy is a clearer error page for bad requests
- **option4** That the collection is empty, because a failed filter matches nothing by default

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** filtering-sorting-and-search

**explanation**
A silently ignored filter returns everything with no indication that it did nothing, so the caller reads the full collection as the filtered result and believes every dish is vegetarian. Whether to reject unknown parameters is a judgement call with costs either way, and the point is to make it deliberately rather than inherit it. An unchanged result is not a signal, since the caller has nothing to compare it against.

## FastAPI - MCQ - 4.2.22

**description**
A team wants to be told automatically when a change breaks the published contract, rather than hearing it from a partner.

Which practice achieves that?

- **option1** Reviewing every pull request that touches a model, with two approvers required
- **option2** Publishing a changelog entry for each release, written by whoever made the change
- **option3** Saving the contract document at each release and comparing the current one against it
- **option4** Asking partners to run their integration tests against a staging copy before release

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** openapi-contracts

**explanation**
Keeping the generated document from each release and comparing it on every change turns compatibility into a build step: the build fails when a field disappears, a type changes or an optional input becomes required. Review, changelogs and partner testing all depend on somebody noticing, which is exactly what fails on the day a change looks harmless.

## FastAPI - MCQ - 4.2.23

**description**
A partner team asks whether they must hand-write the code that builds requests and reads responses for a newly published service.

What does the generated contract document make possible?

- **option1** Nothing beyond documentation, since the document only describes the service
- **option2** A test harness, though request building still has to be written by hand
- **option3** Automatic retries, because the document states which operations are safe to repeat
- **option4** A typed client generated in most common languages, regenerated when you change

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** api-contracts-and-input-validation
**subTopics** openapi-contracts

**explanation**
Tools read the document and produce a typed client, so the calling team does not hand-write request building, and regenerating after a change tells them immediately what broke. That is a large part of why publishing the document is worth doing at all. The document describes shapes rather than retry policy, so nothing about repetition safety is derived from it.

## FastAPI - MCQ - 4.2.24

**description**
A field named `price` used to exclude delivery and now includes it. No name changed, no field was added or removed, and every caller keeps working.

Why is this among the most dangerous changes possible?

- **option1** Callers will receive a validation error the first time the new value is out of range
- **option2** Nothing signals the change, so every caller keeps working and is now wrong about money
- **option3** The generated document will differ, so strict callers will reject the response outright
- **option4** The change cannot be reversed once callers have stored values under the old meaning

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** api-contracts-and-input-validation
**subTopics** api-versioning

**explanation**
A change of meaning with no change of shape is invisible to every automated check: the document is identical, the types match, nothing is refused. Every caller continues and every caller is now silently wrong, which is worse than a break they would notice on the day. A new name for the new meaning, with the old one deprecated, is the honest route.

## FastAPI - MCQ - 4.2.25

**description**
A service must restructure orders so that items are referenced separately rather than held inside the order. There is no field to add and no rename available; the shape is different.

What does this call for?

- **option1** A new version of the affected endpoints, with both served during a migration period
- **option2** A required flag on the existing endpoint, selecting which shape the caller wants
- **option3** Returning both shapes in one response, so callers read whichever they understand
- **option4** A silent change on a chosen date, announced to callers a fortnight in advance

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** api-versioning

**explanation**
Adding a field and deprecating a name resolve most changes and are worth exhausting first, and a restructured resource is one of the few cases where no such path exists. Serving both versions for a period lets callers move on their own schedule. A required flag breaks everybody immediately, both shapes in one response doubles the payload and leaves the old shape forever, and a silent change on a date is a break with a countdown.

## FastAPI - MCQ - 4.2.26

**description**
An endpoint accepts an adjustment: `PATCH /accounts/88` with body `{"balance_change": -500}`. A network failure causes the client to retry.

What is the outcome, and what design avoids it?

- **option1** The balance is unchanged, and the endpoint should return the new balance to confirm
- **option2** The retry is refused as a duplicate, and no design change is needed at all
- **option3** The balance falls by a thousand; setting a value rather than an adjustment avoids it
- **option4** The balance falls by five hundred, since adjustments are collapsed automatically

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** idempotent-apis

**explanation**
An update that describes an adjustment applies again on every repeat, so a retry deducts a second five hundred. An update that sets a value leaves the same result however many times it arrives. Preferring the setting form costs nothing and removes the problem entirely, which makes it the first thing to reach for before any key or deduplication machinery.

## FastAPI - MCQ - 4.2.27

**description**
A create endpoint accepts an idempotency key. The first request succeeds and returns `201`. The reply is lost and the client retries with the same key.

What should the second response be?

- **option1** `201` again with the same body, since the response must match the first exactly
- **option2** `200` with the same body and identifier, since nothing was created this time
- **option3** `409`, since a key that has already been used indicates a conflicting request
- **option4** `202`, since the service has accepted the retry and will reconcile it later

**answer** 2
**difficulty** hard
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** idempotent-apis

**explanation**
The body must be the same, including the identifier, because that is what the client lost and what it needs. The status should not be, since `201` asserts that something was created and the retry created nothing, which would mislead anybody counting creations. A conflict is the right answer only when the same key arrives with a different body, and nothing here is deferred for later reconciliation.

## FastAPI - MCQ - 4.2.28

**description**
A team stores each idempotency key it has seen, so a repeat can be recognised. Keys are kept forever, and only the key is recorded.

Which two problems does that arrangement have?

- **option1** Lookups slow as the table grows, and keys may collide between different clients
- **option2** Keys cannot be indexed, and a repeat cannot be told apart from a new request
- **option3** Clients must generate keys centrally, and the service cannot verify their format
- **option4** The store grows without limit, and a retry cannot be given the original response

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** api-contracts-and-input-validation
**subTopics** idempotent-apis

**explanation**
Recording only that a key was seen leaves nothing to return, so the retry knows it is a repeat and cannot give the client what it lost, which was the whole purpose. Keeping every key ever used grows without limit, and an expiry of about a day is far longer than any legitimate retry. Storing a fingerprint of the body alongside the response also lets the same key with a different body be refused honestly.

## FastAPI - MCQ - 4.2.29

**description**
An upload endpoint reads the whole file, then checks that it is under two megabytes and rejects it if not. The team plans to raise the cap to five hundred megabytes.

What has to change, and why?

- **option1** The limit must be enforced before the bytes arrive, by whatever sits in front
- **option2** The file must be read in chunks, since a single read cannot exceed a fixed buffer size
- **option3** The check must move after storage, since the size is only known once it is written
- **option4** Nothing, since the same check works at any size and simply takes a little longer

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** forms-and-file-uploads

**explanation**
Checking after reading is fine for a small cap and unacceptable for a large one, because the service accepts and holds the whole thing before deciding to refuse it, and a handful of concurrent uploads can exhaust memory or disk. A limit applied by the proxy or platform in front refuses the request before the bytes arrive at all. Storing first makes the situation worse rather than better.

## FastAPI - MCQ - 4.2.30

**description**
An upload endpoint accepts profile pictures. A file arrives declaring `Content-Type: image/png` and containing a script.

What does the declared type establish, and what should the service do?

- **option1** It establishes the format, so the service may store the file with confidence
- **option2** Nothing useful, so the service should accept every type and sort them out later
- **option3** It establishes the extension to use, so the service should trust it only for naming
- **option4** It is a claim by the sender; the service should check the first bytes for a signature

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** api-contracts-and-input-validation
**subTopics** forms-and-file-uploads

**explanation**
The declared type is supplied by whoever sent the request and proves nothing. Most formats begin with a recognisable signature, so reading the first few bytes and checking them turns a claim into a fact in a few lines. Storing on the strength of the claim is what the attack relies on, and using it for naming carries the same problem into the filename, which should be generated rather than derived from anything the caller sent.
