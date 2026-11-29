## Introduction

Harsh's codebase has three folders named `controllers`, `services`, and `repositories`, and he assumed for his first month that this meant it was layered.

Then he is asked to write a nightly job that recalculates loan eligibility, using the same rule the web application applies. He goes looking for the rule and finds it inside `LoanController.check()`, interleaved with reading form fields and constructing an HTTP response. To reuse it, his scheduled job would have to fabricate a fake web request.

He looks at the `services` folder for consolation. `LoanService.check()` exists, and its entire body forwards to the repository, adding nothing. It is a layer in the folder listing and a redirection in the code.

Then he finds the third thing. In two places, the HTML template calls a database query directly, because someone needed one extra field and the layers were in the way. The result is a system with the appearance of layering, the cost of layering, and none of its benefits: rules that cannot be reused, a middle layer that does nothing, and a bottom layer that everyone reaches past when inconvenient.

**Definition:** A `layered architecture` organises a system into horizontal layers, each with a defined responsibility, where a layer may depend only on the layers beneath it and never on those above, so that each layer can be understood, tested, and replaced in terms of the contract it offers upward.

![Harsh moves a loan rule out of a web controller so both web requests and nightly jobs can reuse it](images/05_intro_harsh_layering_mistakes.png)

## The Layers and What Each One Is Allowed to Know

The classical arrangement has three or four layers, and their value comes entirely from what each one is forbidden to know.

```text
  +-------------------------------------------+
  | Presentation   HTTP, HTML, JSON, CLI      |  knows: how to talk to humans
  +-------------------------------------------+
                    | may call
                    v
  +-------------------------------------------+
  | Application    use cases, orchestration    |  knows: the steps of a task
  +-------------------------------------------+
                    |
                    v
  +-------------------------------------------+
  | Domain         entities, business rules    |  knows: the business, nothing else
  +-------------------------------------------+
                    |
                    v
  +-------------------------------------------+
  | Infrastructure DB, queues, email, vendors  |  knows: the outside world
  +-------------------------------------------+
```

**Presentation** accepts input and renders output. It may know that a request arrived over HTTP, what a status code is, and how to format a date for an Indian user. It may not contain a business rule, which is exactly what Harsh found in `LoanController`.

**Application** orchestrates a use case: fetch these things, apply that rule, save the result, send a notification. It knows the sequence of a task. It should contain no rules of its own, which is why a well-written application layer often looks thin. Thin is not the same as pointless, and distinguishing the two is the subtlety this lesson turns on.

**Domain** holds the entities and rules that would be true whether or not a computer were involved. Loan eligibility, fee calculation, seat allocation. It is the most valuable layer and the one that should have the fewest imports; ideally it imports nothing but the standard library.

**Infrastructure** talks to everything external: databases, message brokers, payment gateways, email providers.

The rule that makes it an architecture rather than a folder convention is the **dependency rule**: dependencies point downward only. Presentation may call application, application may call domain, and nothing may call upward. The moment a domain class imports a web framework, the layering is decorative.

![Harsh explains downward dependency flow through presentation, application, domain, and infrastructure layers](images/05_concept_layer_dependency_flow.png)

## Closed Layers, and Why Skipping One Is Tempting

In a **closed** layered architecture, a request must pass through every layer in order; presentation may not skip application and call infrastructure directly. In an **open** arrangement, skipping is permitted.

Closed is the stricter and usually the right default, and the reason is substitutability. If every access to storage goes through the same layer, that layer can be replaced, instrumented, cached, or mocked in one place. If presentation sometimes queries the database directly, as Harsh's templates did, then no such change is possible without auditing the entire codebase, and the layer has stopped being a boundary.

The temptation to skip is real and should be understood rather than scolded. A developer needs one extra field on a page. Adding it properly means touching a repository method, an application method, and a presentation template, three files for one field, and the direct query is one line. Multiply that by a year of small pressures and the layering is full of holes.

The two defences are worth knowing. Make the correct path cheap: if adding a field through the layers is genuinely three tedious edits, the design deserves attention, because friction is what produces shortcuts. And enforce the rule with tooling rather than goodwill, using module visibility, dependency rules in the build, or an architecture test that fails when the presentation package imports the database driver. A boundary that depends on everyone remembering is a boundary with a half-life.

## The Failure Modes

Harsh's codebase exhibits three of the four common ones, and naming them makes them recognisable.

**Logic in the wrong layer.** The eligibility rule inside a controller. The symptom is always the same and always diagnostic: the rule cannot be reused by a second caller, whether that is a scheduled job, a command-line tool, or a test.

**Pass-through layers.** A service method whose body is a single forwarding call. This is what gives layering its reputation for ceremony, and the honest response is not to defend it but to ask what the layer is for. If the application layer genuinely has nothing to add for a simple read, letting presentation use a query service directly for reads is a defensible, deliberate design, sometimes formalised as separating reads from writes. What is not defensible is a layer that adds nothing and is mandatory.

**Leaking abstractions.** Database entities passed all the way up and rendered directly in the API response. It feels efficient and it welds your public interface to your schema, so that renaming a column becomes a breaking change for every client. The remedy is a separate representation at the boundary, which feels like duplication and is actually the decoupling you are paying for.

**The bypassed layer.** Queries in templates. Once this exists anywhere, the architecture's guarantees are gone everywhere, because nobody can any longer say where data access happens.

## Turning the Bottom Layer Around

Classical layering has one structural weakness worth understanding, because the fix is now the mainstream advice.

The domain layer, the most valuable and most stable part, sits above infrastructure and therefore depends on it. Business rules end up importing a database library. That is backwards: the thing that changes least depends on the thing that changes most.

**Hexagonal architecture**, also called ports and adapters, and its relatives **clean** and **onion** architecture, fix this by applying dependency inversion from the SOLID lesson. The domain defines the interfaces it needs, `LoanRepository` with a method like `applicants_pending_review()`, expressed in business language. Infrastructure implements those interfaces. The dependency arrow between domain and infrastructure now points upward, into the domain, and the domain depends on nothing at all.

```text
        Presentation        Scheduled job        Tests
              \                  |                 /
               \                 |                /
                v                v               v
            +-------------------------------------+
            |   Application  +  Domain            |   defines the ports
            +-------------------------------------+
                ^                ^               ^
               /                 |                \
        Postgres adapter   Email adapter    In-memory adapter
```

Two things follow immediately, and both are what Harsh needed. His nightly job becomes just another caller of the same application service, with no fake HTTP request anywhere. And the domain can be tested with an in-memory adapter, in milliseconds, with no database running.

## Layered Architecture at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Layer</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Contains</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Must never contain</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Changes when</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Presentation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Routing, serialisation, formatting</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Business rules, SQL</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The interface changes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Application</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Use-case steps, transactions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Domain rules, HTTP types</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A workflow changes</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Domain</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Entities, invariants, rules</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Frameworks, drivers, I/O</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The business changes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Infrastructure</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Repositories, clients, adapters</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Decisions about what is allowed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A vendor or technology changes</td>
    </tr>
  </tbody>
</table>

A word on cost, since layering is not free. Every layer adds a hop, an object translation, and a file to open when reading a request end to end. For a small tool, two layers are plenty and four are theatre. The signal that a layer has earned its place is that it has more than one caller above it or more than one implementation below it. A layer with exactly one of each is a pass-through waiting to be noticed.

## Your Turn

Take a project of yours with any folder structure suggesting layers and test whether the layering is real, using three checks rather than an opinion.

First, grep the presentation code for the name of your database library or ORM. Every hit is a hole in the boundary. Second, pick one business rule and try to call it from a context that is not the web application: a script, a test, a REPL. If you must construct a fake request, the rule is in the wrong layer. Third, open three methods in your service layer and count how many do anything other than forward a call. If most are forwarders, ask honestly what that layer is protecting.

Then perform one inversion. Choose a single place where domain or application code imports something from infrastructure directly, define the interface that code actually needs in the language of the business rather than of the database, and move the concrete implementation behind it. Write a second implementation that holds its data in a dictionary, and run your rule against it with no database running. When that test passes in milliseconds, you have felt the difference between layers that exist in folder names and layers that exist in the dependency graph, and the next lesson leaves layered request-response thinking behind for a style where nothing calls anything at all.
