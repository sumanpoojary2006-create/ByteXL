# Unit 1 - Web and Backend Foundations - MCQ Set 1

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - C.S.Q` where **C** is the chapter number running across the whole course, **S** is the set, and **Q** is the question number.

| Chapter number | Course chapter |
| --- | --- |
| 1 | 1.1 Understanding the Web and Backend Systems |
| 2 | 1.2 Building Your First FastAPI Service |

**Set 1 is the upload set: ten questions per chapter, covering every subtopic in that chapter.**
Two subtopics per chapter carry a second question; those are the ones with the most to test.

## Subtopic coverage

**Chapter 1** (8 subtopics, 10 questions)

| Subtopic | Covered by |
| --- | --- |
| `client-server-model` | 1.1.1 |
| `http-requests-and-responses` | 1.1.2 |
| `http-methods-status-codes-and-headers` | 1.1.3, 1.1.9 |
| `json-and-content-types` | 1.1.4, 1.1.10 |
| `cookies-and-sessions` | 1.1.5 |
| `apis-and-backend-systems` | 1.1.6 |
| `rest-api-fundamentals` | 1.1.7 |
| `role-of-a-backend-developer` | 1.1.8 |

**Chapter 2** (8 subtopics, 10 questions)

| Subtopic | Covered by |
| --- | --- |
| `fastapi-project-setup` | 2.1.1 |
| `path-operations-and-route-handlers` | 2.1.2 |
| `path-parameters` | 2.1.3, 2.1.9 |
| `query-parameters` | 2.1.4 |
| `request-bodies-and-json` | 2.1.5, 2.1.10 |
| `automatic-api-documentation` | 2.1.6 |
| `testing-an-api-manually` | 2.1.7 |
| `fastapi-errors-and-debugging` | 2.1.8 |

## Question type mix

No question asks what a snippet prints. The types used are: requirement diagnosis, defect spotting in a raw HTTP message, method selection under a stated constraint, format-limit reasoning, state-handling diagnosis, duplication attribution, address design, responsibility placement, status-code attribution, content negotiation, dependency reasoning, dispatch reasoning, route-matching trace, input placement, refusal prediction, documentation drift, manual-testing choice, and error-evidence interpretation.

---

# Chapter 1 - Understanding the Web and Backend Systems

## FastAPI - MCQ - 1.1.1

**description**
A college society records attendance with a program on the secretary's laptop. Members can mark themselves present only while that laptop is switched on and joined to the campus network. The society now wants members to mark attendance from anywhere, at any hour, including during a weekend event off campus.

Which property is the current arrangement missing?

- **option1** It cannot format its replies in a way that a phone is able to read
- **option2** It has no means of establishing which member is marking attendance
- **option3** It is neither reachable from outside nor awake when nobody is there
- **option4** It keeps attendance in memory rather than writing it to a database

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** client-server-model

**explanation**
The complaint is about *when* and *from where* attendance can be marked, and those are the two properties a server provides: a fixed address something else can reach, and a process that keeps running unattended. The other three describe real concerns, and none of them is what stops a member marking attendance at nine on a Sunday evening. Identity and storage still matter once the program is reachable; formatting is a detail of the reply.

## FastAPI - MCQ - 1.1.2

**description**
A logistics integration keeps failing and the receiving service reports that the request had no body. The outgoing message is captured exactly as sent:

```http
POST /consignments HTTP/1.1
Host: api.rail-freight.in
Content-Type: application/json
Content-Length: 44
{"consignment": "RF88213", "wagons": 4}
```

Which single defect explains the report?

- **option1** The blank line that must separate the headers from the body is absent
- **option2** A `POST` request is not permitted to carry a body of its own
- **option3** The `Host` header has to appear after the other headers, not first
- **option4** The request line should carry the whole URL rather than only the path

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** http-requests-and-responses

**explanation**
The four parts of a request are the request line, the headers, a blank line, and the body, and the blank line is what tells the receiver the headers have ended. Without it the last header and the JSON run together, so the parser never reaches a body and reports that none arrived. `POST` carries a body by design, header order does not matter, and the path-only form of the request line is the normal one.

## FastAPI - MCQ - 1.1.3

**description**
A hospital's records service exposes an operation that discharges a patient. The operation must be safe for the ward system to send again if the network drops before a reply arrives, so that a repeat cannot discharge somebody twice or produce a second discharge record.

Which method and design meet that requirement?

- **option1** `GET /patients/4471/discharge`, since a read can be repeated freely
- **option2** `POST /discharges`, which creates a new discharge record on every call
- **option3** `DELETE /patients/4471`, so the repeat finds nothing left to remove
- **option4** `PUT /patients/4471/status` with a body setting status to discharged

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** http-methods-status-codes-and-headers

**explanation**
The requirement is idempotence: sending the message twice must leave the same result as sending it once. `PUT` replaces a value with the one stated, so setting the status to discharged a second time changes nothing. `POST` creates something new on every call, which is precisely the duplicate to avoid. `GET` must not change anything at all, so using it to discharge somebody misuses the method. `DELETE` is idempotent but removes the patient record rather than recording a discharge.

## FastAPI - MCQ - 1.1.4

**description**
A payroll service sends monthly salary figures to a partner as JSON. Amounts are written as ordinary JSON numbers, such as `48250.75`. After several months the partner's reconciliation reports totals that differ from payroll's own by a few paise.

Which change addresses the cause?

- **option1** Send each amount as a whole number of paise, so `48250.75` becomes `4825075`
- **option2** Round every amount to two decimal places before it is placed into the JSON
- **option3** Add a `currency` field beside each amount so the partner reads the unit correctly
- **option4** Send the amounts inside an array rather than as separate named fields

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** json-and-content-types

**explanation**
JSON has a single number kind, and fractional values such as one hundredth cannot be held exactly in the binary form most readers use, so tiny errors accumulate across many additions. Sending a whole number of the smallest unit removes fractions entirely and the arithmetic becomes exact. Rounding does not help, because the error appears during the receiver's own additions. A currency field and a different arrangement of the fields leave the numeric representation untouched.

## FastAPI - MCQ - 1.1.5

**description**
A library service signs a member in successfully, and the very next request for their borrowing history is refused as though nobody is signed in. The sign-in response is confirmed to carry a `Set-Cookie` header, and the browser is confirmed to store it.

Which explanation fits the evidence?

- **option1** The password was verified against the wrong record during sign-in
- **option2** The borrowing history is being requested before the sign-in has completed
- **option3** The server keeps no record for the identifier the returned cookie names
- **option4** The member's account does not carry permission to read its own history

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** cookies-and-sessions

**explanation**
The cookie is only an identifier. It works because the server holds a matching record, and if that record is never created, is written somewhere the next request does not read, or has already expired, the cookie arrives and points at nothing. Sign-in demonstrably succeeded, so the password check is not at fault. A permissions failure would be a refusal of a known member rather than a claim that nobody is signed in, and the request order is fixed by the scenario.

## FastAPI - MCQ - 1.1.6

**description**
A university runs a student portal, a staff portal and a mobile app. Each was built separately and each contains its own copy of the rule that a student may register for at most six courses in a semester. A committee raises the cap to seven, and a week later students are found registered for eight.

Which change prevents the class of problem rather than this instance of it?

- **option1** Hold the cap in one service that every application calls to register
- **option2** Add a scheduled job that finds and reverses registrations above the cap
- **option3** Record the cap in a shared document that every team is required to consult
- **option4** Raise the cap in all three applications and release them on the same day

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** apis-and-backend-systems

**explanation**
A rule copied into three places can be changed in two of them, and no amount of care removes that possibility. Putting the rule behind a single service that every application must call means there is one copy to change and no application is in a position to apply a different one. A document and a coordinated release both depend on nobody making a mistake, and a job that reverses registrations afterwards accepts the wrong outcome and then corrects it.

## FastAPI - MCQ - 1.1.7

**description**
A ticketing service is being designed. A support agent needs to cancel a booking, and the team proposes the address `POST /bookings/8842/cancelBooking`.

Which address follows REST conventions for the same operation?

- **option1** `POST /cancelBooking?id=8842`, moving the identifier into the query string
- **option2** `DELETE /bookings/8842/cancel`, since cancelling removes the booking
- **option3** `GET /bookings/8842/cancel`, because the agent is following a link
- **option4** `PATCH /bookings/8842` with a body setting its status to cancelled

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** rest-api-fundamentals

**explanation**
A path names a resource and the method supplies the verb, so no path should contain one. Cancelling is a change to the state of an existing booking rather than the removal of it, since a cancelled booking still exists and is still worth reading, which makes `PATCH` on the booking itself the right expression. The first two options keep a verb in the path, and `GET` must not change anything.

## FastAPI - MCQ - 1.1.8

**description**
A food-delivery service lets a customer cancel an order within ten minutes of placing it. The mobile app hides the cancel button once ten minutes have passed, and the team considers the rule implemented.

Where does responsibility for that rule belong, and why?

- **option1** In the app, because it is the only part that knows when the button was shown
- **option2** In the server, because a request can arrive without the app having sent it
- **option3** In both, so that the app and the server can disagree and raise an alert
- **option4** In the database, expressed as a constraint that rejects late cancellations

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** role-of-a-backend-developer

**explanation**
Hiding a button changes what a person sees and nothing else. The cancellation endpoint is reachable directly, by anybody who has seen the request the app makes, so a rule enforced only in the app is not enforced. Anything that must be true belongs on the server. Duplicating it in both is defensible for the sake of the interface, but the app's copy is a convenience rather than the enforcement, and a database constraint cannot see the clock in the way this rule requires.

## FastAPI - MCQ - 1.1.9

**description**
An examination portal returns `500 Internal Server Error` when a candidate submits an answer sheet containing a question number that does not exist on that paper. The team is deciding what the response should be.

What is wrong with the current status code?

- **option1** Nothing, since the request could not be completed as the candidate asked
- **option2** It should be `404`, because the question number names something absent
- **option3** It reports the server as at fault when the request itself is unacceptable
- **option4** It should be `200` with an error message, so the client can display it

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** http-methods-status-codes-and-headers

**explanation**
The two families answer the question of whose problem it is. A `5xx` says the request was reasonable and the server failed, which invites a retry that will fail identically and sends people to investigate the wrong system. A question number that does not belong to the paper is bad input, so a `4xx` is correct. `404` describes a missing address rather than a bad field, and a `200` carrying an error means every caller must inspect the body to discover whether anything worked.

## FastAPI - MCQ - 1.1.10

**description**
A service returns a response whose body begins `<!DOCTYPE html>` and whose `Content-Type` is `text/html`, when the caller expected JSON. The caller's code fails while parsing the body.

What does the evidence most directly indicate?

- **option1** The JSON in the body has a syntax error that must be found and corrected
- **option2** The caller has to send an `Accept` header before any JSON will be returned
- **option3** The server built the response correctly and the caller mislabelled it
- **option4** The request reached something other than the endpoint that was intended

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** json-and-content-types

**explanation**
`Content-Type` states what the body actually is, and a service returning HTML where JSON was expected is usually a proxy, a login page or an error page answering instead of the endpoint. Reading the header first saves the time otherwise spent staring at a body that was never JSON. There is no JSON to have a syntax error in, an `Accept` header would not turn an error page into data, and the label matches the body it describes.

---

# Chapter 2 - Building Your First FastAPI Service

## FastAPI - MCQ - 2.1.1

**description**
A developer starts a new FastAPI service, runs `uv run fastapi dev main.py`, and sees the startup lines appear and then nothing further. The terminal shows no new prompt and does not respond to further typing. The developer reports that the command has frozen.

What has actually happened?

- **option1** The command is waiting for a database connection that has not been configured
- **option2** The server has started and is running, which is what a running server looks like
- **option3** The reload watcher is scanning the project and will return the prompt shortly
- **option4** The port is already taken, so the process is blocked until it becomes free

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** fastapi-project-setup

**explanation**
A server is a program that runs continuously and waits for requests, so a prompt that does not come back is success rather than a hang. The command holds the terminal until it is stopped. A port that is already in use produces an `Address already in use` message and the process exits, which is a different and visible outcome, and nothing in a new service is waiting on a database.

## FastAPI - MCQ - 2.1.2

**description**
A developer reads through a working FastAPI file and observes that the function `list_dishes` is defined and decorated, and that no line anywhere in the project calls it. The developer suspects the file is incomplete.

What explains the absence of any call?

- **option1** FastAPI generates the missing call when the application object is created
- **option2** The decorator calls the function once at import so the result can be cached
- **option3** The function is called by the framework, not by any code you write
- **option4** The call is written for you by the development server when it reloads

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** path-operations-and-route-handlers

**explanation**
The decorator registers the function against a method and a path, adding a row to a table the framework consults when a request arrives. You hand the function over and something else decides when it runs, which is why no call to it appears anywhere. Nothing calls it at import or at reload, and nothing writes a call into your code.

## FastAPI - MCQ - 2.1.3

**description**
A service declares `@app.get("/orders/{order_id}")` with the handler signature `def read_order(order_id: int)`. A request arrives for `/orders/latest`.

What does the caller receive?

- **option1** A `422`, because `latest` cannot be converted to the declared type
- **option2** A `500`, because the handler runs and fails on a value it cannot use
- **option3** A `404`, because no route in the application has a path of that shape
- **option4** A `200`, because the value is passed through to the handler as text

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** path-parameters

**explanation**
The path matches the pattern, so the route is found. The annotation is then used to convert the captured text, the conversion of `latest` to a whole number fails, and FastAPI refuses the request with `422` and a message naming the parameter. The handler never runs, which is why no `500` occurs, and the value is never passed through unconverted.

## FastAPI - MCQ - 2.1.4

**description**
A recipe service currently offers `/dishes/vegetarian`, `/dishes/spicy`, `/dishes/under-100` and `/dishes/vegetarian-spicy`, each implemented as its own endpoint. A fourth filter is requested, and the team realises the number of endpoints keeps doubling.

Which design removes the growth?

- **option1** Keep one endpoint for each single filter and refuse combinations entirely
- **option2** Move each filter into the path as a segment, so filters can be chained
- **option3** Offer a single `/dishes` with each filter as an optional query parameter
- **option4** Accept a request body on `/dishes` describing which filters to apply

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** query-parameters

**explanation**
None of those addresses names a different collection; each names the dishes, narrowed differently, which is exactly what a query string is for. Optional parameters combine freely, so four filters cost four parameters rather than sixteen endpoints, and `/dishes` on its own stays valid. Chaining segments in the path keeps the combinatorial growth, refusing combinations removes a feature, and a body on a read is unconventional and cannot be shared as a link.

## FastAPI - MCQ - 2.1.5

**description**
A handler declares a Pydantic model with `quantity: int` and a limit of at most eight. Three requests arrive, each with a different body:

1. `{"dish_id": "paneer-thali"}`
2. `{"dish_id": "paneer-thali", "quantity": "3"}`
3. `{"dish_id": "paneer-thali", "quantity": 9}`

Which describes what happens to each?

- **option1** All three are refused, because none matches the declared model exactly
- **option2** One and three are refused; two is accepted with `quantity` set to `3`
- **option3** Only three is refused; one uses a default and two is accepted as text
- **option4** One and two are refused; three is accepted and the limit applied later

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** request-bodies-and-json

**explanation**
A required field that is absent is refused, and a value outside a declared limit is refused, so the first and third fail with `422`. The string `"3"` is unambiguously the number three, so it is converted rather than rejected: conversion happens where it is safe and refusal where it is not. The field is required, so there is no default to fall back on, and the limit is enforced before the handler runs rather than afterwards.

## FastAPI - MCQ - 2.1.6

**description**
A team maintains a written API reference in a shared document. A field is renamed in the service and released, and the document is not updated. Two weeks later a partner team is still building against the old field name.

What does FastAPI's generated documentation change about this situation?

- **option1** It notifies partner teams by email whenever an endpoint changes
- **option2** It prevents a field from being renamed once it has been documented
- **option3** It keeps a version history, so the previous shape stays available
- **option4** It is produced from the code, so it cannot name a field that is gone

**answer** 4
**difficulty** medium
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** automatic-api-documentation

**explanation**
The generated description is built from the declarations the service actually runs, so renaming a field changes the documentation in the same commit. That removes the gap between what is written and what is true, which is the whole failure here. It does not notify anybody, does not restrict what you may change, and does not retain earlier versions; keeping old shapes available is a separate decision about compatibility.

## FastAPI - MCQ - 2.1.7

**description**
A developer has written a `POST` endpoint that accepts a JSON body and wants to try it by hand before writing any client code. Typing the address into a browser produces a `405`.

Why does the browser fail, and what is the appropriate way to try it?

- **option1** The browser cannot reach a local address; use a tool that supports localhost
- **option2** The browser sends a `GET`; use the interactive documentation instead
- **option3** The browser blocks JSON responses, and that restriction can be disabled
- **option4** The browser needs a form on a page; write a small HTML page that submits one

**answer** 2
**difficulty** easy
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** testing-an-api-manually

**explanation**
Typing an address into the address bar sends a `GET`, and the endpoint only answers `POST`, which is exactly what `405 Method Not Allowed` reports. The interactive documentation at `/docs` can send any method with a body, and a command-line client does the same. Browsers reach local addresses without difficulty and do not block JSON, and building an HTML form is a great deal of work to avoid a tool that already exists.

## FastAPI - MCQ - 2.1.8

**description**
Three failures are reported against a new service on the same afternoon:

1. A request returns `422` naming a field in the body.
2. A request returns `404` for an address a colleague says exists.
3. A request returns `500` and the terminal shows a traceback.

Which describes where the fault lies in each case?

- **option1** Caller in the first, caller in the second, service in the third
- **option2** Service in all three, since the service produced every response
- **option3** Caller in all three, since each request failed to obtain a result
- **option4** Service in the first, caller in the second, caller in the third

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** fastapi-errors-and-debugging

**explanation**
A `422` names the field that did not satisfy the declaration, so the body must change. A `404` means no registered route matched the address, so the address must change, although a wrong or missing registration is worth checking too. A `500` with a traceback means the handler ran and raised, which is the service's own defect. Reading the code first tells you which side to look at and saves searching the wrong one.

## FastAPI - MCQ - 2.1.9

**description**
A service registers two routes in this order:

```python
@app.get("/orders/{order_id}")
def read_order(order_id: int): ...

@app.get("/orders/recent")
def read_recent(): ...
```

A request arrives for `/orders/recent`.

What happens, and why?

- **option1** `read_recent` runs, because a fixed path always wins over one with a blank
- **option2** `read_recent` runs, because it is the more specific of the two registrations
- **option3** Registration fails at startup, because the two paths overlap one another
- **option4** The request is refused with `422`, because the first route matched first

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** path-parameters

**explanation**
Routes are matched in the order they were registered, and the first that matches wins. `/orders/{order_id}` matches `/orders/recent`, capturing `recent`, and the annotation then fails to convert it, so the caller receives a `422` and `read_recent` is never reached. Nothing prefers a fixed path or a more specific one, and overlapping paths are legal, which is why the fixed route has to be registered first.

## FastAPI - MCQ - 2.1.10

**description**
A team is designing an endpoint that places an order. Each order carries a dish identifier, a quantity, a delivery address made of a hostel and a room, and a list of extras. A proposal puts all of it into the query string of a `GET`.

Which objection is the strongest reason to send it as a request body instead?

- **option1** A query string is capped in length by parts of the path nobody controls
- **option2** A query string cannot represent structure or repeated values honestly
- **option3** A query string is recorded in server logs and in browser history
- **option4** A query string makes the address too long for a person to read easily

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** request-bodies-and-json

**explanation**
Length limits and logging are both real, and both are consequences of using the wrong carrier rather than the reason the carrier is wrong. The decisive objection is that the data has structure the format cannot express: an address is one thing made of two parts, and extras is a list, and a query string flattens both into a row of unrelated names. JSON in a body represents nesting and lists directly. Readability is the weakest of the four.
