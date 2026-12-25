# Unit 1 - Web and Backend Foundations - MCQ Set 2

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - C.S.Q` where **C** is the chapter number running across the whole course, **S** is the set, and **Q** is the question number.

| Chapter number | Course chapter |
| --- | --- |
| 1 | 1.1 Understanding the Web and Backend Systems |
| 2 | 1.2 Building Your First FastAPI Service |

**Set 2 is the reserve bank: twenty questions per chapter.**
Every subtopic in Set 1 has at least two replacements here, so any Set 1 question can be swapped out without losing coverage. No scenario is reused from Set 1.

## Subtopic coverage

**Chapter 1** (8 subtopics, 20 questions)

| Subtopic | Covered by |
| --- | --- |
| `client-server-model` | 1.2.11, 1.2.12 |
| `http-requests-and-responses` | 1.2.13, 1.2.14, 1.2.15 |
| `http-methods-status-codes-and-headers` | 1.2.16, 1.2.17, 1.2.18 |
| `json-and-content-types` | 1.2.19, 1.2.20, 1.2.21 |
| `cookies-and-sessions` | 1.2.22, 1.2.23 |
| `apis-and-backend-systems` | 1.2.24, 1.2.25 |
| `rest-api-fundamentals` | 1.2.26, 1.2.27, 1.2.28 |
| `role-of-a-backend-developer` | 1.2.29, 1.2.30 |

**Chapter 2** (8 subtopics, 20 questions)

| Subtopic | Covered by |
| --- | --- |
| `fastapi-project-setup` | 2.2.11, 2.2.12 |
| `path-operations-and-route-handlers` | 2.2.13, 2.2.14 |
| `path-parameters` | 2.2.15, 2.2.16, 2.2.17 |
| `query-parameters` | 2.2.18, 2.2.19, 2.2.20 |
| `request-bodies-and-json` | 2.2.21, 2.2.22, 2.2.23 |
| `automatic-api-documentation` | 2.2.24, 2.2.25 |
| `testing-an-api-manually` | 2.2.26, 2.2.27 |
| `fastapi-errors-and-debugging` | 2.2.28, 2.2.29, 2.2.30 |

---

# Chapter 1 - Understanding the Web and Backend Systems

## FastAPI - MCQ - 1.2.11

**description**
A blood bank runs a stock program on a machine in its own office. Three collection camps now need to record donations from the field, and the bank wants a single running total that all of them and the office see.

Which arrangement satisfies the requirement?

- **option1** Give each camp a copy of the program and merge the totals every evening
- **option2** Run the program on a reachable server that all four locations send to
- **option3** Let camps note donations on paper and enter them in the office program
- **option4** Install the program at the largest camp and let the office send it totals

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** client-server-model

**explanation**
A single running total that everybody sees requires one copy of the data, in one place all participants can reach. Copies merged at the end of the day are four separate totals for most of the day, which is exactly what the requirement rules out. Paper entry has the same delay in a slower form, and moving the program to a camp changes which location is privileged without making it a shared service.

## FastAPI - MCQ - 1.2.12

**description**
A parking app checks whether a bay is free, and if it is, sends a reservation that the server records without further checking. Two drivers reserve the same bay within the same second, and both are shown a confirmation.

Which change addresses the cause rather than the symptom?

- **option1** Shorten the interval between the app's check and the reservation it sends
- **option2** Show a warning in the app when another driver is viewing the same bay
- **option3** Have the app reserve the bay only after a second check returns free
- **option4** Move the free-or-taken decision into the server, which refuses the second

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** client-server-model

**explanation**
A decision that must hold across everybody cannot be made on a device that sees only one of them. The first three all leave the judgement in the app and merely narrow the window in which two drivers can both be told yes, which shrinks the problem without removing it. Only the server sees both requests, so only the server can decide that the second arrived too late.

## FastAPI - MCQ - 1.2.13

**description**
A municipal complaints service receives a request whose headers include `Content-Type: application/json` and whose body is a form-encoded string such as `ward=12&issue=streetlight`.

Which statement about this request is correct?

- **option1** The header is a claim by the sender, and this one describes the body wrongly
- **option2** The server must read the body as a form, because the content decides the type
- **option3** The request is malformed and cannot be delivered to the service at all
- **option4** The header is added by the network, so the sender is not responsible for it

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** http-requests-and-responses

**explanation**
Everything in a request was written by whoever sent it, headers included, so a header is a claim rather than a guarantee. Here the claim is false: the body is form-encoded and announced as JSON, and the receiver attempting to parse it as JSON will fail. Nothing in the network adds or corrects the header, and a request with a mismatched type is still perfectly deliverable, which is precisely why the mistake reaches the service.

## FastAPI - MCQ - 1.2.14

**description**
A developer is given a failing request to diagnose and can inspect only one part of the response before deciding who to escalate to.

Which part answers that question most directly, and why?

- **option1** The body, because it usually contains a message describing what went wrong
- **option2** The `Content-Length` header, because a short body indicates an error page
- **option3** The status code, because its first digit says which side was at fault here
- **option4** The `Date` header, because it establishes when the failure actually occurred

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** http-requests-and-responses

**explanation**
A `4xx` says the request was unacceptable and a `5xx` says the server failed to handle a reasonable one, so the first digit routes the problem to the caller or to the service. The body may help, and it may equally be an HTML error page from something that is not the service. Length says nothing about fault, and the timestamp answers a different question.

## FastAPI - MCQ - 1.2.15

**description**
A weather service returns a response with the status line `HTTP/1.1 204 No Content` and no body. The caller's code raises an error while trying to parse the body as JSON.

What should the caller do?

- **option1** Retry the request, since an empty body means the response was truncated
- **option2** Report the service as faulty, because every response must carry a body
- **option3** Send an `Accept: application/json` header so a body is included next time
- **option4** Treat the status as the whole answer and not attempt to parse anything

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** http-requests-and-responses

**explanation**
A response is a status line, headers, a blank line and an optional body, and `204` states explicitly that there is deliberately nothing to send. The success is carried entirely by the code. Retrying repeats a request that already worked, the absence of a body is correct rather than faulty, and no header will make a service invent content it has said it does not have.

## FastAPI - MCQ - 1.2.16

**description**
A scholarship portal exposes `GET /applications/8821/withdraw`, which withdraws an application. A search engine crawler follows links on an internal dashboard, and a batch of applications is found withdrawn overnight.

Which statement identifies the design error?

- **option1** The dashboard should not have placed the withdrawal address inside a link
- **option2** `GET` must not change anything, so withdrawal cannot be expressed with it
- **option3** The crawler should have been blocked from the dashboard by a robots file
- **option4** The address should have required a confirmation parameter to be present

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** http-methods-status-codes-and-headers

**explanation**
`GET` carries a promise that it only reads, and anything that follows links, whether a crawler, a browser prefetching or a link checker, relies on it. Once a change is put behind `GET`, every such visitor performs it. The other three reduce how often the situation arises and leave the promise broken, so the next dashboard, crawler or prefetch reintroduces exactly the same outcome.

## FastAPI - MCQ - 1.2.17

**description**
An electricity billing service receives a request to record a meter reading. The request is well formed and the caller is signed in, but the service's own database is unreachable, so nothing is recorded.

Which status code should the response carry?

- **option1** `400`, because the request could not be carried out as it was sent
- **option2** `404`, because the reading could not be found after the attempt
- **option3** `503`, because the service cannot handle the request at present
- **option4** `200`, with a message in the body explaining that nothing was saved

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** http-methods-status-codes-and-headers

**explanation**
Nothing is wrong with the request, so a `4xx` would blame the caller for the service's own problem and invite them to change something that is already correct. A `5xx` states that the failure is on this side, and `503` says specifically that the condition may be temporary, which tells a caller a retry is worth attempting. A `200` reporting failure means every caller must read the body to discover whether anything happened.

## FastAPI - MCQ - 1.2.18

**description**
A telemedicine service offers an endpoint that updates a patient's recorded weight. The mobile app sends the complete patient record on every update, including fields the user did not touch. Two clinicians edit different fields at nearly the same time, and one clinician's change disappears.

Which method choice contributed to the loss?

- **option1** `PUT`, because it replaces the whole record with whatever the sender holds
- **option2** `POST`, because it creates a second record that hides the first from view
- **option3** `GET`, because reading the record locked it while the other edit was made
- **option4** `DELETE`, because removing the old record discarded the unsent changes

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** http-methods-status-codes-and-headers

**explanation**
`PUT` means replace this with exactly what I am sending, so a client holding a copy fetched before somebody else's edit overwrites that edit with its own stale fields. `PATCH`, which sends only what changed, would have left the untouched fields alone. `POST` creates rather than replaces, `GET` takes no locks and changes nothing, and no deletion is described.

## FastAPI - MCQ - 1.2.19

**description**
A courier service sends tracking updates as JSON. A field is written `"picked_up_at": "03-09-2026 14:30"`. A partner in another country reads it as the third of September; another reads it as the ninth of March.

Which change removes the ambiguity?

- **option1** Send the value as a JSON date rather than as a string in quotation marks
- **option2** Use the form `"2026-09-03T14:30:00Z"`, which states the order and the zone
- **option3** Add a second field naming the format that the timestamp has been written in
- **option4** Send the value as a number of seconds so no reader has to parse any text

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** json-and-content-types

**explanation**
JSON has no date type at all, so every timestamp is a string and both sides must agree on its form. The standard form puts the largest unit first, which removes the day-month ambiguity, and carries the time zone, which the original also omitted. There is no JSON date to use, a format field asks every reader to implement several formats, and a count of seconds is unambiguous but unreadable and still needs an agreed origin.

## FastAPI - MCQ - 1.2.20

**description**
An insurance service returns a claim identifier as a JSON number: `"claim_id": 90071992547409931`. A partner's system reports the identifier back as `90071992547409930`, and the lookup fails.

What is the cause, and the fix?

- **option1** The identifier exceeds the field's declared width, so the column must be widened
- **option2** The partner truncated the value for display, so their formatting must change
- **option3** The value arrived correctly and the partner's lookup query has a defect in it
- **option4** Precision is lost past about sixteen digits, so identifiers should be strings

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** json-and-content-types

**explanation**
JSON has one number kind, and many readers hold it in a form that cannot represent every whole number beyond roughly sixteen digits, so the nearest representable value is stored and the last digit changes. Sending the identifier in quotation marks avoids the arithmetic entirely, and nothing is lost by doing so because an identifier is never added or multiplied. The change happened in transit rather than at display or lookup, and no column width is involved.

## FastAPI - MCQ - 1.2.21

**description**
A canteen service receives the following body from a client and rejects it:

```json
{
  "student_id": "S2291",
  "meals": 3,
  "vegetarian": True,
}
```

Which description of the failure is accurate?

- **option1** The text is not valid JSON, so nothing in it can be read at all
- **option2** The text is valid JSON, and `vegetarian` holds an unexpected value
- **option3** The text is valid JSON, and a required field has not been provided
- **option4** The text is valid JSON, but the fields appear in an unusable order

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** json-and-content-types

**explanation**
Two defects break the structure itself: JSON spells its boolean `true` in lower case, and it permits no comma after the final member. The parser therefore cannot produce a value of any kind, which is a different failure from valid JSON that says the wrong thing. Field order carries no meaning in JSON, and no judgement about missing or unexpected fields is possible until something has parsed.

## FastAPI - MCQ - 1.2.22

**description**
A gym membership service issues a session cookie at sign-in. A member signs out on a shared computer, and the next person on that computer is still shown the first member's bookings.

Which explanation fits, and what is the remedy?

- **option1** The browser cached the bookings page, so caching headers must be corrected
- **option2** The cookie was issued without an expiry, so it must be given a short lifetime
- **option3** Signing out cleared the cookie only, so the server record must be destroyed too
- **option4** The second person's browser sent no cookie, so the server guessed an identity

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** cookies-and-sessions

**explanation**
The cookie is only an identifier, and the authority sits in the record it points at. Signing out must destroy that record, so that any copy of the identifier still in existence points at nothing. Removing the cookie from one browser leaves the record usable by anybody who still holds the value. A shorter lifetime narrows the window without closing it, a cached page would not survive a genuine sign-out, and no server invents an identity for a request with no cookie.

## FastAPI - MCQ - 1.2.23

**description**
A team is deciding what to place inside a session cookie for a hostel mess service. One proposal is to store the member's identifier, their room number and their meal balance directly in the cookie value.

What is the strongest objection?

- **option1** Cookies have a size limit that three fields together are likely to exceed
- **option2** Cookies are sent on every request, so the extra fields waste some bandwidth
- **option3** The browser may reorder the fields, so the server cannot read them reliably
- **option4** The value is held by the client, so any of those fields can be edited at will

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** cookies-and-sessions

**explanation**
Anything stored in a cookie sits on a machine the server does not control, so a member can change their own meal balance by editing it. Keeping only a long random identifier in the cookie, and the facts on the server, removes that entirely. Size and bandwidth are real but minor by comparison, and browsers do not reorder the contents of a cookie value.

## FastAPI - MCQ - 1.2.24

**description**
A cinema chain runs a website, a mobile app and a counter terminal. Each contains its own copy of the rule that a booking may be cancelled up to two hours before the show. Customer service reports cancellations being accepted forty minutes before a show on one channel and refused on another.

Which change removes the class of problem?

- **option1** Add automated tests to each application asserting the two-hour rule
- **option2** Put the rule in one service that all three channels must call to cancel
- **option3** Have the three teams review one another's code before every release
- **option4** Log every cancellation so the inconsistency can be detected afterwards

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** apis-and-backend-systems

**explanation**
Three copies of a rule can drift, and every remedy that leaves three copies in place is a way of noticing the drift rather than preventing it. One service holding the rule means no channel is in a position to apply a different one, and a fourth channel inherits it without any work. Tests, reviews and logs are all useful and none of them stops the fourth channel being written with a different number in it.

## FastAPI - MCQ - 1.2.25

**description**
A farm produce marketplace exposes a service that its buyer app and seller app both use. A developer suggests giving the seller app direct access to the database as well, so that a slow report can be generated faster.

Which consequence most seriously undermines the arrangement?

- **option1** A rule enforced by the service can now be bypassed by the seller app entirely
- **option2** The report will still be slow, because the database is the actual bottleneck
- **option3** The seller app will need a database driver added to its list of dependencies
- **option4** The two applications may then use different names for the same quantities

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** apis-and-backend-systems

**explanation**
The value of putting a service in front of the database is that the only operations available are the ones it offers, so rules cannot be skipped and tables cannot be reached directly. A second route around it removes that guarantee for every rule at once, and a change to a table now silently breaks whichever application was reading it. The other three are real costs and none of them is a loss of enforcement.

## FastAPI - MCQ - 1.2.26

**description**
A train enquiry service currently offers these addresses:

```
GET  /getTrainList
POST /createBooking
GET  /booking?action=view&id=4471
POST /booking?action=cancel&id=4471
```

Which redesign follows REST conventions?

- **option1** `GET /trains`, `POST /booking`, `GET /booking/4471`, `POST /booking/4471/cancel`
- **option2** `GET /getTrains`, `POST /bookings`, `GET /bookings/4471`, `DELETE /bookings/4471`
- **option3** `GET /trains`, `POST /bookings`, `GET /bookings/4471`, `PATCH /bookings/4471`
- **option4** `GET /trains/all`, `POST /bookings/new`, `GET /bookings/get/4471`, `DELETE /bookings/4471`

**answer** 3
**difficulty** hard
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** rest-api-fundamentals

**explanation**
Collections are plural, paths name resources and contain no verbs, and the method supplies the action. Only the third satisfies all three: cancelling is a change of state on an existing booking, which `PATCH` expresses without inventing a verb in the path. The first keeps a singular collection and a verb, the second keeps `getTrains`, and the fourth adds `all`, `new` and `get` to paths that already say what they name.

## FastAPI - MCQ - 1.2.27

**description**
A service returns a book's details at `GET /books/9481`. A developer edits the JSON they received, changing the availability from `false` to `true`, and expects the book to become available.

Why does nothing change on the server?

- **option1** The edit was not saved to disk before the developer inspected the value again
- **option2** What was received is a copy describing the book, not the book itself
- **option3** The availability field is computed, so it cannot be altered by any request
- **option4** The change requires the service to be restarted before it takes effect

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** rest-api-fundamentals

**explanation**
A response carries a representation: a description of how the resource stood at the moment it was sent. Editing that description alters a copy in the developer's hands and reaches nothing. Changing the resource means sending a request asking the server to change it, and letting the server decide. Saving, restarting and how the field is computed are all beside the point.

## FastAPI - MCQ - 1.2.28

**description**
A hospital service needs to expose the test results belonging to one patient. Two designs are proposed: `GET /patients/3312/results` and `GET /results?patient_id=3312`.

Which statement about the two is accurate?

- **option1** Only the first is valid, because a filter may never appear in a query string
- **option2** Only the second is valid, because nesting is not permitted beyond one level
- **option3** They are equivalent in every respect, so the choice is purely a matter of style
- **option4** Both are reasonable; the first reads the results as belonging to a patient

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** rest-api-fundamentals

**explanation**
Nesting expresses ownership and reads naturally when the child has no meaning apart from its parent, while a filtered collection suits results that are also queried in their own right by date or by test type. Both are conventional. Query strings exist precisely for narrowing, nesting one level deep is normal and is only discouraged when it grows deeper, and calling them identical ignores the difference in what each address says about the relationship.

## FastAPI - MCQ - 1.2.29

**description**
A product manager asks for a feature: "members should be able to return items they have recently bought."

Which response best reflects the backend developer's part in the work?

- **option1** Estimate the effort, since the requirement as stated is already unambiguous
- **option2** Build the simplest version and let the rules emerge from how it is used
- **option3** Ask what counts as recent, what happens to the money, and who else may return
- **option4** Ask the application team to decide the rules, since they own what users see

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** role-of-a-backend-developer

**explanation**
Turning an intention into a precise rule is part of the job rather than an interruption to it, and every one of those questions changes what the code must do. Estimating an ambiguous requirement produces an estimate for something nobody has defined. Letting rules emerge from use means discovering them from incidents, and the application team cannot own a rule that has to be enforced on the server.

## FastAPI - MCQ - 1.2.30

**description**
A backend team is about to publish the first version of a service that three other teams will build against. They are weighing which decision to spend most care on before writing any code.

Which is hardest to change afterwards, and therefore deserves that care?

- **option1** The shape of the interface: its operations, and what each one accepts
- **option2** The choice of database engine that will store the service's records
- **option3** The internal arrangement of modules and folders within the project
- **option4** The machine and platform the service will eventually be deployed onto

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** role-of-a-backend-developer

**explanation**
Once other teams have built against an interface, changing it means coordinating a change in every one of them, which is why it is agreed early and altered reluctantly. The other three are all substantial pieces of work and all of them are internal: a database, a folder layout and a deployment target can each be replaced without any caller noticing, provided the interface holds.

---

# Chapter 2 - Building Your First FastAPI Service

## FastAPI - MCQ - 2.2.11

**description**
A developer starts a FastAPI service in development mode, edits a handler to return a different message, saves the file, and sees the change without restarting anything. A colleague asks what to change before the service runs on a real machine.

What should be different, and why?

- **option1** Nothing at all, since the one command is intended for both situations
- **option2** The port, because the development port is reserved for local use only
- **option3** The reload behaviour, which watches files and is unwanted in production
- **option4** The framework, because the development server is a different program

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** fastapi-project-setup

**explanation**
Development mode watches the project and restarts on every change, which is exactly right while you are editing and wrong on a machine serving requests, where a restart drops whatever is in flight. The port is an ordinary choice with nothing reserved about it, the framework is the same in both cases, and treating the two situations as identical is the assumption being corrected.

## FastAPI - MCQ - 2.2.12

**description**
A developer runs the service and sees `Address already in use` instead of the usual startup lines. The terminal returns to a prompt.

What has happened, and what is the direct remedy?

- **option1** Another process holds the port; stop it or start this one on a different port
- **option2** The application object was given a name the framework does not recognise
- **option3** The file was saved with an error, so the reload watcher refused to start it
- **option4** The machine has run out of network connections and must be restarted

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** fastapi-project-setup

**explanation**
A port can be held by only one listener, and the usual culprit is a server started earlier and left running. Stopping it, or choosing another port, resolves it immediately. A naming mistake or a syntax error produces an entirely different message naming the file or the attribute, and nothing here suggests the machine is out of resources.

## FastAPI - MCQ - 2.2.13

**description**
A service needs `/reports` to answer both a request that lists reports and a request that creates one.

Which arrangement achieves that?

- **option1** One function decorated twice, once for each method, with a parameter naming it
- **option2** One function that inspects the incoming request and branches on the method
- **option3** One decorator listing both methods, with the framework choosing the function
- **option4** Two separate functions, one decorated with `get` and the other with `post`

**answer** 4
**difficulty** easy
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** path-operations-and-route-handlers

**explanation**
A route is a method and a path together, so the same path answering two methods is two registrations and therefore two functions, each named for what it does. Branching inside one function reintroduces by hand the dispatch the framework already performs, and the remaining options describe mechanisms that are not how the decorators work.

## FastAPI - MCQ - 2.2.14

**description**
A handler returns the Python value `{"issued_on": date(2026, 9, 3), "tags": ("new", "urgent"), "archived": None}`. The caller receives JSON.

Which describes what the caller sees?

- **option1** An error, because a date and a tuple cannot be placed into a response
- **option2** A string date, an array of two strings, and `null` for the archived field
- **option3** The date and tuple unchanged, since Python values survive the trip intact
- **option4** A number for the date, a nested object for the tuple, and `false` for archived

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** path-operations-and-route-handlers

**explanation**
JSON offers six kinds of value and none of them is a date or a tuple, so the date is written as a standard string and the tuple becomes the one ordered form JSON has, an array. `None` is spelled `null`. Nothing errors, nothing survives as a Python type, and `None` is not the same as `false`.

## FastAPI - MCQ - 2.2.15

**description**
A service declares `@app.get("/invoices/{invoice_id}")` with `def read_invoice(invoice_id: int)`. Requests arrive for `/invoices/007` and for `/invoices/12.0`.

What does the handler receive in each case?

- **option1** The integer `7` for the first; the second is refused before the handler
- **option2** The string `"007"` for the first, and the float `12.0` for the second
- **option3** The integer `7` for the first, and the integer `12` for the second one
- **option4** Both are refused, because neither is written as a plain whole number

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** path-parameters

**explanation**
Everything in an address is text, and the annotation says what that text must be converted to. `007` is an unambiguous whole number and converts to `7`, losing the leading zeros. `12.0` is not a whole number, so conversion fails and the request is refused with `422` before the handler runs. The annotation does real work here rather than merely documenting.

## FastAPI - MCQ - 2.2.16

**description**
A service is asked to serve forty thousand policy documents, each at its own address.

Which observation explains why one function is enough?

- **option1** The framework caches the first response and serves every later one from it
- **option2** Forty thousand routes are registered automatically when the service starts
- **option3** The documents are numbered in sequence, so a single range is declared
- **option4** The path is a registered pattern, and the varying part arrives as an argument

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** path-parameters

**explanation**
A path parameter leaves a blank in the address, so one registration matches every address of that shape and the framework passes the captured segment to the handler. Nothing is generated per document, nothing is cached to achieve it, and the mechanism does not depend on the identifiers being consecutive or numeric at all.

## FastAPI - MCQ - 2.2.17

**description**
A service must serve a file path of arbitrary depth, such as `/files/reports/2026/september/summary.pdf`, from a single handler. A plain `{file_path}` parameter matches only one segment.

What is the correct approach?

- **option1** Register one route for each depth the service is expected to encounter
- **option2** Accept the path as a query parameter, since it contains slash characters
- **option3** Declare the parameter with the path converter so it matches across slashes
- **option4** Replace the slashes with another character and reverse that in the handler

**answer** 3
**difficulty** hard
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** path-parameters

**explanation**
A path parameter stops at a slash by default, because a slash separates segments. Declaring it with the path converter tells the framework to match the remainder of the address including slashes, which is exactly the case here. Registering a route per depth caps what the service can serve, encoding the slashes away makes every address awkward, and moving a resource identifier into the query string misplaces it.

## FastAPI - MCQ - 2.2.18

**description**
A service declares `def list_orders(status: str = "all", limit: int = 20)`. A request arrives as `/orders?limit=abc`.

What happens?

- **option1** The handler runs with `limit` quietly set to its default of twenty
- **option2** The request is refused, and the message names `limit` as the problem field
- **option3** The handler runs with `limit` as the string `"abc"` for the code to check
- **option4** The handler runs and fails, so the caller receives a `500` in response

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** query-parameters

**explanation**
A default supplies a value when the parameter is absent; here it is present and unconvertible, which is a different situation. The declared type is checked before the handler is entered, so the request is refused with `422` naming the parameter, and the handler never sees a bad value or has to defend against one. Nothing falls back to the default and nothing raises inside the handler.

## FastAPI - MCQ - 2.2.19

**description**
A team is designing a service for lab reports. Two values are involved: which report is wanted, and whether the response should include the full test breakdown or only the summary.

Where does each belong?

- **option1** The report identifier in the path; the breakdown choice in the query string
- **option2** Both in the path, since both change what comes back to the caller
- **option3** Both in the query string, so that neither is required for a request to work
- **option4** The breakdown choice in the path; the report identifier in the query string

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** query-parameters

**explanation**
Changing the identifier means asking about a different report, which is a different resource and belongs in the path. Choosing the level of detail asks about the same report in another form, which is narrowing or presentation and belongs in the query string, where it can also be optional. Putting the identifier in the query string leaves the bare path naming nothing in particular.

## FastAPI - MCQ - 2.2.20

**description**
A service exposes `/dishes` with optional filters. A reviewer objects to a proposed `format` parameter that, when set to `summary`, returns objects with a different set of fields from the default.

Why is that objection reasonable?

- **option1** A query parameter may only ever hold text, never a named choice
- **option2** Every query parameter has to be optional, and this one would be required
- **option3** A filter should narrow which items come back, not change what each item is
- **option4** The parameter name clashes with one the framework reserves for itself

**answer** 3
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** query-parameters

**explanation**
A parameter that changes the kind of thing returned, rather than which ones, usually means two endpoints have been pressed into one, and every caller must then read the parameter to know what shape to expect. Narrowing is what filters are for. Query parameters hold named choices routinely, the parameter as described is optional, and no name is reserved.

## FastAPI - MCQ - 2.2.21

**description**
A service accepts a body declared with `quantity: int` constrained to at most five. A request arrives with `{"quantity": true}`.

What is the outcome, and what principle does it illustrate?

- **option1** Accepted as `1`, illustrating that any value converts to a number if it can
- **option2** Refused, illustrating that conversion happens only where it is unambiguous
- **option3** Accepted as `0`, illustrating that unknown types fall back to a zero value
- **option4** Refused, illustrating that a body may not contain boolean values at all

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** request-bodies-and-json

**explanation**
The string `"3"` converts to `3` because there is exactly one sensible reading of it. A boolean is not a quantity in any reading a caller would have intended, so it is refused rather than silently turned into one or zero. That is the line the framework draws: convert where the meaning is unambiguous, refuse where it is not. Booleans are perfectly valid in a body when a field is declared to hold one.

## FastAPI - MCQ - 2.2.22

**description**
A team declares a model for a delivery request and adds a rule that deliveries may not be scheduled on a public holiday, expressed as a list of dates held in the service.

Where should that rule be enforced, and why?

- **option1** In the model, as a type that admits only non-holiday dates by construction
- **option2** In the client, because it already displays a calendar to the person booking
- **option3** In the database, as a constraint that rejects rows carrying holiday dates
- **option4** In the handler or a service function, since it depends on data, not on shape

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** web-and-backend-foundations
**subTopics** request-bodies-and-json

**explanation**
Validation on a model answers whether the request is well formed: right fields, right types, values within declared limits. Whether a date happens to be a holiday is a business rule that depends on a list which changes, so it belongs where the service's rules live and produces a refusal the caller can understand. The client's calendar is a convenience, and a database constraint cannot express a list that is maintained in the application.

## FastAPI - MCQ - 2.2.23

**description**
A booking endpoint declares a path parameter for the venue, a query parameter for the currency, and a body carrying the booking details. A developer asks how the framework decides which is which.

What determines the source of each value?

- **option1** The order of the parameters in the function signature, from left to right
- **option2** A configuration file listing where each parameter name should be read from
- **option3** Whether the name appears in the path, and whether the type is a model
- **option4** The framework tries each source in turn until one of them yields a value

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** web-and-backend-foundations
**subTopics** request-bodies-and-json

**explanation**
A parameter whose name appears between braces in the path is taken from the path. A parameter declared as a model is read from the body. Anything else of a simple type is read from the query string. The rule is about the declaration rather than about position, no configuration file is involved, and nothing is guessed by trying sources in sequence.

## FastAPI - MCQ - 2.2.24

**description**
A partner team complains that the written API reference describes a field the service no longer returns. The service exposes generated documentation at `/docs`.

What should the partner team be told?

- **option1** Use the generated documentation, which is built from the running declarations
- **option2** Wait for the next release, when the written reference will be brought up to date
- **option3** Read the source directly, since generated documentation omits response shapes
- **option4** Send a request and inspect the response, as no document can be relied upon

**answer** 1
**difficulty** easy
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** automatic-api-documentation

**explanation**
The generated description comes from the same declarations the service runs, so it cannot describe a field that no longer exists. That is precisely the drift the hand-written reference suffers from. Waiting accepts a gap that will reopen, reading the source is unnecessary work for a caller, and generated documentation does describe response shapes when they are declared.

## FastAPI - MCQ - 2.2.25

**description**
A reviewer notes that an endpoint's generated documentation shows a response as an unspecified object, while its request body is fully described.

What most likely explains the difference?

- **option1** Response shapes are never included, so only requests can be described
- **option2** The documentation refreshes bodies immediately and responses on restart
- **option3** The endpoint returns an error status, and errors are always undescribed
- **option4** The body is declared with a model and the return value is not declared

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** automatic-api-documentation

**explanation**
The documentation describes exactly what has been declared. A body typed as a model yields a full description, while a handler that returns a plain dictionary with no declared response type gives the framework nothing to describe. Declaring the response shape fills the gap. Responses are describable in general, and neither refresh timing nor error statuses accounts for it.

## FastAPI - MCQ - 2.2.26

**description**
A developer wants to check that a new endpoint refuses a body with a missing required field, and needs to see the exact refusal message.

Which approach shows that most directly?

- **option1** Add a print statement to the handler and read the terminal output
- **option2** Send the incomplete body from `/docs` and read the response it displays
- **option3** Open the endpoint's address in a browser and inspect the rendered page
- **option4** Write an automated test now and read the assertion failure it produces

**answer** 2
**difficulty** easy
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** testing-an-api-manually

**explanation**
The refusal happens before the handler is entered, so a print statement inside it never runs and reveals nothing. The interactive documentation can send an arbitrary body with the right method and shows the status and the response as the caller receives them. A browser sends a `GET` with no body. An automated test is worth writing and is a slower route to a message you can see immediately.

## FastAPI - MCQ - 2.2.27

**description**
A developer testing by hand sends a request with a JSON body using a command-line client, and the service refuses it with a message about the body being absent.

Which omission most commonly causes this?

- **option1** The `Content-Type: application/json` header was not sent with the request
- **option2** The body was sent as a single line rather than formatted across several
- **option3** The client used `POST` where the endpoint expects `PUT` to be used
- **option4** The address was typed without the leading slash before the first segment

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** testing-an-api-manually

**explanation**
The header states what the body is, and without it the service does not treat the bytes as JSON, so it reports that no JSON body arrived. Formatting across lines makes no difference to a parser. A method mismatch produces `405 Method Not Allowed`, which names the method rather than the body, and a malformed address fails to reach the endpoint at all.

## FastAPI - MCQ - 2.2.28

**description**
A newly deployed service answers `/health` correctly but returns `404` for `/orders/3312`, which a colleague insists exists. The terminal shows no traceback.

What is the most useful next check?

- **option1** Restart the service, since routes are registered only at startup
- **option2** Inspect the database, since a missing order produces this response
- **option3** List the registered routes and compare them against the address sent
- **option4** Add error handling to the handler so the real cause is reported

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** web-and-backend-foundations
**subTopics** fastapi-errors-and-debugging

**explanation**
A `404` with no traceback means no registered route matched the address, so the handler was never reached and nothing inside it can be at fault. Comparing the registered paths against what was sent finds a typo, a missing prefix or a router that was never included. A missing order would be a deliberate `404` raised by a handler that did run, and no amount of error handling inside an unreached function helps.

## FastAPI - MCQ - 2.2.29

**description**
Two reports arrive about the same endpoint. One caller receives `422` with a message naming a field. Another receives `500`, and the terminal shows a traceback ending in `KeyError`.

What should be concluded?

- **option1** Both are caller errors, since a valid request would have succeeded in each case
- **option2** The first is the caller's to fix; the second is a defect in the service
- **option3** Both are service defects, since a service should never refuse any request
- **option4** The first is a service defect; the second is caused by malformed input

**answer** 2
**difficulty** easy
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** fastapi-errors-and-debugging

**explanation**
A `422` is the framework refusing input that does not satisfy a declaration, and the message names what to change, so the caller acts. A `500` with a traceback means the handler ran and raised, which is the service's own fault regardless of what prompted it, because a service should refuse bad input rather than crash on it. Refusing malformed requests is correct behaviour, not a defect.

## FastAPI - MCQ - 2.2.30

**description**
A service is reported as returning no data. Investigation shows the response is `200` with a body of `[]`, and the service log shows the handler ran without error.

Where should the investigation continue?

- **option1** In the framework, since an empty array suggests serialisation dropped the items
- **option2** In the request parsing, since the parameters clearly failed to reach the handler
- **option3** In the network, since an empty body indicates the response was truncated
- **option4** In the handler's own logic and the data it read, since it ran and found nothing

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** web-and-backend-foundations
**subTopics** fastapi-errors-and-debugging

**explanation**
A `200` with an empty array is a successful response reporting that nothing matched, which is a different situation from an error and points at the filter, the arguments or the stored data rather than at any failure. The handler ran and completed, so parsing succeeded, and the body is present and well formed rather than truncated. Serialisation does not silently discard items.
