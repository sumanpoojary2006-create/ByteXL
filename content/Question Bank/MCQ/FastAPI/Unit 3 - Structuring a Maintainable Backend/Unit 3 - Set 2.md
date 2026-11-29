# Unit 3 - Structuring a Maintainable Backend - MCQ Set 2

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - C.S.Q` where **C** is the chapter number running across the whole course, **S** is the set, and **Q** is the question number.

| Chapter number | Course chapter |
| --- | --- |
| 5 | 3.1 Dependency Injection in FastAPI |
| 6 | 3.2 Structuring Maintainable Backend Applications |

**Set 2 is the reserve bank: twenty questions per chapter.**
Every subtopic in Set 1 has at least two replacements here, so any Set 1 question can be swapped out without losing coverage. No scenario is reused from Set 1.

## Subtopic coverage

**Chapter 5** (7 subtopics, 20 questions)

| Subtopic | Covered by |
| --- | --- |
| `why-dependency-injection` | 5.2.11, 5.2.12, 5.2.13 |
| `fastapi-dependencies` | 5.2.14, 5.2.15, 5.2.16 |
| `dependency-chains` | 5.2.17, 5.2.18, 5.2.19 |
| `parameterized-dependencies` | 5.2.20, 5.2.21, 5.2.22 |
| `application-and-router-dependencies` | 5.2.23, 5.2.24, 5.2.25 |
| `resource-lifecycle-dependencies` | 5.2.26, 5.2.27, 5.2.28 |
| `dependency-overrides` | 5.2.29, 5.2.30 |

**Chapter 6** (7 subtopics, 20 questions)

| Subtopic | Covered by |
| --- | --- |
| `why-backend-projects-need-structure` | 6.2.11, 6.2.12, 6.2.13 |
| `organizing-routes-with-apirouter` | 6.2.14, 6.2.15, 6.2.16 |
| `separating-business-logic` | 6.2.17, 6.2.18, 6.2.19 |
| `data-access-boundaries` | 6.2.20, 6.2.21, 6.2.22 |
| `application-configuration` | 6.2.23, 6.2.24, 6.2.25 |
| `application-lifecycle` | 6.2.26, 6.2.27, 6.2.28 |
| `middleware-and-cross-cutting-concerns` | 6.2.29, 6.2.30 |

---

# Chapter 5 - Dependency Injection in FastAPI

## FastAPI - MCQ - 5.2.11

**description**
A driving school's service moves its authentication token from a header into a cookie. The check is written inline at the top of each of its thirty endpoints.

What does the change cost, and what would have made it cheap?

- **option1** One edit, since the token reading is identical in all thirty and can be replaced at once
- **option2** Thirty edits, and the remedy is a shared helper that each endpoint remembers to call
- **option3** Nothing, because where a token is carried is invisible to the code that reads it
- **option4** Thirty edits, one of which will be missed; declaring the requirement once avoids it

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** why-dependency-injection

**explanation**
Every endpoint that implements the check has to be edited, and the one that is missed is found by a user rather than by a test. A shared helper is an improvement and still relies on each endpoint calling it, so an endpoint can be written without one. Declaring the requirement and letting the framework satisfy it means the reading lives in a single function and every endpoint follows it automatically.

## FastAPI - MCQ - 5.2.12

**description**
A handler that lists bookings is thirty lines long. Twenty of them read a token, look up the account and check that the account is active, and ten are about bookings.

Beyond duplication, what has this cost?

- **option1** Nothing measurable, since the twenty lines are correct and run quickly enough
- **option2** The handler is no longer about its subject, and it cannot be tested without a token
- **option3** The handler now runs the checks twice, once inline and once inside the framework
- **option4** The bookings logic is unreachable, because the checks return before it can run

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** why-dependency-injection

**explanation**
Two costs beyond repetition. A function called `list_bookings` should be a short function about bookings, and two thirds of it is about tokens, which is not its subject. And a test of whether bookings are listed correctly now needs a valid token first, so most of its setup is about authentication rather than about the thing being tested.

## FastAPI - MCQ - 5.2.13

**description**
A colleague argues that dependency injection is only worth the effort on large projects, and that a small service should simply fetch what it needs inside each handler.

Which reply identifies the property being given up?

- **option1** A handler that fetches its own collaborators cannot have them substituted
- **option2** Small services grow, so the work will simply have to be done again later on
- **option3** Fetching is slower, since the framework can resolve requirements in parallel
- **option4** Fetching inside a handler makes the generated documentation incomplete

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** why-dependency-injection

**explanation**
Declaring what you need rather than obtaining it is what makes a collaborator substitutable, so a handler that reaches for its own database or token cannot be given a different one by a test or by a local development mode. That property is available immediately and does not depend on the project being large. Growth is a fair point and a weaker one, since it argues from the future rather than from what is lost now.

## FastAPI - MCQ - 5.2.14

**description**
A developer needs page and size parameters, plus a derived page offset, on several endpoints.

Which is the better dependency, and why?

- **option1** A function returning a tuple, since callers can unpack the three values positionally
- **option2** A separate parameter on each handler, since three values are too few to group
- **option3** A class, since it can compute the offset in one place and expose it as an attribute
- **option4** A dictionary, since it can grow new keys later without changing any handler

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** fastapi-dependencies

**explanation**
A class can derive values from what arrived and hand back a fully-formed object, so the offset is calculated once rather than repeated in every handler that wants it. A tuple unpacked positionally is a small puzzle at every call site. A dictionary loses the attribute access and the checking. Declaring the parameters separately on each handler is the repetition being removed.

## FastAPI - MCQ - 5.2.15

**description**
A service will not start, and the message says a value is not callable. The line in question reads `def report(s: Settings = Depends(get_settings()))`.

What is wrong?

- **option1** `Settings` must be declared as the dependency, not the function that returns it
- **option2** The default value must be `None`, with the dependency declared separately
- **option3** A dependency may not return a settings object, since configuration is not per request
- **option4** The brackets call the function, so its result is passed where the function belongs

**answer** 4
**difficulty** easy
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** fastapi-dependencies

**explanation**
`Depends` expects something it can call once per request, and the brackets hand it a settings object instead. The failure happens at import, before any request, and the fix is deleting two characters. It is a common slip because the correct and incorrect forms look almost identical. Nothing prevents a dependency from returning configuration.

## FastAPI - MCQ - 5.2.16

**description**
A handler declares `paginator: Paginator = Depends()`, with nothing inside the brackets.

Is that valid, and what does it mean?

- **option1** Valid: the annotation already names the class, so repeating it would be redundant
- **option2** Invalid: `Depends` always requires the dependency to be named inside the brackets
- **option3** Valid: it declares a dependency to be supplied later by an override in a test
- **option4** Invalid: an empty `Depends` is only permitted in a route's dependency list

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** fastapi-dependencies

**explanation**
When the annotation names the class, the framework uses that as the dependency, so writing it again inside the brackets adds nothing. The empty form is deliberate rather than a typo. It has nothing to do with overrides, which replace a dependency by identity, and nothing about it is restricted to a particular declaration site.

## FastAPI - MCQ - 5.2.17

**description**
A single declared requirement on a handler expands into nine functions spread across five files. A colleague debugging a `403` cannot tell where the refusal came from.

What does this indicate?

- **option1** A defect, since a chain that deep cannot resolve correctly within one request
- **option2** The depth has stopped paying for itself, and the handler no longer explains it
- **option3** Nothing, since chain depth is invisible at run time and costs nothing to resolve
- **option4** The chain should be flattened by having every dependency take the request directly

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** dependency-chains

**explanation**
Four levels is comfortable. When one requirement expands into nine functions across five files, the indirection has stopped earning its keep, and somebody debugging a refusal has a long walk ahead of them. It resolves correctly and it is no longer legible, which is the cost being paid. Passing the raw request to every dependency would undo the separation entirely.

## FastAPI - MCQ - 5.2.18

**description**
A dependency currently opens a database session and also reads and verifies the caller's token, returning both.

Why is that a problem for reuse?

- **option1** Two values cannot be returned from one dependency without a wrapper object
- **option2** The session and the token have different lifetimes, so one will be released early
- **option3** Anything wanting only a session must also take the token check it does not need
- **option4** The framework resolves it twice, once for each value the handler asks for

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** dependency-chains

**explanation**
One responsibility per level is what keeps a dependency reusable. Once it does two things, an endpoint that wants only a database session inherits the token check as well, so a public endpoint cannot use it at all. Splitting it into two, with the token one depending on the session one, lets each be taken on its own. Returning two values is possible, and the framework resolves each dependency once.

## FastAPI - MCQ - 5.2.19

**description**
A team is writing a dependency that resolves the current user and the organisation that user belongs to.

Which return shape is the better design?

- **option1** A tuple of the two, unpacked by every handler that declares the dependency
- **option2** A dictionary with two keys, so handlers read whichever value they happen to need
- **option3** Two separate dependencies, with handlers declaring whichever ones they require
- **option4** One object carrying both, so a handler receives something already assembled

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** dependency-chains

**explanation**
A dependency should return something useful rather than something clever, and an assembled object with named attributes reads clearly at every call site. A tuple unpacked positionally is a small puzzle repeated everywhere and breaks if the order changes. Two separate dependencies is a reasonable alternative and duplicates the lookup relationship in every handler that needs both together.

## FastAPI - MCQ - 5.2.20

**description**
A team writes `RequireRole("warden")` in a route decorator.

When does the role get stored, and when is it compared against the caller?

- **option1** Stored when the file is read; compared when a request reaches that route
- **option2** Both happen per request, since the object is rebuilt on every call
- **option3** Stored on the first request; compared on every request after that one
- **option4** Both happen at import, so the comparison uses whoever called last

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** parameterized-dependencies

**explanation**
There are two distinct moments. Configuration time is when the file is read: the object is constructed and the role is stored on it, and no request exists. Request time is when the framework calls the object, resolves the current user and compares against the stored role. Keeping the two apart is the whole idea behind a configurable dependency.

## FastAPI - MCQ - 5.2.21

**description**
A service needs a limit of ten requests a minute on search and one hundred a minute on reads, applied through the dependency system.

Which arrangement expresses that?

- **option1** One dependency that reads the limit from a header the caller supplies per request
- **option2** One dependency per limit, so `rate_limit_10` and `rate_limit_100` are separate functions
- **option3** One dependency that looks up the limit for the path in a table it consults at run time
- **option4** A configurable dependency, so `RateLimit(per_minute=10)` and `RateLimit(per_minute=100)`

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** parameterized-dependencies

**explanation**
The limits differ by a number, so a dependency configured with that number covers both and any future value with no new code. A function per limit is the duplication this exists to remove. Reading the limit from a header lets the caller choose their own. A lookup table by path works and moves the policy away from the route it applies to, so a reader of the route cannot see it.

## FastAPI - MCQ - 5.2.22

**description**
A configurable dependency is written as a class with `__init__` storing the setting and `__call__` performing the check per request.

Why must the check live in `__call__` rather than in `__init__`?

- **option1** `__init__` cannot raise, so a refusal written there would be silently discarded
- **option2** `__init__` runs once at import, when no request and no caller exist to check
- **option3** `__init__` runs per request, so the check would be repeated more often than needed
- **option4** `__call__` is the only method the framework is able to resolve dependencies for

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** parameterized-dependencies

**explanation**
Construction happens once, when the file is read, so there is no request, no headers and no caller to examine. The check needs the caller, which only exists per request, and that is what `__call__` receives. Confusing the two moments is the usual mistake with this pattern, and it produces a check that either cannot run or runs against whatever was last seen.

## FastAPI - MCQ - 5.2.23

**description**
A team places a dependency on the application that requires a valid token. The service also serves a public health endpoint and a sign-in endpoint.

What is the consequence?

- **option1** Nothing, since the framework exempts health and authentication endpoints by default
- **option2** The public endpoints become unreachable, because they cannot supply a token either
- **option3** The dependency runs twice on protected routes, once per scope it is declared in
- **option4** Sign-in still works, since a dependency cannot apply to the route that issues tokens

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies

**explanation**
An application-level dependency applies to every route, including the ones that exist so a caller can obtain a token in the first place, which makes sign-in impossible and the health check unusable by whatever monitors it. Nothing is exempted automatically. Declaring the requirement on the routers that need it, and leaving the public routes outside them, is the arrangement that works.

## FastAPI - MCQ - 5.2.24

**description**
A router carries a dependency that can refuse with `401`. A team member is surprised to see that refusal described on every endpoint of that router in the published API description.

Is that correct behaviour?

- **option1** Yes, and it is worth knowing, since the dependency genuinely applies to them all
- **option2** No, since only dependencies declared on a handler appear in the description
- **option3** No, and the remedy is to mark the router dependency as internal so it is hidden
- **option4** Yes, and it means the router dependency will also run for unmatched addresses

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies

**explanation**
The generated description shows router dependencies on every endpoint of that router, which is accurate: a caller of any of them really can receive that refusal. It is worth knowing in advance so it does not come as a surprise. A router dependency does not run for addresses that match no route in that router, since routing has to select the router first.

## FastAPI - MCQ - 5.2.25

**description**
A team wants to attach an audit log entry and a database session at router level, so that neither has to be declared on individual handlers.

Which of the two can be done that way?

- **option1** Both, since a router dependency can supply values to every handler beneath it
- **option2** Neither, since router dependencies run before routing and cannot use request data
- **option3** The audit entry only; the session must be declared where the handler can use it
- **option4** The session only; the audit entry has no value to return so it cannot be declared

**answer** 3
**difficulty** hard
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies

**explanation**
A router dependency is right for checks and side effects that either pass or raise, since the handler never sees what they returned. Anything the handler needs to use has to be declared on the handler, because that is how the value reaches it. So the audit entry fits and the session does not. Router dependencies do run after routing and do see request data.

## FastAPI - MCQ - 5.2.26

**description**
A team compares two ways of managing a database session: opening and closing it inside each handler, and a lifecycle dependency that yields it.

Which difference matters most for correctness?

- **option1** The dependency is faster, since the framework can pool what it manages itself
- **option2** The dependency releases the session even when the handler raises part way through
- **option3** The handler version cannot share one session across two functions in a request
- **option4** The dependency version is required for any handler declared as asynchronous

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** resource-lifecycle-dependencies

**explanation**
Code after the `yield` runs on the way out of the request whether the handler returned or raised, so nothing is left open by an early return or an exception. Doing it inside a handler means the closing line can be skipped by exactly the paths where releasing matters most. Sharing within a request is available either way through the per-request cache, and neither is required by asynchronous handlers.

## FastAPI - MCQ - 5.2.27

**description**
A monitoring dashboard shows the number of open database connections rising steadily over a day and never falling, though traffic is constant.

Which cause fits this pattern?

- **option1** Connections are opened per request and released only when the handler succeeds
- **option2** The pool size is too small, so requests are queuing and appear as open connections
- **option3** The lifecycle dependency yields the connection before the transaction has begun
- **option4** Requests are arriving faster than they complete, so the count reflects the backlog

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** resource-lifecycle-dependencies

**explanation**
A count that only goes up means something is acquired and not released on some path, and the usual path is the failing one: a closing line placed after the work is skipped whenever the work raises. Moving the release after a `yield`, where it runs on both paths, makes the count return to zero. A queue would rise and fall with load rather than climbing steadily.

## FastAPI - MCQ - 5.2.28

**description**
A team lists candidates for the teardown half of a lifecycle dependency: closing a connection, committing or rolling back, recording how long the request took, and sending a notification email.

Which one does not belong, and why?

- **option1** Committing, since a commit decides an outcome and outcomes belong to the handler
- **option2** Recording the duration, since the response has gone and the timing is now inaccurate
- **option3** Closing the connection, since the framework already releases resources on its own
- **option4** The email, since every request would then wait for it before it is truly finished

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** resource-lifecycle-dependencies

**explanation**
A request is not finished until its teardown finishes, so anything slow there is paid for on every single request, which is a good reason not to put sending an email in one. Closing, committing and recording a duration are all releasing or noting rather than working, and all belong. The framework does not release your resources for you, which is why the dependency exists.

## FastAPI - MCQ - 5.2.29

**description**
A test overrides `current_user` and passes. A later test in the same run, which expects an unauthenticated caller to be refused, fails.

What has happened, and what is the remedy?

- **option1** The second test needs its own override, since every test must declare one explicitly
- **option2** The first test's override was never applied, so the failure is in the first test
- **option3** The override outlived the first test, and clearing it must happen even on failure
- **option4** Overrides apply per module, so the two tests must be moved into separate files

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** dependency-overrides

**explanation**
An override left in place leaks into every test that runs afterwards, and the symptom is a test that passes alone and fails in the suite, or the reverse. The remedy is to set up, run and clear in a way that runs even when the test fails, which is what a fixture with a teardown provides. Moving files around only changes which tests are affected.

## FastAPI - MCQ - 5.2.30

**description**
A team wants a demonstration build of their service that is safe to show anybody, without maintaining a separate application.

Which approach does the dependency system make available?

- **option1** A second application object built from the same routers with different handlers
- **option2** A build-time flag that removes the sensitive endpoints from the router entirely
- **option3** Substituting the data source with sample data, leaving the endpoints untouched
- **option4** A middleware that rewrites every response body before it reaches the caller

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** dependency-overrides

**explanation**
Replacing the dependency that supplies data gives a version of the service running the same endpoints against sample data, with no separate build to keep in step. The same mechanism supports local development without a real payment provider. Removing endpoints changes what is being demonstrated, and rewriting bodies in middleware leaves the real data being fetched.

---

# Chapter 6 - Structuring Maintainable Backend Applications

## FastAPI - MCQ - 6.2.11

**description**
A team is asked what the rules are for cancelling a membership. The answer is that the rules are inside three endpoints, mixed with request parsing, status codes and response building.

Which cost does that arrangement impose most directly?

- **option1** The rules cannot be found without reading code that is mostly about something else
- **option2** The rules run more slowly, since parsing happens before any of them are reached
- **option3** The rules cannot be changed, since editing an endpoint changes its published contract
- **option4** The rules are duplicated automatically, since each endpoint parses its own request

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** why-backend-projects-need-structure

**explanation**
Asking what the rules are should be answerable by opening one file that contains rules and nothing else. When they live inside endpoints the answer is read the endpoints, and whoever does has to separate the rules from parsing, status codes and dictionary manipulation as they go. The rules can still be changed and are not duplicated by parsing.

## FastAPI - MCQ - 6.2.12

**description**
A team moves the meal cap out of an endpoint into a plain function `place_order(dishes, dish_id, quantity)`.

Which three things become possible that were not before?

- **option1** Faster requests, smaller endpoint files, and automatic validation of the arguments
- **option2** Database access from the rule, transaction control, and reuse across services
- **option3** A nightly script can call it, a test can call it directly, and the rule can be found
- **option4** The rule can be versioned, documented automatically, and exposed as its own endpoint

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** why-backend-projects-need-structure

**explanation**
The endpoint still works exactly as before, and three things are added. A script places an order by calling the function, with no request and no status code. A test checks the cap in one line. And somebody asking about the rules opens one file. Speed is unchanged, and nothing about the move involves databases or versioning.

## FastAPI - MCQ - 6.2.13

**description**
A colleague argues that a small service with six endpoints does not need layers, since everything fits comfortably in one file.

Which reply is strongest?

- **option1** Six endpoints will become sixty, so the work is unavoidable and should be done now
- **option2** One file cannot be imported by a test, so the endpoints are untestable as they stand
- **option3** A single file makes the generated documentation harder for callers to navigate
- **option4** Size is not the argument; the rules are unreachable from anything but a request

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** why-backend-projects-need-structure

**explanation**
The case for separating rules from endpoints does not rest on how many endpoints there are. Even with one, a rule buried in a handler cannot be called by a script, tested without building a request, or found by somebody asking what the rules are. Arguing from future growth is weaker because it concedes that today's arrangement is fine, and a single file is perfectly importable.

## FastAPI - MCQ - 6.2.14

**description**
A router is created with a prefix of `/members` and routes declared as `@router.get("")` and `@router.get("/{member_id}")`.

What are the resulting addresses?

- **option1** `/members` and `/members{member_id}`, since the empty path adds no separator
- **option2** `/members` and `/members/{member_id}`, with the prefix applied to every path
- **option3** `/` and `/{member_id}`, since a prefix affects only the generated documentation
- **option4** `/members/` and `/members/{member_id}`, with a trailing slash added to the first

**answer** 2
**difficulty** easy
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** organizing-routes-with-apirouter

**explanation**
The prefix is applied to every path in the router, so the word `members` is written once rather than at the start of every path in the file. The empty path yields the collection address and the parameterised one yields a single member. That single point of definition is most of the value: renaming the resource is one edit.

## FastAPI - MCQ - 6.2.15

**description**
A team has one router file per resource and wants every endpoint in the payments router grouped under one heading in the published description.

What achieves that?

- **option1** Tags declared on the router, which are applied to every route it contains
- **option2** A naming convention on the handler functions, which the description reads
- **option3** A separate application per resource, mounted at the appropriate prefix
- **option4** Ordering the routes in the file, since the description groups by declaration order

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** organizing-routes-with-apirouter

**explanation**
Tags set on the router are applied to every route in it, which is the same single-point-of-definition property as the prefix, and the generated description groups by them. Function names do not drive the grouping, declaration order does not either, and a separate application per resource is a great deal of machinery for a heading.

## FastAPI - MCQ - 6.2.16

**description**
A team splits routes into `orders.py` and `dishes.py`. A new requirement adds three endpoints for refunds, which relate to orders but have their own rules and their own reviewers.

What is the reasonable next step?

- **option1** Add them to `orders.py`, since refunds concern orders and files should be few
- **option2** Add them to a shared `misc.py`, since three endpoints do not justify a file
- **option3** Split by method instead, so the read and write paths can be reviewed separately
- **option4** Give refunds their own router file, since it is a resource people talk about

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** organizing-routes-with-apirouter

**explanation**
Dividing by resource means the answer to where the refund code is should be the file called `refunds.py`. Refunds are described independently, have their own rules and their own reviewers, which is what makes them a resource rather than a corner of orders. A shared file of leftovers becomes the place nobody can find anything, and splitting by method cuts every feature in half.

## FastAPI - MCQ - 6.2.17

**description**
A reviewer finds `from fastapi import HTTPException` at the top of a service module that contains ordering rules.

What does that import indicate?

- **option1** Nothing, since importing a symbol has no effect until it is actually used
- **option2** A missing abstraction, since the service should define its own exception class
- **option3** That the web layer has reached into the rules, which can no longer run without it
- **option4** A circular import risk, since the routers already import from this same module

**answer** 3
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** separating-business-logic

**explanation**
Anything about HTTP appearing in the service means it can no longer be called from a script, an import job or a plain test, which rebuilds the problem the separation was meant to solve. Defining its own exception is indeed the remedy, and the deeper point is what the import reveals about where the boundary now sits. The import is not harmless, because it is there to be used.

## FastAPI - MCQ - 6.2.18

**description**
A team is deciding what belongs in the service layer. The candidates are: choosing a `409` for a stock failure, deciding what a total costs, deciding when an order may be cancelled, and building the JSON shape of the reply.

Which belong in the service?

- **option1** All four, since each is a decision the service is best placed to make
- **option2** The total and the cancellation window, since neither mentions HTTP at all
- **option3** The status code and the total, since both are computed rather than presented
- **option4** The JSON shape and the cancellation window, since both describe the response

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** separating-business-logic

**explanation**
The service holds the rules: what may be ordered, what a total costs, when something may be cancelled. Status codes and response shapes are how a result is expressed over HTTP, and the moment either appears the service can no longer be called from anything but a request. The endpoint translates the service's own outcome into a status and a body.

## FastAPI - MCQ - 6.2.19

**description**
A service function needs the current time to decide whether a cancellation window has closed, and calls `datetime.now()` inside itself.

What does that cost a test?

- **option1** The test must patch a module-level name to control the clock it cannot pass in
- **option2** Nothing, since a test can wait until the window has closed before asserting
- **option3** The function becomes non-deterministic, so its result cannot be asserted at all
- **option4** The test must run in the same time zone as the machine the service runs on

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** separating-business-logic

**explanation**
Reaching for the clock inside the function is the same shape as reaching for a global: the test cannot supply a different one and must patch a name in another module, which depends on where that name is looked up. Taking the moment as an argument, or as an injected clock, makes the rule testable at any point in the window with no patching. Waiting is not a test.

## FastAPI - MCQ - 6.2.20

**description**
A repository method is named `query_dishes(where, params)` and callers pass SQL fragments to it.

Which renaming and signature better expresses a boundary?

- **option1** `run_sql(statement, params)`, which is honest about what the method actually does
- **option2** `get_dishes(filters: dict)`, which lets callers describe filters without writing SQL
- **option3** `fetch(table, where, params)`, which generalises the method across every table
- **option4** `visible_dishes()` and `dishes_by_category(category)`, named for what the caller wants

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** data-access-boundaries

**explanation**
A repository should be named for what the caller wants rather than for how the data is fetched, and a small deliberate set of such methods hides the query completely. A generic filter dictionary is closer and still asks the caller to think in terms of columns. Generalising across tables or renaming it honestly as SQL both keep the database in the caller's hands, which is what the boundary exists to prevent.

## FastAPI - MCQ - 6.2.21

**description**
A repository returns the database driver's own row objects, and endpoints read fields from them directly.

What happens when the team changes database drivers?

- **option1** Nothing, since row objects follow a standard shape shared across drivers
- **option2** Every caller reading a row must change, since the driver leaked past the boundary
- **option3** Only the repository changes, since callers are insulated by the method names
- **option4** The endpoints keep working and the tests fail, since only tests construct rows

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** data-access-boundaries

**explanation**
Handing back a driver-specific object means every caller depends on that library, so a change reaches the whole codebase rather than stopping at the repository. Returning plain dictionaries or your own objects keeps the boundary intact and makes the swap a change in one file. Row objects differ between drivers in attribute access, indexing and behaviour.

## FastAPI - MCQ - 6.2.22

**description**
A repository has grown to forty methods, most of which are a single query used by exactly one caller.

What does that usually indicate?

- **option1** A healthy repository, since each caller gets precisely the query it requires
- **option2** That the repository should be split into one class per endpoint that uses it
- **option3** That it grew a method per query rather than expressing what its callers need
- **option4** That the queries belong in the service, where the rules using them already live

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** data-access-boundaries

**explanation**
Two or three methods per resource, plus the ones a real feature genuinely needs, is the normal shape. Forty usually means a method was added for each query somebody wanted, which reproduces the database's surface behind new names and gains little. Splitting per endpoint keeps the count and adds classes, and moving queries into the service dissolves the boundary altogether.

## FastAPI - MCQ - 6.2.23

**description**
A team wants a service to refuse to start when a required setting is absent, rather than failing on the first request that needs it.

What achieves that?

- **option1** Declaring the settings in one validated object that is built when the service starts
- **option2** Reading every setting at the top of each module, so import fails when one is missing
- **option3** A health endpoint that checks the settings and reports unhealthy until they are set
- **option4** Catching the failure in each function and returning a clear message to the caller

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** application-configuration

**explanation**
One validated object built at startup checks every setting at once and names the missing one, before any traffic arrives. Reading at import scatters the checking and produces failures during test collection and documentation generation. A health endpoint reports the problem after the service has started. Catching per function accepts the late discovery and merely dresses it more neatly.

## FastAPI - MCQ - 6.2.24

**description**
A setting named `PAGE_SIZE` is stored as an environment variable and converted with `int()` at the point where a handler uses it. A deployment sets it to `twenty` by mistake.

When and how does that surface?

- **option1** At startup, since the environment is read and converted before any route is served
- **option2** Never, since a failed conversion falls back to the default declared in the code
- **option3** At import, since environment variables are read when the module is first loaded
- **option4** On the first request that reaches the conversion, as an error inside a handler

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-configuration

**explanation**
Everything in an environment is text, and converting it at the point of use means the conversion happens during a request, so the deployment looks healthy and the failure arrives in front of a user. Declaring the setting with its type in a validated settings object moves the conversion and its failure to startup, where it names the setting and stops the deployment.

## FastAPI - MCQ - 6.2.25

**description**
A team supports both real environment variables and a local `.env` file for the same settings object.

Which statement about that arrangement is correct?

- **option1** The file is read only when no environment variable of that name is present at all
- **option2** The file is for local development, and real variables configure a real deployment
- **option3** The file must be committed, since a deployment reads its defaults from the same file
- **option4** The two cannot be combined, since a settings object reads from exactly one source

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** application-configuration

**explanation**
Real environment variables are how a service is configured on a server and how a container is configured. A local file saves setting a dozen variables in every terminal while developing, and it is not what a deployment uses. Precedence between the two is a real detail and secondary to the point of each. The file holds local values and should not be committed.

## FastAPI - MCQ - 6.2.26

**description**
A team moves a connection pool from a module-level statement into the application's lifecycle function.

Which outcome follows?

- **option1** The pool is created per request, so each request gets an independent connection
- **option2** The pool is created at import, and the lifecycle function only closes it at the end
- **option3** Importing the module connects to nothing, and the pool opens before the first request
- **option4** The pool is created twice, once at import and once when the service starts up

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** application-lifecycle

**explanation**
A test that imports the module and never starts the service now touches no database, which is the main gain. The pool opens once, before the first request rather than per request, and the second half of the lifecycle function closes it when the service is asked to stop. Nothing is created at import any more, which is the whole point of the move.

## FastAPI - MCQ - 6.2.27

**description**
A team needs a warm cache loaded before the service accepts traffic, and released cleanly when it stops.

Where does that belong?

- **option1** In a dependency, so the cache is available to every handler that declares it
- **option2** In middleware, which can load the cache on the first request it happens to see
- **option3** At module level, since a cache should exist as soon as the code is imported
- **option4** In the lifecycle function, with loading before the yield and release after it

**answer** 4
**difficulty** easy
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** application-lifecycle

**explanation**
The lifecycle function is the pair of moments a service has: once before it starts serving, and once as it stops. Loading before the yield means the cache is ready before the first request, and releasing after it means shutdown is reached. A dependency runs per request. Middleware loading on first request leaves that request slow and races when several arrive together. Module level has no shutdown at all.

## FastAPI - MCQ - 6.2.28

**description**
A database is unreachable. In one service the pool is built at import; in another it is built in the lifecycle function.

How do the two failures differ for whoever has to diagnose them?

- **option1** The import failure is a traceback with no context; the other is reported at startup
- **option2** Both produce the same message, since the underlying connection error is identical
- **option3** The import failure is caught and retried; the lifecycle failure stops the process
- **option4** The lifecycle failure is silent, since startup errors are logged rather than raised

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-lifecycle

**explanation**
A failure at import happens while Python is still reading files, before the framework exists, so the message is a traceback with no request and no context, and it also breaks test collection and documentation generation. A failure in the lifecycle function happens at a named moment during startup, where it can be reported clearly and where a retry or a clear message can be arranged.

## FastAPI - MCQ - 6.2.29

**description**
A request arrives already carrying an `X-Request-ID` header, generated by another service that called this one.

What should the middleware do with it, and why?

- **option1** Replace it, so that every identifier in this service is generated consistently
- **option2** Use the value that arrived, so one exchange can be traced across both services
- **option3** Reject the request, since a caller must not choose values used for tracing
- **option4** Keep both, generating a second identifier and returning the pair to the caller

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** middleware-and-cross-cutting-concerns

**explanation**
Respecting an identifier that arrived means one exchange can be followed across every service it touched, which turns the order failed somewhere into a single search. Generating a new one at each hop breaks the chain into unconnected pieces. The identifier is for correlation rather than for authority, so a caller choosing it costs nothing, and returning a pair asks everybody downstream to decide which to use.

## FastAPI - MCQ - 6.2.30

**description**
A team lists candidates for middleware: adding security headers to every response, checking that a caller may read a particular order, recording one access log line per request, and compressing responses.

Which one does not belong there?

- **option1** The security headers, since they depend on which endpoint produced the response
- **option2** The compression, since it must run after the response body is fully built
- **option3** The ownership check, since it needs the order and the caller that middleware lacks
- **option4** The access log, since middleware cannot see the status code that was returned

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** middleware-and-cross-cutting-concerns

**explanation**
Middleware runs outside the dependency system and outside routing's knowledge of which record is being acted on, so it cannot resolve the current user or fetch the order, and a check needing both belongs in a dependency on the route. Headers, logging and compression all apply uniformly to every exchange, including responses for addresses that matched no route, and middleware does see the status code on the way out.
