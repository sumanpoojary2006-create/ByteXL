# Unit 1 - Web and Backend Foundations - MCQ

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - U.S.Q`
**Set 1 (questions 1 to 10) is the upload set.** It covers all 16 subtopics of this unit.
**Set 2 (questions 11 to 30) is the reserve bank.**

## Subtopic coverage in the upload set

| Subtopic | Covered by |
| --- | --- |
| `client-server-model` | 1.1.1 |
| `http-requests-and-responses` | 1.1.2 |
| `http-methods-status-codes-and-headers` | 1.1.3 |
| `json-and-content-types` | 1.1.4 |
| `cookies-and-sessions` | 1.1.5 |
| `apis-and-backend-systems` | 1.1.6 |
| `rest-api-fundamentals` | 1.1.6 |
| `role-of-a-backend-developer` | 1.1.1 |
| `fastapi-project-setup` | 1.1.7 |
| `path-operations-and-route-handlers` | 1.1.8 |
| `path-parameters` | 1.1.8 |
| `query-parameters` | 1.1.9 |
| `request-bodies-and-json` | 1.1.9 |
| `automatic-api-documentation` | 1.1.10 |
| `testing-an-api-manually` | 1.1.7 |
| `fastapi-errors-and-debugging` | 1.1.10 |

## Question type mix

No question in this set asks "what will the code print". The types used are: fault attribution, defect spotting in a raw HTTP message, status-code selection, protocol-behaviour prediction, multi-server reasoning, API redesign, reproducibility diagnosis, route-matching trace, input-placement classification, error-evidence interpretation, retry-safety judgement, control-to-threat matching, design evaluation, boundary reasoning, and declaration selection.

---

# Set 1

## FastAPI - MCQ - 1.1.1

**description**
A diagnostics chain lets patients book scan slots from a phone app. The app checks whether a slot is still free and, if it is, sends the booking to the server, which records whatever arrives. Two patients book the last 6 pm slot within the same second and both receive a confirmation.

Which change addresses the actual cause?

- **option1** Have the app re-check availability immediately before sending the booking
- **option2** Move the availability check into the server, which rejects the second booking
- **option3** Warn patients in the app when another user is viewing the same slot
- **option4** Keep the booking on the phone until the app has confirmed the slot is still free

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** client-server-model, role-of-a-backend-developer

**explanation**
A rule that must hold no matter who is calling cannot live in the client. Every option except the second leaves the decision on a device the backend does not control, and re-checking in the app only shrinks the window between the check and the booking rather than closing it. The server is the single participant that sees both requests, so it is the only place that can decide the second one arrives too late.

## FastAPI - MCQ - 1.1.2

**description**
A courier firm's integration keeps failing, and the receiving service reports that no body arrived. The outgoing request is captured as:

```http
POST /shipments HTTP/1.1
Host: api.shipway.in
Content-Type: application/json
{"awb": "SW449120", "weight_kg": 2}
```

Which single defect explains the report?

- **option1** The blank line separating the headers from the body is missing
- **option2** The `Content-Length` header has not been sent with the body
- **option3** The body appears before the request line instead of after the headers
- **option4** The request line must carry the full URL instead of only the path

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** http-requests-and-responses

**explanation**
An HTTP message is a request line, headers, a blank line, then the body, and the blank line is the delimiter that tells the receiver the headers have ended. Without it, `{"awb": ...}` is read as one more header line rather than as content, so the server sees a request with no body at all. The path in the request line is correct as written; the host travels separately in the `Host` header.

## FastAPI - MCQ - 1.1.3

**description**
A food delivery service receives a request to cancel an order that was delivered twenty minutes ago. The caller is signed in, and the order belongs to them.

Which status code describes this outcome most accurately?

- **option1** 403, because the caller may not perform this operation
- **option2** 400, because cancelling a delivered order is a malformed request
- **option3** 409, because the order's current state rules the operation out
- **option4** 404, because a delivered order is no longer available for changes

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** http-methods-status-codes-and-headers

**explanation**
The order exists and the caller is entitled to act on it, so nothing about identity or existence has failed. What blocks the request is the order's state, and `409 Conflict` is the code reserved for exactly that. `403` would claim this caller is not allowed to cancel their own orders, which is untrue and would send a client developer looking for a permissions bug, and `404` would deny the existence of an order the caller can see in their history.

## FastAPI - MCQ - 1.1.4

**description**
An events platform posts a correctly formed JSON body to an endpoint that declares a Pydantic model, but its HTTP library sets `Content-Type: text/plain`. The platform's engineer argues that the body is valid JSON, so it should be accepted.

What does the service do with this request?

- **option1** Accepts it, because the body still parses as JSON regardless of its label
- **option2** Rejects it with 500, because the parser raises an error nobody catches
- **option3** Accepts it, but hands the body to the handler as an ordinary string
- **option4** Rejects it with 422, since the body was not offered as an object

**answer** 4
**difficulty** medium
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** json-and-content-types

**explanation**
`Content-Type` is how the sender states what the bytes are, and a service that has been handed bytes labelled as prose will not treat them as a structured object. The rejection is a validation failure rather than a crash, so it arrives as 422 with a `loc` of `body`, which is the same error shape used for a missing field. The engineer's reasoning fails because being parseable is not the same as being declared.

## FastAPI - MCQ - 1.1.5

**description**
A ticketing service keeps logged-in users in a dictionary inside the server process. During a high-demand sale the team runs a second copy of the service, and requests go to whichever copy is free. Users start reporting that they are asked to log in again part-way through booking, apparently at random.

What explains the pattern?

- **option1** The two copies overwrite each other's entries, because both write to the same dictionary
- **option2** Cookies expire faster under load, because each copy sets its own expiry time
- **option3** The browser refuses to send the cookie once the request reaches a different copy
- **option4** A session created on one copy is unknown to the other, which sees an unrecognised identifier

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** cookies-and-sessions

**explanation**
The browser sends the cookie faithfully to both copies, because it is addressed to the site and not to a machine. The failure is that the session record itself lives in one process's memory, so the second copy looks the identifier up, finds nothing, and correctly answers 401. The randomness is simply which copy happened to be free. This is the precise reason shared session storage or signed tokens exist, and it is invisible while only one server is running.

## FastAPI - MCQ - 1.1.6

**description**
A state transport corporation exposes these endpoints, and a partner travel site complains that nothing can be guessed without asking:

```
GET  /fetchAllBuses
POST /createBooking
POST /markBookingCancelled?bookingId=88213
GET  /getSeatsOfBus?busId=17
```

Which redesign follows resource-oriented conventions while keeping every operation available?

- **option1** `GET /buses`, `POST /bookings`, `DELETE /bookings/88213`, `GET /buses/17/seats`
- **option2** `GET /buses/all`, `POST /bookings/create`, `POST /bookings/88213/cancel`, `GET /seats?bus=17`
- **option3** `GET /buses`, `POST /booking`, `PUT /cancelBooking/88213`, `GET /seats/17`
- **option4** `POST /buses`, `GET /bookings`, `DELETE /booking?id=88213`, `POST /buses/17/seats`

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** apis-and-backend-systems, rest-api-fundamentals

**explanation**
The `DELETE /bookings/88213` set names things rather than actions, uses plural collections consistently, identifies one booking by putting its id in the path, and expresses containment as `/buses/17/seats`. Any set keeping `create` or `cancel` in the path still has to be memorised endpoint by endpoint. A set mixing `/booking` with `/bookings`, or using `PUT` for a removal, abandons the consistency that makes the rest guessable. The set that answers a listing with `POST` breaks the promise each method carries.

## FastAPI - MCQ - 1.1.7

**description**
A payroll API runs correctly on the machine of the engineer who wrote it. A colleague clones the repository, installs the dependencies and gets an error from a library that the first engineer never saw. The repository contains `main.py`, a `README`, and a `.venv` folder that was committed by accident.

Which missing artifact best explains the difference?

- **option1** A `.venv` folder built on the colleague's own operating system
- **option2** A lock file recording the exact version of every installed package
- **option3** A `README` section listing the libraries the project imports
- **option4** A copy of the first engineer's Python interpreter in the repository

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** fastapi-project-setup, testing-an-api-manually

**explanation**
Naming the libraries is not enough, because the failure comes from a version rather than a missing import, and indirect dependencies are never listed in a README at all. A lock file pins every resolved version so the same set can be rebuilt anywhere, which is the whole point of committing it. The committed `.venv` is a separate mistake: it holds platform-specific binaries and is rebuildable, so it belongs outside version control.

## FastAPI - MCQ - 1.1.8

**description**
A civic complaints portal adds an endpoint for the caller's most recent complaint. After the change, requests to `/complaints/latest` fail with 422 while `/complaints/4471` still works.

```python
@app.get("/complaints/{complaint_id}")
def get_complaint(complaint_id: int):
    ...

@app.get("/complaints/latest")
def latest_complaint():
    ...
```

What is happening, and what is the smallest repair?

- **option1** `latest` is a reserved word in a path, so the second route must be renamed
- **option2** The second route was never registered, so adding a `summary` to it will register it
- **option3** Both routes match and the first one registered wins, so the fixed path must be declared first
- **option4** The annotation is wrong, so changing `complaint_id` to `str` will let both routes work

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** path-parameters, path-operations-and-route-handlers

**explanation**
Routes are checked in the order they were registered, and `/complaints/latest` matches the variable route first, at which point `"latest"` fails to convert to an integer and produces 422. Moving the fixed path above the variable one resolves it, because the specific match is then found first. Changing the annotation to `str` would stop the 422 but would send every request for the latest complaint into `get_complaint` with the id `"latest"`, which is a different bug wearing the same disguise.

## FastAPI - MCQ - 1.1.9

**description**
A hotel booking API needs an endpoint that returns one property's rooms, filtered by whether breakfast is included, sorted by price, for a guest who must supply a password to see corporate rates.

Where does each of the four values belong?

- **option1** Property id and password in the path; breakfast filter and sort order in the query string
- **option2** Property id in the path; breakfast filter and sort order in the query string; password in the body
- **option3** All four in the query string, since the endpoint reads data rather than creating it
- **option4** Property id in the path; password in the query string; breakfast filter and sort order in the body

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** query-parameters, request-bodies-and-json

**explanation**
A different property id names a different resource, so it belongs in the path, while the breakfast filter and the sort order leave the resource unchanged and only narrow or reorder it, which is what a query string is for. The password is the decisive detail: full URLs are recorded in server logs, browser history and proxy logs, so a secret placed in a path or a query string is written down in several places you do not control. Nothing secret goes in a URL.

## FastAPI - MCQ - 1.1.10

**description**
A pharmacy API returns 422 for a request that a partner insists is correct. The response body contains:

```json
{"detail": [{"type": "less_than_equal", "loc": ["query", "limit"],
             "msg": "Input should be less than or equal to 50", "input": 500}]}
```

What should the partner change, and what does this response prove about the request?

- **option1** The `limit` value, and it proves the request never reached the endpoint's own code
- **option2** The request body, and it proves the endpoint received an unreadable payload
- **option3** The `limit` value, and it proves the endpoint ran and then rejected the result
- **option4** The URL path, and it proves no route matched the address that was requested

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** fastapi-errors-and-debugging, automatic-api-documentation

**explanation**
`loc` is a path into the request, and `["query", "limit"]` places the fault in the query string rather than the body or the URL path. The `input` field shows exactly what arrived, which is the detail that settles arguments with partners: 500 was sent, and the endpoint's declared cap is 50. A 422 is produced during validation, so the handler never ran, which also means nothing was created or changed before the rejection.

---

# Set 2

## FastAPI - MCQ - 1.2.11

**description**
A payments integration times out while waiting for a response, and the client library is configured to retry once. For which of these operations does an automatic retry risk producing a duplicate effect?

- **option1** `POST /refunds` creating a refund for a transaction
- **option2** `PUT /merchants/4410/settlement-account` replacing the stored account
- **option3** `DELETE /webhooks/91` removing a registered endpoint
- **option4** `GET /transactions/88213` fetching one transaction

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** http-methods-status-codes-and-headers

**explanation**
`GET` changes nothing, and `PUT` and `DELETE` are idempotent: replacing an account twice leaves the same account, and deleting a webhook twice leaves it deleted. `POST` carries no such promise, so a retry that arrives after the first refund was already created produces a second refund. This is why creation endpoints need an explicit protection, such as an idempotency key, rather than relying on the method's semantics.

## FastAPI - MCQ - 1.2.12

**description**
An investigation finds that a script injected into a discussion forum's page was able to read the session cookie of every visitor and send it to an external address.

Which cookie attribute, had it been set, would have prevented this specific outcome?

- **option1** `Secure`
- **option2** `Max-Age`
- **option3** `HttpOnly`
- **option4** `SameSite`

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** cookies-and-sessions

**explanation**
`HttpOnly` makes the cookie invisible to JavaScript running on the page, so an injected script cannot read it even though the browser still attaches it to requests. `Secure` addresses interception on the network rather than access from the page, and `SameSite` addresses requests started by other sites. `Max-Age` limits how long a stolen value stays useful, which reduces the damage but does not prevent the theft.

## FastAPI - MCQ - 1.2.13

**description**
A recipe platform is reviewing four endpoint designs against the rule that a freshly started server, which has never seen this client before, must be able to answer any single request correctly.

Which design fails that test?

- **option1** `POST /meal-plans/77/items` adding an item to a named meal plan
- **option2** `GET /recipes?cuisine=south-indian&page=3` fetching a page of results
- **option3** `POST /meal-plans/next-item` adding to the plan the caller was last editing
- **option4** `DELETE /meal-plans/77/items/2` removing a numbered item from a plan

**answer** 3
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** rest-api-fundamentals

**explanation**
Three of these requests name everything they act on, so any server holding the data can serve them. The third relies on the server remembering which plan this caller was editing, which is context from earlier requests rather than content of this one. That dependency is what prevents a service from being spread across several machines, because the request only works on the copy that happens to hold the memory.

## FastAPI - MCQ - 1.2.14

**description**
A ride-hailing company is deciding what goes into its Android app and what stays on its servers.

Which item cannot be placed in the app under any circumstances?

- **option1** The map rendering and the layout of the fare breakdown screen
- **option2** The rule that trips shorter than one kilometre display a walking suggestion
- **option3** A cached copy of the rider's recent trips for offline viewing
- **option4** The secret key used to authenticate with the payment provider

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** apis-and-backend-systems

**explanation**
Anything shipped to a device is published, not hidden, and extracting a key from an installed application takes very little effort. Layout and display rules are the client's proper business, and cached trips are the rider's own data. The walking suggestion may be duplicated in the app for responsiveness, but the payment key has no safe form on the device: calls needing it must be made by the backend on the app's behalf.

## FastAPI - MCQ - 1.2.15

**description**
A logistics dashboard builds this dictionary and sends it to a partner:

```python
import json
from datetime import datetime

consignment = {"id": "CN-7741", "dispatched_at": datetime(2026, 3, 9, 14, 30)}
payload = json.dumps(consignment)
```

What happens, and what is the appropriate fix?

- **option1** It succeeds, and the timestamp arrives as a number of seconds
- **option2** It raises a `TypeError`, and the timestamp must be converted to a string first
- **option3** It succeeds, and the partner receives the timestamp as an object with named parts
- **option4** It raises a `ValueError`, and the dictionary must be flattened before sending

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** json-and-content-types

**explanation**
JSON has six kinds of value and a timestamp is not among them, so `json.dumps` refuses rather than inventing a representation, raising `TypeError` for an object it cannot serialise. The usual fix is `.isoformat()`, which produces the agreed textual form both sides can parse. It is worth noticing that the receiver then holds a string, not a moment in time, and must convert it back before comparing it to anything.

## FastAPI - MCQ - 1.2.16

**description**
Tracing one tap in a grocery app: the shopper taps Pay, the request crosses the network, the service checks that the payment method is valid and that the items are still in stock, records the order, returns a confirmation, and the app shows a success screen.

Which parts of that sequence are the backend developer's responsibility?

- **option1** Rendering the success screen and recording the order
- **option2** Carrying the request across the network and rendering the confirmation
- **option3** Checking stock and payment validity, and recording the order
- **option4** Every step, since the request passes through the backend

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** client-server-model

**explanation**
The backend applies the rules and writes to the database; what the shopper sees is decided by the client, and the network is somebody else's infrastructure with its own failure modes. The last option is the common beginner error of assuming the backend "shows" things, which quietly leads to endpoints that return presentation instead of data and cannot then serve a second kind of client.

## FastAPI - MCQ - 1.2.17

**description**
An examinations portal is reached at:

```
https://api.results.gov.in/students/1147/marks?term=2&sort=subject
```

Which part of this address determines which function on the server runs?

- **option1** `api.results.gov.in`, which selects the service that will handle it
- **option2** `term=2&sort=subject`, which selects the view of the data being requested
- **option3** `https`, which selects the protocol handler on the server
- **option4** `/students/1147/marks`, which identifies the resource being addressed

**answer** 4
**difficulty** easy
**bloomTaxonomy** remember
**topics** web-and-backend-foundations
**subTopics** http-requests-and-responses

**explanation**
The host decides which machine receives the message and the scheme decides whether it travels encrypted, but neither chooses among the handlers on that machine. The path is matched against the registered routes, so it selects the function, and the query string is then passed into that function as options. Keeping this separation clear is what makes the difference between a path parameter and a query parameter obvious later.

## FastAPI - MCQ - 1.2.18

**description**
After an incident in which a faulty deployment ran unnoticed for forty minutes, a trading firm's review finds that automated warnings had been generated an hour earlier, that no documented procedure existed for stopping the system, and that the first response made the damage worse.

Which change most directly addresses the reason the failure ran for so long?

- **option1** A documented and tested way to switch the affected system off
- **option2** More detailed comments explaining the deployment script
- **option3** A faster deployment pipeline so fixes reach production sooner
- **option4** An additional warning email sent to a wider list of recipients

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** role-of-a-backend-developer

**explanation**
The warnings already existed and were not read, so producing more of them changes nothing, and a faster pipeline only speeds up a response that was itself mistaken. What extended the damage was having no rehearsed way to stop the system, which left engineers improvising under pressure. Operational readiness of this kind is backend work, and it is invisible on every day except the one that matters.

## FastAPI - MCQ - 1.2.19

**description**
A new team member reads the command `uvicorn main:app --reload` and asks what each part is doing.

Which description is accurate?

- **option1** FastAPI opens the network port, and Uvicorn describes the routes it should serve
- **option2** FastAPI starts a process per route, and Uvicorn distributes requests between them
- **option3** Uvicorn compiles `main.py` into a server executable that then listens for requests
- **option4** Uvicorn opens the network port and calls the application object named `app` in `main.py`

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** fastapi-project-setup

**explanation**
`main:app` means the object called `app` inside the module `main`, and Uvicorn is the program that accepts connections, parses HTTP and calls that object. FastAPI is a library for describing what the application does, not a server, which is why the same application can be served by a different ASGI server without changing your code. Nothing is compiled, and routes do not get processes of their own.

## FastAPI - MCQ - 1.2.20

**description**
A subscription service adds an endpoint that creates a new plan and returns the created record. The team expects `201` in the response and sees `200` instead.

```python
@app.post("/plans")
def create_plan(plan: PlanIn):
    return {"id": 12, "name": plan.name}
```

Why does this happen?

- **option1** The handler returned a dictionary, and dictionaries are always sent with 200
- **option2** The decorator must be `@app.put` for a creation to report 201
- **option3** The status code is inferred from the model, which does not declare one
- **option4** `POST` defaults to 200, and a creating endpoint must set the status explicitly

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** path-operations-and-route-handlers

**explanation**
Not every `POST` creates something; plenty trigger an action, so the framework does not assume 201 and leaves the default at 200. Adding `status_code=201` to the decorator states the intent, and the same applies at the other end when a deletion returns 204 and therefore must return no body. The return type of the handler plays no part in choosing the status.

## FastAPI - MCQ - 1.2.21

**description**
A parking system exposes `GET /lots/{lot_id}` with `lot_id` annotated as `int`. Requests arrive for `/lots/12`, `/lots/nearest` and `/lots/9999`, where lot 9999 does not exist.

Which describes the three outcomes?

- **option1** 200, 422 and whatever the handler returns for a lot it cannot find
- **option2** 200, 404 and 404, since both unknown values are missing resources
- **option3** 200, 422 and 200 with an empty body
- **option4** 200, 200 and 500, since the missing lot raises an error inside the handler

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** path-parameters

**explanation**
`nearest` cannot be converted to an integer, so it is rejected during validation with 422 and the handler never runs. Lot 9999 converts perfectly well, so validation passes and the request reaches the handler, which is the only code that knows whether that lot exists. Reporting 404 there is the developer's job, and a handler that instead indexes a dictionary directly would turn a foreseeable absence into a 500.

## FastAPI - MCQ - 1.2.22

**description**
A weather API must accept a required `station` value, an optional `hours` value that defaults to 24 and may not exceed 72, and an optional `unit` that may be omitted entirely.

Which signature expresses those three rules?

- **option1** `def forecast(station: str, hours: Annotated[int, Query(le=72)] = 24, unit: str | None = None)`
- **option2** `def forecast(station: str = None, hours: int = 24, unit: str = "c")`
- **option3** `def forecast(station: str, hours: Annotated[int, Query(default=24)] = 72, unit: str)`
- **option4** `def forecast(station: str, hours: int | None = 72, unit: Annotated[str, Query(le=24)])`

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** query-parameters

**explanation**
A parameter with no default is required and one with a default is optional, so `station: str` is required while `hours` defaults to 24, and `Query(le=72)` supplies the ceiling. Giving `station` a default of `None` makes it optional, which is the opposite of the requirement. The signatures that put 72 in the default position and 24 inside `Query` have swapped the ceiling with the starting value, and they also leave a parameter without a default sitting after ones that have them.

## FastAPI - MCQ - 1.2.23

**description**
A property listings service exposes `GET /listings` with a `limit` parameter and no upper bound, because the team reasoned that honest clients will ask for reasonable amounts.

What is the most serious consequence of leaving the cap out?

- **option1** Clients cannot discover how many results are available in total
- **option2** One caller can request enough data to affect every other caller
- **option3** The endpoint cannot be documented, since the parameter has no declared range
- **option4** Results become unordered once the requested count exceeds the page size

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** query-parameters

**explanation**
An uncapped list endpoint lets one request pull the entire table, which consumes database time, memory and bandwidth that the service needs for everyone else, and it takes only a careless script rather than an attacker. The parameter would still be documented, ordering is a separate concern, and totals are a separate field. Declaring the ceiling with `Query(le=...)` both enforces it and publishes it.

## FastAPI - MCQ - 1.2.24

**description**
A tuition platform accepts enrolments with this model, and the fee is meant to come from the course record on the server:

```python
class EnrolmentIn(BaseModel):
    course_id: str
    student_name: str
```

A caller sends `{"course_id": "phy-101", "student_name": "Nikhil", "fee": 0}`.

What happens, and what is the real danger in this design pattern?

- **option1** The request is rejected with 422, and the danger is that clients cannot send optional data
- **option2** The extra field is ignored, and the danger appears if `fee` is later added to the model
- **option3** The extra field is stored automatically, and the danger is a larger database record
- **option4** The request is rejected with 400, and the danger is that valid callers are blocked

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** request-bodies-and-json

**explanation**
An undeclared field is simply not read, so this particular request is accepted and the `fee` of zero has no effect. The danger is what happens next: the moment somebody adds `fee` to the model for a legitimate reason, the same request starts setting the price, and nothing about the caller has changed. Values that determine money or ownership belong to server-side data, not to the body, however convenient it is to accept them.

## FastAPI - MCQ - 1.2.25

**description**
A blood bank API declares `units: int = Field(ge=1, le=4)` and `donor_id: str = Field(min_length=6)`.

Which body is accepted?

- **option1** `{"units": "3", "donor_id": "BD-9012"}`
- **option2** `{"units": 4.5, "donor_id": "BD-9012"}`
- **option3** `{"units": 0, "donor_id": "BD-9012"}`
- **option4** `{"units": 3, "donor_id": "BD-90"}`

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** request-bodies-and-json

**explanation**
A JSON string containing a whole number converts to an integer unambiguously, so `"3"` is accepted and arrives as `3` within the allowed range. Zero fails the lower bound, `4.5` is not a whole number of units, and `BD-90` is five characters where six are required. The quoted `"3"` is the body students most often reject, because coercion looks like a mistake until you notice that path and query values arrive as text too.

## FastAPI - MCQ - 1.2.26

**description**
An insurance claims endpoint declares `response_model=ClaimOut`, where `ClaimOut` lists `id`, `status` and `assessed_amount`. The handler returns a dictionary that also contains `internal_risk_score`, which is used only by the underwriting team.

What reaches the caller, and what does the published documentation show?

- **option1** All four fields, since the handler's return value decides the response
- **option2** Three fields, and the documentation lists the same three
- **option3** Three fields, and the documentation lists all four for completeness
- **option4** All four fields, and the documentation lists three, so the two disagree

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** automatic-api-documentation

**explanation**
The response model filters on the way out, so a field the model does not declare cannot leave, however it got into the returned dictionary. The same declaration produces the documented response shape, which is why the two cannot drift apart. This matters most for fields nobody added deliberately: a new column joined into a query is exposed by an endpoint returning raw records, and silently withheld by one with a declared model.

## FastAPI - MCQ - 1.2.27

**description**
A bank's integration team wants to generate a client library automatically and run contract tests against the API in their build pipeline.

Which address should they point their tooling at?

- **option1** `/docs`, the interactive page that can send real requests
- **option2** `/redoc`, the reference page laid out for reading
- **option3** `/openapi.json`, the machine-readable description of the API
- **option4** `/health`, the endpoint that reports whether the service is running

**answer** 3
**difficulty** easy
**bloomTaxonomy** remember
**topics** web-and-backend-foundations
**subTopics** automatic-api-documentation

**explanation**
The two documentation pages are viewers rendered from one underlying document, and that document is the artefact tools consume. Client generators, gateways and contract test suites read the OpenAPI description, which is why it being generated from the same annotations that validate requests is more than a convenience: the generated client cannot disagree with the running service.

## FastAPI - MCQ - 1.2.28

**description**
An engineer testing a new endpoint from the terminal runs:

```bash
curl -X POST http://127.0.0.1:8000/tickets -d '{"event_id": 88, "seats": 2}'
```

The response is 422, naming the body. The same JSON succeeds when sent from the interactive documentation page.

What is missing from the command?

- **option1** The `-i` flag, without which the body is not transmitted
- **option2** The `-H "Content-Type: application/json"` header
- **option3** Quotation marks around the URL, which is otherwise split by the shell
- **option4** A `--json` flag, without which the method defaults to `GET`

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** testing-an-api-manually

**explanation**
The body is being sent, but without a label saying it is JSON, so the service will not read it as an object and reports a validation failure against the body. The documentation page succeeds because it sets that header for you, which is exactly why a failure reproduced there and not in `curl` points at headers rather than at content. `-i` only adds the status line and headers to what is printed locally.

## FastAPI - MCQ - 1.2.29

**description**
A library service has two endpoints that both deal with an unknown book id. One looks the id up in a dictionary directly; the other checks membership first and raises `HTTPException(404, ...)`. Both are called with an id that does not exist.

Where does an engineer find the explanation for each response?

- **option1** Both in the response body, since FastAPI reports the cause of every failure to the caller
- **option2** Both in the server terminal, since the response body never carries error information
- **option3** The 404 in the response body; the 500's cause in the server terminal as a traceback
- **option4** The 404 in the server terminal; the 500 in the response body as an error listing

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** fastapi-errors-and-debugging

**explanation**
A raised `HTTPException` becomes a response with a `detail` the caller can read, because you chose that message deliberately. The unguarded lookup raises `KeyError`, which nobody catches, so the caller receives an opaque 500 and the traceback is printed where the server is running. Withholding it is deliberate, since a traceback can disclose file paths, queries and configuration to whoever sent the request.

## FastAPI - MCQ - 1.2.30

**description**
A catering order endpoint accepts a list of items in the body and returns 422. The first entry of `detail` reads:

```json
{"type": "greater_than_equal", "loc": ["body", "items", 0, "quantity"],
 "msg": "Input should be greater than or equal to 1", "input": 0}
```

What exactly is wrong?

- **option1** The `items` list is empty, so the first entry could not be validated
- **option2** The whole body failed, and `0` is the count of entries that passed
- **option3** An entry named `0` in the list carries an unrecognised `quantity` field
- **option4** The first item in the list has a `quantity` of 0, below the declared minimum

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** fastapi-errors-and-debugging

**explanation**
`loc` is a path into the request read from left to right: the body, its `items` field, the entry at index 0, and that entry's `quantity`. The integer in the middle of the path is a list index rather than a name or a count, which is what makes deeply nested failures locatable at all. The `input` field confirms the received value was 0 while the model requires at least 1, so only that one entry needs correcting.
