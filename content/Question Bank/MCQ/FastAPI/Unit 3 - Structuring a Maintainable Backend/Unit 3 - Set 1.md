# Unit 3 - Structuring a Maintainable Backend - MCQ Set 1

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - C.S.Q` where **C** is the chapter number running across the whole course, **S** is the set, and **Q** is the question number.

| Chapter number | Course chapter |
| --- | --- |
| 5 | 3.1 Dependency Injection in FastAPI |
| 6 | 3.2 Structuring Maintainable Backend Applications |

**Set 1 is the upload set: ten questions per chapter, covering every subtopic in that chapter.**
Each chapter has seven subtopics, so three of them carry a second question.

## Subtopic coverage

**Chapter 5** (7 subtopics, 10 questions)

| Subtopic | Covered by |
| --- | --- |
| `why-dependency-injection` | 5.1.1 |
| `fastapi-dependencies` | 5.1.2, 5.1.8 |
| `dependency-chains` | 5.1.3 |
| `parameterized-dependencies` | 5.1.4 |
| `application-and-router-dependencies` | 5.1.5, 5.1.10 |
| `resource-lifecycle-dependencies` | 5.1.6, 5.1.9 |
| `dependency-overrides` | 5.1.7 |

**Chapter 6** (7 subtopics, 10 questions)

| Subtopic | Covered by |
| --- | --- |
| `why-backend-projects-need-structure` | 6.1.1 |
| `organizing-routes-with-apirouter` | 6.1.2 |
| `separating-business-logic` | 6.1.3, 6.1.8 |
| `data-access-boundaries` | 6.1.4, 6.1.9 |
| `application-configuration` | 6.1.5, 6.1.10 |
| `application-lifecycle` | 6.1.6 |
| `middleware-and-cross-cutting-concerns` | 6.1.7 |

## Question type mix

No question asks what a snippet prints. The types used are: omission attribution across many endpoints, declaration reading, chain reasoning, configuration-time versus request-time reasoning, scope selection, teardown ordering, substitution choice, reuse diagnosis, router organisation, layer placement, boundary judgement, startup-failure prediction, lifecycle reasoning, and cross-cutting placement.

---

# Chapter 5 - Dependency Injection in FastAPI

## FastAPI - MCQ - 5.1.1

**description**
A dental clinic's service has forty endpoints. Each begins with four lines that read a token from the header, look up the practitioner and refuse the request if the token is absent or unknown. One endpoint, added during a busy week, is missing those four lines and answers everybody.

Which description of the situation is most accurate?

- **option1** The endpoint was written badly, so a stricter code review would have caught it
- **option2** The token check is too slow to repeat, so it belongs in one shared function
- **option3** A rule written in forty places has forty chances to be absent, and this is one
- **option4** The framework should refuse to register an endpoint that reads no header

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** why-dependency-injection

**explanation**
The failure is silent: nothing errors, nothing is logged, and the endpoint simply answers everybody. Repetition is what makes it possible, and no amount of care removes the possibility while the rule lives in forty copies. Declaring the requirement once, so that every endpoint states it rather than implements it, is what makes omission visible. Speed is not the issue, and the framework cannot know which endpoints need a check.

## FastAPI - MCQ - 5.1.2

**description**
A handler declares a parameter it never uses:

```python
@app.get("/reports")
def reports(_key: str = Depends(require_api_key)):
    return build_reports()
```

Which statement about this is correct?

- **option1** It works, and the intent is clearer if the check moves to the route's dependency list
- **option2** It fails, because a dependency whose value is unused is not resolved by the framework
- **option3** It works, and the underscore is required for any dependency that returns nothing
- **option4** It fails at import, because a parameter must be used somewhere inside the function

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** fastapi-dependencies

**explanation**
The dependency runs and the check happens, so the code is correct, and every reader has to work out why an unused parameter is there. Moving it into the route decorator's `dependencies` list says plainly that this is a check whose value nobody needs. Dependencies are resolved whether or not the handler reads the result, and the underscore is only a naming convention.

## FastAPI - MCQ - 5.1.3

**description**
A service has `current_user` depending on `get_token`, which depends on `get_db`. A handler declares only `current_user`.

Within a single request, `get_db` is reached along two different paths.

How many times does it run?

- **option1** Twice, once for each path that reaches it during the request
- **option2** Once per level of the chain, so three times in this arrangement
- **option3** Once, because results are cached for the duration of one request
- **option4** Once for the whole service, since the result is kept between requests

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** dependency-chains

**explanation**
A dependency's result is cached for the duration of one request, so a function reached along several paths runs once and every consumer receives the same value. That is what makes a shared database session behave as one session rather than several. The cache is per request and nothing is carried into the next one, which is what keeps requests independent.

## FastAPI - MCQ - 5.1.4

**description**
A team needs role checks that differ per endpoint: warden on one, accountant on another, principal on a third. Writing one function per role produced five nearly identical functions.

Which approach removes the duplication?

- **option1** One function that reads the role from a query parameter supplied by the caller
- **option2** A single check for any role at all, with the endpoint verifying the specific one
- **option3** One function that inspects the request path and infers the role it should require
- **option4** A callable class configured with the role, so `RequireRole("warden")` checks it

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** parameterized-dependencies

**explanation**
Configuring an object once, when the file is read, and calling it per request separates the two moments cleanly: the role is stored at configuration time and compared at request time. Reading the required role from a query parameter lets the caller choose their own check. Inferring it from the path couples the rule to addresses, and pushing the specific comparison back into the endpoint restores the duplication being removed.

## FastAPI - MCQ - 5.1.5

**description**
Every endpoint on a router must require a valid token, and none of the handlers needs the resulting user object.

Where should the dependency be declared?

- **option1** On the router, in its `dependencies` list, so it applies to every route in it
- **option2** On each handler as a parameter, since only a handler can refuse a request
- **option3** In a middleware, since anything applying to several routes belongs there
- **option4** On the application, so future routers inherit the requirement automatically

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies

**explanation**
A check that either passes or raises, and whose value nobody needs, is exactly what a router-level dependency is for: it becomes the default rather than something each handler must remember. Declaring it per handler brings back the omission problem. Middleware cannot use the dependency system and has no access to resolved values. Putting it on the application applies it to routes that may not want it, including any public ones.

## FastAPI - MCQ - 5.1.6

**description**
A dependency opens a database connection, yields it, and closes it afterwards. A handler using it raises an exception part way through.

What happens to the connection?

- **option1** It stays open, because the exception prevented the teardown from being reached
- **option2** It is closed only if the handler catches the exception before returning
- **option3** It is closed, because the teardown runs whether the handler succeeded or raised
- **option4** It is closed on the next request, when the pool reclaims anything left open

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** resource-lifecycle-dependencies

**explanation**
The code after the `yield` runs on the way out of the request, including when the handler raised, which is precisely the case where releasing matters most. That is why a lifecycle dependency is more reliable than opening and closing inside a handler, where an early return or an exception can skip the closing line. Nothing is deferred to a later request.

## FastAPI - MCQ - 5.1.7

**description**
A test needs the endpoints to behave normally for a known student, without the test supplying a real token. `current_user` depends on `get_token`, which depends on `get_db`.

Which substitution is the narrowest that meets the need, and why does narrow matter?

- **option1** Replace `current_user`, since the test is about the student the endpoints see
- **option2** Replace the token header itself, leaving every dependency entirely untouched
- **option3** Replace the whole router, so the test controls exactly what the endpoints do
- **option4** Replace `get_db`, leaving the token reading and user lookup running for real

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** dependency-overrides

**explanation**
Overriding the narrowest thing leaves the most real logic in place, so the token reading and the user lookup still run and are still being tested against a substitute database. Replacing `current_user` skips that logic entirely, so a fault in it goes unnoticed. Supplying a header means minting a real token, which is what the test is trying to avoid, and replacing the router removes the thing under test.

## FastAPI - MCQ - 5.1.8

**description**
A developer writes `def search(p: Paginator = Depends(Paginator))` and a colleague changes it to `Depends()`. Elsewhere, a second developer writes `Depends(get_settings())` and the service will not start.

What is true of these two edits?

- **option1** Both are mistakes; a dependency must always be named inside `Depends`
- **option2** The first is a valid simplification; the second passes a result, not a function
- **option3** Both are valid; the second simply resolves its dependency once at import time
- **option4** The first breaks the annotation; the second is the recommended form for settings

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** fastapi-dependencies

**explanation**
When the annotation already names the class, repeating it inside `Depends` is redundant, so the empty form is a tidy simplification. The second passes the result of calling the function rather than the function itself, which fails at import with a message about the value not being callable, and the fix is deleting two characters. It is a common slip precisely because it looks so similar.

## FastAPI - MCQ - 5.1.9

**description**
A team puts a receipt email into the teardown of a lifecycle dependency, after the `yield`, reasoning that it should happen once the work is done. They also raise an `HTTPException` there when the email fails.

Which two problems does this create?

- **option1** The email is sent before the response, and the exception is reported twice over
- **option2** Teardown runs only on success, so failed requests silently send no receipt at all
- **option3** Every request pays for the email, and the exception cannot change a sent response
- **option4** The email blocks the next request, and the exception is swallowed without a trace

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** resource-lifecycle-dependencies

**explanation**
A request is not finished until its teardown finishes, so anything expensive there is paid for on every single request. And the teardown runs after the response has been produced, so raising there is too late to change what the caller sees. Teardown is for releasing things, not for doing work or deciding outcomes. It runs on failure as well as success, which is its main virtue.

## FastAPI - MCQ - 5.1.10

**description**
An application-level dependency performs a database lookup on every request. Traffic includes a large number of requests to addresses that do not exist.

What is the consequence?

- **option1** Every mistyped address pays for the lookup, since it runs before routing decides
- **option2** Nothing, because a request that will end in `404` skips application dependencies
- **option3** The lookups are cached across requests, so repeated bad addresses cost nothing
- **option4** The framework reorders the work so that routing always resolves first

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies

**explanation**
A dependency at that scope runs on every request reaching the application, including ones that will end in a `404`, so an expensive one is paid for by every mistyped address anybody sends. That is the reason to keep broad dependencies cheap and to push anything costly down to the routes that genuinely need it. The per-request cache does not span requests.

---

# Chapter 6 - Structuring Maintainable Backend Applications

## FastAPI - MCQ - 6.1.1

**description**
A rule capping orders at three meals is written inside an endpoint, among request parsing, status codes and dictionary building. A nightly reconciliation script now needs to apply the same cap.

Which of these is the most fundamental consequence?

- **option1** The script must duplicate the parsing code as well as the rule it actually wants
- **option2** The rule cannot be used without a request, so the script cannot reach it at all
- **option3** The script will be slower, since it must construct a request for every order
- **option4** The rule must be rewritten as a database constraint before anything can share it

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** why-backend-projects-need-structure

**explanation**
A rule living inside an endpoint is reachable only through an HTTP request, so nothing that is not a web request can use it: not a script, not an administrative tool, not an import. The same property makes it untestable on its own, since checking one comparison requires starting an application and inspecting a status code. Moving it into a plain function makes it callable from anywhere.

## FastAPI - MCQ - 6.1.2

**description**
A team is splitting a large route file. One proposal is `gets.py` and `posts.py`; another is `orders.py` and `dishes.py`; a third is `models.py`, `handlers.py` and `responses.py`.

Which is right, and on what principle?

- **option1** The third, because separating models from handlers keeps each file single-purpose
- **option2** The first, because grouping by method makes the read and write paths easy to audit
- **option3** Any of them, since the arrangement of files has no effect on how changes are made
- **option4** The second, because dividing by resource keeps one feature's code in one place

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** organizing-routes-with-apirouter

**explanation**
Dividing by resource means that when somebody asks where the order code is, the answer is the file called `orders.py`. Splitting by method cuts every feature in half, so changing anything about orders means editing two files. Splitting by layer inside the router package is the same mistake in another direction: one feature spread across three files, with every change touching all of them.

## FastAPI - MCQ - 6.1.3

**description**
A service function that places an order is written to raise `HTTPException(status_code=409)` when stock has run out, so the endpoint can simply call it and return.

Why is that a mistake?

- **option1** The service now depends on HTTP, so nothing except a request can call it
- **option2** `HTTPException` may only be raised inside a function decorated as a route
- **option3** A `409` is the wrong status, and the service has chosen it on the caller's behalf
- **option4** Exceptions cross layers poorly, so the service should return an error value

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** separating-business-logic

**explanation**
The moment anything about HTTP appears in the service, it can no longer be called from a script or a test without the web layer, and the original problem has quietly been rebuilt. The service should raise its own exception, such as `OutOfStock`, and the endpoint translates that into a status code. Raising it outside a route is technically permitted, and the status choice is a separate argument.

## FastAPI - MCQ - 6.1.4

**description**
A team is deciding what belongs in a repository. Two candidate rules are: hidden dishes never appear in any read, and students may order at most three meals.

Where does each belong?

- **option1** Both in the repository, since both restrict what a caller is able to obtain
- **option2** Both in the service, since a repository must contain no conditions of any kind
- **option3** The meal cap in the repository; the visibility filter applied by each caller
- **option4** The visibility filter in the repository, and the meal cap in the service

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** data-access-boundaries

**explanation**
A filter that applies to every read without exception is defensible as a storage concern, and putting it in one place means no caller can forget it. A cap on how many meals a student may order has nothing to do with storage and belongs with the rules, where it can be found, changed and tested. The judgement is worth making explicitly rather than by habit, since the line is genuinely a matter of degree.

## FastAPI - MCQ - 6.1.5

**description**
A service reads `SMTP_KEY` inside the function that sends a receipt, and converts `PAGE_SIZE` with `int()` at the point of use. The service starts cleanly and fails four hours later when the first order is placed.

What is the underlying fault?

- **option1** The settings are read too often, so each request pays for the conversion again
- **option2** Configuration is checked when it is used rather than when the service starts
- **option3** Environment variables cannot hold numbers, so `PAGE_SIZE` should be a file setting
- **option4** The receipt function should catch its own errors so a missing key is survivable

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-configuration

**explanation**
Nothing at startup looks at either value, so the service is confidently broken and does not know it, and a user discovers the missing key. Declaring configuration in one place that is validated when the service starts converts both faults into a refusal to start, naming the setting. Everything in an environment is text, which is why the conversion is needed; the mistake is when it happens rather than that it happens.

## FastAPI - MCQ - 6.1.6

**description**
A module creates a database connection pool at import time, as a module-level statement.

Which three consequences follow?

- **option1** The pool is shared correctly, is closed automatically, and fails loudly if unreachable
- **option2** Tests importing it connect, nothing closes the pool, and failures are unreadable
- **option3** A pool is built per request, connections leak steadily, and shutdown is never reached
- **option4** Import is delayed until first use, so nothing connects until a request arrives

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-lifecycle

**explanation**
Import happens when tests import the module and when a tool reads the application to generate documentation, so all of those now try to connect. Importing has no matching moment at the end, so nothing closes the pool. And a failure at import occurs while Python is still reading files, before the framework exists, producing a traceback with no request and no context. A lifecycle function gives a startup and a shutdown that can be reached.

## FastAPI - MCQ - 6.1.7

**description**
A team wants every response, including those for addresses that match no route, to carry a request identifier and a timing header.

Where must that be implemented, and why?

- **option1** In a dependency on the application, which runs before any handler is chosen
- **option2** In a shared helper each handler calls before it returns its response object
- **option3** In middleware, which wraps every request including those ending in a `404`
- **option4** In an exception handler, since only that path can reach unmatched addresses

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** middleware-and-cross-cutting-concerns

**explanation**
Middleware wraps the whole exchange, so it sees requests that match no route, and the `404` is the case support most often asks about and the one no endpoint-level solution can reach. A shared helper depends on every handler remembering it and cannot touch unmatched addresses at all. An exception handler covers errors and not successful responses.

## FastAPI - MCQ - 6.1.8

**description**
A service function is written as `def place_order(dish_id: str, quantity: int)` and reaches for a module-level `DISHES` dictionary inside its body. A colleague changes it to take `dishes` as an argument.

What does that change buy?

- **option1** The function can be tested and reused against any source of dishes, not one global
- **option2** The function becomes faster, since a lookup in a parameter is cheaper than a global
- **option3** The function is now thread-safe, which the previous version could not have been
- **option4** The function no longer needs an import, which removes a circular dependency risk

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** separating-business-logic

**explanation**
Reaching for a global ties the rules to one particular source of data, so a test must arrange that global and no other caller can supply a different one. Taking it as an argument means the same rules run against a test fixture, a real repository or an import, and the function states its requirements in its signature. Speed and thread safety are not what is at stake.

## FastAPI - MCQ - 6.1.9

**description**
A repository exposes `query_orders(where: str, params: list)` and returns the driver's own row objects.

Which two criticisms are fair?

- **option1** The name is too short, and returning rows is faster than building dictionaries
- **option2** Callers must write SQL fragments, and every caller now depends on the driver
- **option3** The method count is too low, and rows cannot be serialised into a response
- **option4** Parameters should be a dictionary, and rows should be converted by the endpoint

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** data-access-boundaries

**explanation**
A repository should be named for what the caller wants rather than for how it is fetched, so `active_orders_for(student_id)` hides the query while `query_orders(where, params)` is a database with extra steps: the caller still has to know what a `where` clause is. Returning the driver's own objects leaks the library into every caller, so a change of driver reaches the whole codebase. Plain dictionaries or your own objects keep the boundary intact.

## FastAPI - MCQ - 6.1.10

**description**
A settings object is exposed two ways: a cached `get_settings()` that any module may import and call, and the same function declared as a dependency on handlers that need it.

Which statement compares them correctly?

- **option1** They are equivalent, since both return the identical cached object every time
- **option2** The import form is safer, because a dependency can be replaced by any caller
- **option3** The dependency form is required, since importing settings creates a circular import
- **option4** The dependency states the requirement in the signature and can be replaced in a test

**answer** 4
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** application-configuration

**explanation**
Importing and calling works anywhere and is a hidden global: nothing in a function's signature says it depends on configuration, and a test cannot change it without reaching into the cache. Declared as a dependency, the requirement is visible and can be substituted in the ordinary way with nothing to clear. Being replaceable in a test is the point rather than a hazard.
