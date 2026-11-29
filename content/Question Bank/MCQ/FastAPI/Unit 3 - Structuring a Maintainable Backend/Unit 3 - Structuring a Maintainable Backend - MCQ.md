# Unit 3 - Structuring a Maintainable Backend - MCQ

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - U.S.Q`
**Set 1 (questions 1 to 10) is the upload set.** It covers all 14 subtopics of this unit.
**Set 2 (questions 11 to 30) is the reserve bank.**

## Subtopic coverage in the upload set

| Subtopic | Covered by |
| --- | --- |
| `why-dependency-injection` | 3.1.1 |
| `fastapi-dependencies` | 3.1.2 |
| `dependency-chains` | 3.1.3 |
| `parameterized-dependencies` | 3.1.4 |
| `application-and-router-dependencies` | 3.1.4 |
| `resource-lifecycle-dependencies` | 3.1.5 |
| `dependency-overrides` | 3.1.5 |
| `why-backend-projects-need-structure` | 3.1.6 |
| `organizing-routes-with-apirouter` | 3.1.7 |
| `separating-business-logic` | 3.1.7 |
| `data-access-boundaries` | 3.1.8 |
| `application-configuration` | 3.1.9 |
| `application-lifecycle` | 3.1.9 |
| `middleware-and-cross-cutting-concerns` | 3.1.10 |

## Question type mix

No question in this set asks "what will the code print". The types used are: duplication-and-drift diagnosis, dependency-graph tracing, scope-and-caching reasoning, missing-check attribution, resource-lifecycle fault spotting, seam-and-testability reasoning, structural-defect spotting, boundary-placement reasoning, configuration-versus-data classification, and cross-cutting-concern placement.

---

# Set 1

## FastAPI - MCQ - 3.1.1

**description**
Two route handlers in a canteen API each check, inline, whether the kitchen is currently open before accepting an order. A third route is added later by a different developer, who copies one of the two existing checks rather than the other, because the two had already drifted slightly apart over time.

What is the underlying problem this reveals about the original design?

- **option1** The kitchen-hours logic should have been declared as a Pydantic field constraint from the start
- **option2** Duplicating the same decision into every route leaves no single place it is kept correct
- **option3** The third developer made a mistake that better code review would have caught, and the design itself was sound
- **option4** The two routes should each keep their own copy, since kitchen hours could reasonably differ by route

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** why-dependency-injection

**explanation**
Copying a check into a second route is a symptom, not the root cause; the root cause is that the decision was never given one authoritative home in the first place, so nothing stopped two copies from drifting apart or a third one from copying whichever version happened to be nearby. A field constraint would not help here, since "is the kitchen open right now" depends on the current time, not on the shape of a single field. The fix is a shared function every route calls, or depends on, rather than trusting each author to keep several copies of the same rule in sync by hand.

## FastAPI - MCQ - 3.1.2

**description**
A dependency function, `require_open_kitchen`, is currently called directly, by hand, inside two route bodies. A developer rewrites both routes to instead declare `Annotated[None, Depends(require_open_kitchen)]` as a parameter and removes the manual call from each body.

What changes in what FastAPI actually does with `require_open_kitchen`, compared to the manual version?

- **option1** Nothing changes; `Depends` is purely a documentation hint with no effect on execution order
- **option2** FastAPI now resolves its parameters from the request and calls it before the route body runs
- **option3** The dependency now runs after the route body instead of before it, so it can inspect the response
- **option4** The dependency now runs only once for the entire application's lifetime, regardless of how many requests arrive

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** fastapi-dependencies

**explanation**
`Depends` hands the resolving work to FastAPI itself: it inspects `require_open_kitchen`'s own parameters the same way it inspects a route's, pulls them from the request, calls the function before the route body executes, and turns any exception it raises into the response, all without the route body containing a manual call at all. It does not defer execution to after the response, and it does not run once for the whole application; each request resolves the dependency according to FastAPI's normal per-request rules.

## FastAPI - MCQ - 3.1.3

**description**
`get_delivery_window` depends on `get_student_hostel`, which itself depends on `get_current_student`. A single route also depends directly on `get_current_student` in its own parameter list, in addition to depending on `get_delivery_window`.

How many times does `get_current_student` actually run while handling one request to this route?

- **option1** Three times, once for each place it is named across the dependency graph
- **option2** Twice, once for the direct dependency and once for the chain
- **option3** Zero times, since a dependency needed by another dependency is never called directly by FastAPI
- **option4** Once, since FastAPI resolves the graph and reuses an already-computed result

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** dependency-chains

**explanation**
FastAPI builds the full dependency graph for a request before resolving anything, notices that `get_current_student` appears in it more than once, directly and through the chain, and calls it exactly once, handing the cached result to every place that asked for it. Without this, a dependency needed by several others would be recomputed once per path leading to it, and that cost would grow with every additional dependency built on top of it. The chain is still fully resolved; it simply shares one result rather than producing several.

## FastAPI - MCQ - 3.1.4

**description**
A `pagination(max_limit: int)` factory function returns a dependency, and it is attached as `Depends(pagination(max_limit=50))` on one route and `Depends(pagination(max_limit=200))` on another. Separately, an `orders_router` declares `dependencies=[Depends(require_open_kitchen)]` when it is created.

What do these two techniques have in common, and where do they differ?

- **option1** Both attach a dependency to every route on a router; they differ only in how the dependency is written
- **option2** Both reuse one dependency; the factory varies a setting, the router varies scope
- **option3** They are unrelated; the factory is a testing tool and the router-level declaration is a documentation feature only
- **option4** Both require the dependency to accept no parameters at all, since Depends cannot resolve parameterized callables

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** parameterized-dependencies, application-and-router-dependencies

**explanation**
A factory like `pagination(max_limit=...)` lets the same validation logic be reused with a different setting at each call site, so two routes share one definition while enforcing different limits. A router-level `dependencies=[...]` list is a different axis entirely: it attaches one dependency to every route a router currently has or will ever have, without repeating it on each route individually. Both avoid rewriting the same logic per route, but one varies configuration while the other varies scope, and neither is merely documentation or restricted to parameterless callables.

## FastAPI - MCQ - 3.1.5

**description**
A `get_db_connection` yield dependency acquires a connection before `yield` and releases it in a `finally` block after. Separately, a test overrides this same dependency using `app.dependency_overrides[get_db_connection] = get_fake_db_connection`, where `get_fake_db_connection` is also a yield dependency.

What do the `finally` block and the override both depend on being true about how the dependency was originally written?

- **option1** That the route using it is declared with `async def` rather than `def`
- **option2** That the dependency returns a database session and nothing else
- **option3** That the dependency has no parameters of its own
- **option4** That the dependency was declared as a parameter resolved by Depends

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** resource-lifecycle-dependencies, dependency-overrides

**explanation**
Both the guaranteed teardown and the ability to override rest on the same fact: the dependency was declared as something FastAPI resolves through `Depends`, not called directly inside a route's own body. That declaration is what lets FastAPI guarantee the code after `yield` runs regardless of success or failure, and it is the same seam `dependency_overrides` walks through to substitute a different callable for tests. A route that instead constructed its own connection inline would have neither guarantee, no matter what the connection was used for or whether the route was declared `async`.

## FastAPI - MCQ - 3.1.6

**description**
A team's `main.py` has grown to include route handlers that each inline their own validation, their own stock-checking logic, and their own persistence calls, copied and slightly modified from route to route as the file grew.

What does this pattern most directly risk, independent of how large the file has become?

- **option1** The same rule quietly drifting between routes as one copy is updated and another is not
- **option2** Slower response times, since every route now contains more lines of code to execute
- **option3** A syntax error, since Python enforces a maximum function length
- **option4** Nothing meaningful; a single large file has no functional disadvantage over several smaller ones

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** why-backend-projects-need-structure

**explanation**
The size of the file is not itself the defect; the defect is that the same kind of decision, what counts as a valid quantity, how stock is checked, is copied into multiple places rather than living in one, which is exactly what allows one copy to be fixed while a sibling copy is silently left behind. More lines of code do not by themselves slow down a response meaningfully, and Python enforces no such length limit. The risk is correctness drifting apart over time, not immediate performance or a language restriction.

## FastAPI - MCQ - 3.1.7

**description**
A `place_order` function contains no import of FastAPI, no `HTTPException`, and no reference to a request or a response; it only raises plain, custom exceptions like `OutOfStockError`. A thin route handler calls it and translates each exception into a specific HTTP status code.

What does keeping `place_order` free of any FastAPI import actually enable, beyond code style preference?

- **option1** It makes the function run faster, since importing FastAPI adds measurable overhead to every call
- **option2** It allows the function to be called directly in a test, with no HTTP layer involved
- **option3** It is required, since FastAPI forbids importing itself inside a function used by more than one route
- **option4** It changes nothing observable; the separation is purely cosmetic

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** organizing-routes-with-apirouter, separating-business-logic

**explanation**
A function with no dependency on FastAPI, HTTP, or a specific route can be called directly, from a test, a script, or a second route built later, and will behave identically every time, which is the practical payoff of keeping business logic separate from the thin adapter that translates it into HTTP. Nothing about importing FastAPI is forbidden inside a shared function, and the separation is not a performance technique; its value is testability and reuse, not raw speed.

## FastAPI - MCQ - 3.1.8

**description**
Business logic in a `restock` function accepts a `repo: DishRepository` parameter, a `Protocol` describing `get` and `save` methods, rather than constructing or referring to a specific storage class itself. Two different classes, one backed by a dictionary and one that records every call for tests, both satisfy this protocol.

What does `restock` actually know about which implementation it was handed?

- **option1** Nothing at all; it only relies on a matching `get` and `save`, regardless of class
- **option2** It knows the exact class at import time, since Python resolves `Protocol` types eagerly
- **option3** It requires the object to inherit from `DishRepository` directly, or it raises a `TypeError`
- **option4** It can tell whether the object is backed by a real database by inspecting its type

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** data-access-boundaries

**explanation**
A `Protocol` describes a shape, not a required base class; anything with a matching `get` and `save` satisfies it, so `restock` genuinely does not know or care which concrete class it was given, only that it behaves the way the protocol promises. This is what lets a dictionary-backed implementation and a test-only recording implementation both work through the identical business logic unchanged. Nothing about `Protocol` requires explicit inheritance or resolves types eagerly at import time in the way the distractor implies.

## FastAPI - MCQ - 3.1.9

**description**
A `Settings` class built with `pydantic_settings.BaseSettings` reads a database URL from an environment variable. Separately, a `lifespan` function opens a connection pool before `yield` and closes it after. A developer proposes reading the database URL fresh from `Settings()` on every single request, and re-opening the connection pool inside every request as well.

What is wrong with doing both of these on every request, given what each one actually is?

- **option1** Nothing is wrong; both are cheap operations meant to run once per request for correctness
- **option2** Both describe things fixed for the process's lifetime, so rebuilding either per request wastes work
- **option3** Settings can only be read once per process for technical reasons, but the connection pool is correctly rebuilt per request
- **option4** The connection pool must be rebuilt per request for thread safety, but Settings is correctly read once

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** application-configuration, application-lifecycle

**explanation**
Configuration values are fixed for the life of the process, set by whoever deployed it, not something that changes between one request and the next, so re-reading them per request is pure waste; caching a `Settings` instance once, for instance with `lru_cache`, is the correct pattern. A connection pool is exactly the kind of expensive, shared resource a `lifespan` function exists to set up once at startup and tear down once at shutdown, not something any single request should be opening for itself. Neither claim about a forced technical restriction on one of the two is accurate; the waste is the same shape in both cases.

## FastAPI - MCQ - 3.1.10

**description**
An application registers `TrustedHostMiddleware` with a fixed `allowed_hosts` list, and separately registers a custom logging middleware written with `@app.middleware("http")` that records the path and status of every request.

Which statement correctly distinguishes what each one actually does to a request?

- **option1** `TrustedHostMiddleware` can stop a request before any route runs; the logger only observes
- **option2** Both reject a request outright before any route runs; they differ only in what condition triggers the rejection
- **option3** The logging middleware can reject a request the same way TrustedHostMiddleware can, since both are declared as middleware
- **option4** Neither can affect whether a route runs; middleware can only modify a response after a route has already executed

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** middleware-and-cross-cutting-concerns

**explanation**
`TrustedHostMiddleware` genuinely can end a request early, rejecting one with an unrecognized `Host` header before any route is even selected. A logging middleware written around `call_next` is structured differently: it runs code before forwarding the request onward and code after the response comes back, but its purpose is to observe, not to block, so an ordinary implementation lets every request continue through to its route regardless of what it logs. Middleware in general is capable of acting before a route runs, which rules out the claim that it can only modify a response afterward.

---

# Set 2

## FastAPI - MCQ - 3.2.11

**description**
A shared `require_open_kitchen` function is called manually inside two separate route handlers. A test wants to verify that an order placed outside business hours is rejected, without waiting for or depending on the real current time.

Which change makes this test possible without touching the manually-written call itself?

- **option1** Nothing needs to change; the manual call already supports substituting a different time source
- **option2** Delete the check entirely for the duration of the test run
- **option3** Rewrite the test to run at a specific wall-clock hour every time it executes
- **option4** Give it an `is_open` parameter with a default, so a test can pass a different one in

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** why-dependency-injection

**explanation**
A function that decides what "open" means by calling a fixed, hardcoded check has nowhere for a test to intervene. Accepting the check itself as a parameter, with a sensible default, lets a test substitute an always-open version without editing the function under test, which is the manual, pre-`Depends` version of exactly the substitution dependency overrides formalize later. Timing the test to a specific real hour is fragile and will eventually fail as that hour passes, and disabling the check defeats the point of testing it.

## FastAPI - MCQ - 3.2.12

**description**
A route declares `student: Annotated[str, Depends(get_current_student)]`. A second, unrelated route in the same file calls `get_current_student()` directly inside its own body, without going through `Depends`.

What is different about how the second route's call behaves compared to the first route's?

- **option1** Nothing; both are resolved identically because the function itself is the same
- **option2** The second call runs twice, once for validation and once for execution
- **option3** The second call bypasses FastAPI's automatic parameter resolution entirely
- **option4** The first route's dependency is cached for the life of the application, while the second is not

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** fastapi-dependencies

**explanation**
`Depends` is what tells FastAPI to inspect a callable's own parameters and supply them from the request; a direct call inside a route body receives none of that automatic wiring, so whatever `get_current_student` expects, such as a header, has to be obtained and passed in by hand instead. Nothing here causes double execution, and dependency caching in FastAPI is scoped to a single request, not to the application's entire lifetime.

## FastAPI - MCQ - 3.2.13

**description**
`get_delivery_fee` depends on `get_student_hostel`, which depends on `get_current_student`. `get_current_student` raises an `HTTPException` because the request carries no valid header.

What happens to `get_student_hostel` and `get_delivery_fee`, and to the route that depends on `get_delivery_fee`?

- **option1** All three still run in sequence, each catching and logging the failure before continuing
- **option2** Only `get_delivery_fee` is skipped; `get_student_hostel` still runs using a default hostel
- **option3** The exception stops the chain there; nothing further up it ever executes
- **option4** The route body runs anyway, receiving `None` in place of the delivery fee

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** dependency-chains

**explanation**
A dependency chain fails at the exact point something raises; nothing below that point in the chain, and nothing depending on it further up, ever runs, including the route's own body, since FastAPI converts the exception directly into the response. There is no partial execution with a default value substituted, and nothing here catches or logs the failure automatically; that would require an explicit exception handler, a separate concern from the chain's own short-circuiting behaviour.

## FastAPI - MCQ - 3.2.14

**description**
`require_min_order_value(minimum: int)` is a factory that returns a dependency rejecting orders below a rupee amount. It is attached as `Depends(require_min_order_value(minimum=100))` on `/orders` and `Depends(require_min_order_value(minimum=500))` on `/orders/bulk`.

Why is this preferable to writing two separate, nearly identical dependency functions, one hardcoding 100 and the other hardcoding 500?

- **option1** It is not preferable; two separate functions would behave identically and are easier to read
- **option2** FastAPI requires dependencies to be factories whenever more than one route uses similar logic
- **option3** One shared definition is reused with a different setting, so a fix is made once
- **option4** Factories run faster than plain functions, since Python caches their return values automatically

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** parameterized-dependencies

**explanation**
Two hardcoded, nearly identical functions are exactly the kind of duplication this unit opened by warning against: a rule fixed in two places drifts the moment one copy is fixed and the other is not. A factory keeps the actual validation logic in one place and varies only the number each route needs, so a correction to the rule itself is made once. FastAPI has no such requirement about factories, and nothing about a factory function causes automatic caching of its results.

## FastAPI - MCQ - 3.2.15

**description**
`orders_router` is created with `dependencies=[Depends(get_current_student)]`. A second router, `reports_router`, is added later for an internal analytics dashboard and is included in the same application without any dependency of its own.

What does this omission actually expose, and why is it easy to miss in review?

- **option1** The gap only matters if `reports_router` shares a prefix with `orders_router`
- **option2** Nothing is exposed, since FastAPI applies the first router's dependencies to every subsequently included router by default
- **option3** `reports_router`'s routes fail to start the application at all, since every router must declare its own dependencies
- **option4** Its routes are reachable without authentication, and no deleted line exists to spot

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies

**explanation**
A router's dependencies apply only to that router; nothing carries over automatically from one included router to the next, so `reports_router` genuinely has no protection unless it is given its own. This kind of gap is specifically hard to catch because there is no line to notice missing, no diff showing a check being removed, only an absence from the start, which is exactly why a deliberate, router-by-router decision matters more than trusting a reviewer to notice silence. FastAPI does not refuse to start an application over a missing router-level dependency, and the gap has nothing to do with whether two routers happen to share a prefix.

## FastAPI - MCQ - 3.2.16

**description**
A `get_db_connection` dependency acquires a connection and returns it with a plain `return`, with no `yield` and no `finally` block. Three consecutive requests to a route depending on it all succeed individually.

What does succeeding on the first three requests fail to reveal about this dependency, and what would eventually expose it?

- **option1** Each success still leaks its connection; the pool only visibly drains later
- **option2** Nothing is hidden; a dependency using `return` instead of `yield` behaves identically once requests succeed
- **option3** The dependency fails immediately on the very first request, so three successes would be impossible with this code
- **option4** The leak only occurs if a route using this dependency raises an exception

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** resource-lifecycle-dependencies

**explanation**
`return` gives FastAPI no second half to run after the request finishes, so nothing releases the connection back to the pool, and every individual request can still look completely successful while quietly leaving one connection checked out that will never come back. The pool draining is a cumulative effect, only visible once enough leaked connections exhaust its fixed size, which is precisely why "the last three requests worked fine" is not evidence that a resource is being released correctly. The leak happens regardless of whether the route succeeds or raises, since neither path ever reaches release code that does not exist.

## FastAPI - MCQ - 3.2.17

**description**
`app.dependency_overrides[get_db] = get_fake_db` is set at the start of a test module, and a later test in the same module forgets to call `app.dependency_overrides.clear()` afterward.

What does this omission risk for tests that run after it in the same session?

- **option1** Nothing; overrides automatically reset between individual test functions
- **option2** `get_db` itself is permanently modified on disk once overridden
- **option3** The application fails to start for any test running after the override was set
- **option4** Later tests may unexpectedly run against the fake, since the override stays registered

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** dependency-overrides

**explanation**
`dependency_overrides` is a mapping on the application object that stays in effect until something removes the entry, so a test that fails to clear it leaves that substitution active for every test that runs afterward in the same process, which can make a later test's results depend on an earlier test's cleanup rather than on its own setup. Nothing about overrides resets automatically between test functions, nothing about setting one prevents the application from starting, and `get_db` itself, the original function, is never altered on disk; only which callable is substituted at request time changes.

## FastAPI - MCQ - 3.2.18

**description**
A reviewer describes a codebase as "a Big Ball of Mud" after finding that a validation rule exists in three slightly different forms across three routes, none of which reference a shared function.

Which statement best reflects what this term, as originally described, is actually diagnosing?

- **option1** A specific syntax error that becomes common in unusually large source files
- **option2** A codebase that uses more than one recognised design pattern at the same time
- **option3** A system with no deliberate separation between its parts
- **option4** A performance problem arising specifically from unusually large route handlers

**answer** 3
**difficulty** easy
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** why-backend-projects-need-structure

**explanation**
The term describes an absence of deliberate structure, most visibly the same kind of decision, here a validation rule, copied into multiple places rather than given one authoritative home, which is exactly the shape of the three-routes example. It is not a syntax error, not a claim about mixing design patterns, and not primarily about performance; it is about where decisions live and how easily they drift apart once duplicated.

## FastAPI - MCQ - 3.2.19

**description**
`dishes_router = APIRouter(prefix="/dishes")` declares `@dishes_router.get("/{dish_id}")`. A second router, `reviews_router = APIRouter(prefix="/{dish_id}/reviews")`, is included inside `dishes_router` using `dishes_router.include_router(reviews_router)`, which is itself included into the main application.

What is the final path of a route declared as `@reviews_router.get("")`?

- **option1** `/dishes/{dish_id}/reviews`, since each prefix is relative and the two combine
- **option2** `/{dish_id}/reviews`, since `reviews_router`'s own prefix is never combined with its parent's
- **option3** `/reviews`, since the innermost router's own route path always wins
- **option4** The application fails to start, since a path parameter cannot appear inside a router's prefix

**answer** 1
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** organizing-routes-with-apirouter

**explanation**
Each router only needs to know its own piece of the path; `reviews_router` describes `/{dish_id}/reviews` relative to wherever it ends up attached, and being included inside `dishes_router`, which itself carries `/dishes`, combines the two into `/dishes/{dish_id}/reviews`. Neither router needs to know the other's prefix in advance for this to work, a path parameter inside a router's own prefix is a normal, supported pattern, and the innermost route's path is combined with, not substituted for, its parent's prefix.

## FastAPI - MCQ - 3.2.20

**description**
A route handler contains the line `if quantity < 1: raise HTTPException(422, "quantity must be positive")`, embedded directly inside the route body alongside header parsing and status-code selection.

Why does this specific line belong to business logic rather than to the thin, HTTP-translating part of the route, even though it currently lives inside the route body?

- **option1** It does not require knowing anything about dishes, stock, or orders to evaluate
- **option2** Deciding what a valid quantity means is a domain rule, not an HTTP translation
- **option3** Any line that raises an exception is automatically part of the HTTP-handling layer, by definition
- **option4** It is actually correctly placed already, since business logic must always live inside the route function itself

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** separating-business-logic

**explanation**
The dividing line this chapter draws is not "does this line raise an exception," since a thin route body is allowed to translate an already-raised domain exception into a status code; the line is whether evaluating the rule requires domain knowledge. Deciding what a valid quantity means for an order is exactly that kind of decision, which is why it belongs in a plain function a test could call directly, with the route reduced to translating whatever that function decides into the correct HTTP response. Nothing about raising an exception mechanically places code in the HTTP layer, and business logic does not have to live inside a route function to be correct.

## FastAPI - MCQ - 3.2.21

**description**
A `DishRepository` protocol declares `get` and `save`. `InMemoryDishRepository` stores dishes in a dictionary; a second implementation is planned that will store dishes in a real database through SQLAlchemy.

What does introducing the second, database-backed implementation require changing in the `restock` business logic function that depends on `DishRepository`?

- **option1** `restock` must be rewritten to import SQLAlchemy directly, since business logic must match its underlying storage technology
- **option2** Every call to `restock` throughout the codebase, since the function's signature must be updated for each new implementation
- **option3** Nothing in `restock` itself; only the one place that decides which concrete repository to construct needs to change
- **option4** The `DishRepository` protocol must be discarded once a real implementation exists, since protocols are only useful before real storage is available

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** structuring-a-maintainable-backend
**subTopics** data-access-boundaries

**explanation**
`restock` was written against the `DishRepository` protocol's shape, not against any specific class, so a new implementation satisfying the same `get`/`save` shape slots in without `restock` changing at all; only the code that decides which concrete repository to construct for a given request needs to be updated. Nothing requires `restock` to import a specific storage library directly, and the protocol's usefulness does not expire once a real implementation exists; it is precisely what let the switch happen without touching business logic.

## FastAPI - MCQ - 3.2.22

**description**
A `Settings` class defines `database_url: str` with no default, read from an environment variable. A developer suggests also adding a `current_dish_prices: dict` field to the same class, populated once at startup, so routes can read prices "the same way they read configuration."

What is the problem with adding `current_dish_prices` to `Settings`?

- **option1** There is no problem; both are simply values a route needs to read
- **option2** Dictionary fields cannot be declared on a `BaseSettings` subclass at all
- **option3** `Settings` classes are not permitted to contain more than one field
- **option4** Prices are data that changes while the app runs, not config fixed at deploy time

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** application-configuration

**explanation**
The test that separates configuration from data is who sets it and when: configuration is fixed by whoever deploys the process and stays constant for its entire lifetime, while data changes through ordinary use of the application, which is exactly true of a dish's price. Folding a value like that into `Settings` would freeze it at startup, which is the wrong behaviour the moment a price actually changes during the day. Neither restriction offered as a distractor, a field-count limit or a ban on dictionary fields, describes a real limitation of `BaseSettings`.

## FastAPI - MCQ - 3.2.23

**description**
A `lifespan` function opens a connection pool before `yield` and closes it after. A separate `get_db` dependency, resolved per request through `Depends`, borrows a connection from that same pool and returns it when the request ends.

Which statement correctly distinguishes the scope each one governs?

- **option1** Both govern the same scope; `lifespan` and a per-request dependency are interchangeable ways of writing identical behaviour
- **option2** Neither has a defined scope; both run whenever FastAPI happens to schedule them
- **option3** `get_db` governs the whole application's lifetime, while `lifespan` runs once per request
- **option4** `lifespan` runs once for the whole application; `get_db` runs once per request

**answer** 4
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** application-lifecycle

**explanation**
`lifespan`'s own setup and teardown run exactly once, at the application's start and stop, which is the right scope for something every request will share, like a pool of real connections. `get_db` runs its own setup and teardown once per request, borrowing one connection from that shared pool and returning it when that specific request ends, which is a narrower and more frequent scope than the application's own lifetime. The two are not interchangeable, and their scopes are not reversed or undefined; each is fixed by how and where it was declared.

## FastAPI - MCQ - 3.2.24

**description**
`CORSMiddleware` is configured with `allow_origins=["https://tiffintrail.example.com"]`. A request arrives with `Origin: https://evil.example.com`.

What actually happens to this request at the server, and what changes for the browser that sent it?

- **option1** The server rejects the request outright with a 403, before any route runs
- **option2** The server still returns its normal response, minus the header a browser checks
- **option3** The request succeeds identically in every respect, since CORS headers have no effect on anything observable
- **option4** The route never executes, and the connection is silently dropped with no response at all

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** middleware-and-cross-cutting-concerns

**explanation**
CORS is not a server-side gate; the server still runs the route and returns its ordinary response regardless of the origin. What differs is a header in that response, the one telling a browser whether the calling page's own JavaScript is permitted to read it, which is present for an allowed origin and absent otherwise. A non-browser client ignores that header entirely and sees the response either way, which is precisely why CORS does not substitute for authentication or authorization, and why nothing here causes an outright rejection or a dropped connection.

## FastAPI - MCQ - 3.2.25

**description**
A route depends on `get_current_user`, which itself depends on `get_db`, a yield dependency borrowing a connection from a pool. A test overrides `get_db` with a fake, in-memory version but does not override `get_current_user` at all.

What happens when the test calls the route?

- **option1** `get_current_user` must also be overridden by hand, or the test fails outright with an error
- **option2** The override has no effect, since only dependencies declared directly on the route itself can be overridden
- **option3** `get_current_user` runs its real logic, but its own `get_db` resolves to the fake
- **option4** The fake `get_db` only applies if `get_current_user` is called before the route's other dependencies

**answer** 3
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** dependency-overrides, dependency-chains

**explanation**
`dependency_overrides` substitutes a callable wherever it appears in the resolved graph for a request, not only where it is named directly on a route, so `get_current_user` keeps running its own real logic while the `get_db` it depends on internally resolves to the fake version automatically. Nothing requires overriding every dependency along a chain individually, and nothing about resolution order changes whether the substitution applies; the override is keyed to the dependency function itself, wherever the graph needs it.

## FastAPI - MCQ - 3.2.26

**description**
A `require_permission("mark_dish_sold_out")` factory-produced dependency is attached to one route. Later, the same permission string is needed on a second route, and a developer considers writing a second, separately named dependency that hardcodes the same permission rather than reusing the factory call.

What is lost by hardcoding a second, separately named dependency instead of calling the same factory again?

- **option1** Nothing meaningful; a second hardcoded dependency behaves identically to calling the factory a second time
- **option2** The two checks become two independent copies rather than one shared definition
- **option3** FastAPI refuses to register two dependencies checking the same permission string
- **option4** The second route's dependency would run before the first route's, regardless of request order

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** parameterized-dependencies

**explanation**
Calling the same factory twice keeps both routes' checks visibly tied to one shared definition of what the permission check actually does, so a change to that logic reaches both routes automatically. A second, separately hardcoded dependency looks similar today but has quietly become two independent copies, exactly the drift risk this unit's very first lesson opened with, just wearing a dependency-shaped disguise. FastAPI imposes no such restriction on reusing a permission string, and dependency execution order is governed by the request's own dependency graph, not by which route happened to be written first.

## FastAPI - MCQ - 3.2.27

**description**
A router-level dependency is meant to require a valid student for every route under `/orders`. A developer accidentally passes it as `dependencies=Depends(get_current_student)` instead of `dependencies=[Depends(get_current_student)]`, omitting the list brackets.

Why does this specific mistake matter, beyond being a typo?

- **option1** `dependencies` expects a list, so a bare value can fail in a way easy to miss
- **option2** It does not matter; FastAPI accepts either form interchangeably
- **option3** The router will silently ignore the dependency entirely with no error of any kind
- **option4** Only `GET` routes on the router are affected; other methods are unaffected by this parameter

**answer** 1
**difficulty** medium
**bloomTaxonomy** analyze
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies

**explanation**
`dependencies` on an `APIRouter` is declared to accept a list, precisely because a router might need several independent checks attached together, not just one; passing a bare `Depends(...)` instead of a one-item list does not silently behave the same way, and the resulting failure is exactly the kind of thing that is easy to miss without actually exercising the protected routes. It is not a distinction FastAPI treats as interchangeable, it does not fail silently with the check simply skipped, and nothing about it is scoped to one HTTP method versus another.

## FastAPI - MCQ - 3.2.28

**description**
A codebase has a `services/` folder containing business logic functions with no FastAPI imports, a `routers/` folder containing thin route handlers, and a `repositories/` folder containing storage-specific classes satisfying shared protocols.

Which single sentence best describes what this folder structure is actually enforcing, beyond organizing files by name?

- **option1** That routing, business rules, and storage stay separable from one another
- **option2** That the application will run faster, since folders are loaded in parallel by the Python interpreter
- **option3** That every function in the codebase must be tested individually before the application can start
- **option4** That FastAPI requires exactly these three folder names to recognize a valid project

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** structuring-a-maintainable-backend
**subTopics** separating-business-logic, data-access-boundaries

**explanation**
The folder names themselves are a convenience; what actually matters is that routing, business rules, and storage are separated cleanly enough that changing how a dish is stored, for instance, does not force changes to the business logic that reads it, and changing a business rule does not force changes to how a route parses its request. Python does not load folders in parallel in a way that changes execution speed, FastAPI imposes no required folder-naming convention, and nothing here mandates a specific testing regime before startup.

## FastAPI - MCQ - 3.2.29

**description**
`app = FastAPI(dependencies=[Depends(get_current_user)])` is set at the application level. A `public_router`, meant to expose a genuinely open `/menu` endpoint with no login required, is included into the same application without any further change.

What happens to `/menu`, and what would need to change for it to be reachable without credentials?

- **option1** `/menu` now requires a valid identity too; a public route needs a deliberate exemption
- **option2** `/menu` remains open automatically, since application-level dependencies only apply to routers created after the application-level declaration
- **option3** `/menu` is unreachable entirely, since a router cannot be included into an application that declares its own dependencies
- **option4** Nothing changes for `/menu`, since router-level and application-level dependencies never combine

**answer** 1
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies, middleware-and-cross-cutting-concerns

**explanation**
An application-level dependency applies to every route the application serves, regardless of when a given router was created or included, so `/menu` now requires the same valid identity as everything else unless something specifically carves out an exception for it. That is the entire point of a default-deny posture: a route that should be public needs a deliberate, visible decision saying so, rather than openness being assumed unless someone remembers to add a check. Nothing about FastAPI prevents including a router into an application that declares its own dependencies, and application-level and router-level dependencies do combine rather than one silently overriding the other.

## FastAPI - MCQ - 3.2.30

**description**
A `require_permission` dependency and a `get_owned_album` dependency are both available for a `DELETE /albums/{album_id}` route. A developer attaches only `require_permission("delete_albums")` and skips `get_owned_album`, reasoning that "the user already has permission to delete albums."

What gap does this reasoning leave open, given what each dependency actually checks?

- **option1** None; possessing the permission to delete albums in general is sufficient to delete any specific album
- **option2** `get_owned_album` and `require_permission` check the exact same thing, so attaching only one is redundant either way
- **option3** A role permits deleting albums in general, but says nothing about this specific one
- **option4** The gap only matters for `GET` requests, not for `DELETE`

**answer** 3
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** structuring-a-maintainable-backend
**subTopics** application-and-router-dependencies, separating-business-logic

**explanation**
A permission check answers "does this role permit this kind of action at all," which is a question about the caller's role in general, not about any specific record; it says nothing about whether the particular album named in this request actually belongs to, or is otherwise claimed by, the caller making it. Skipping the ownership check reopens exactly the shape of gap that lets an authenticated, permitted caller delete a resource that was never theirs, which is not addressed by role permission alone and is not limited to any single HTTP method.
