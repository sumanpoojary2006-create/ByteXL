## Introduction

Sunil is integrating his company's app with a logistics partner's API, and the documentation is forty pages he has to read in full, because nothing in it can be guessed.

Every endpoint is a POST. There is `/getShipment`, `/updateShipmentV2`, `/cancelShipmentNow`, and `/shipmentStatusFetch`. Every one returns HTTP 200, including failures, which announce themselves in a JSON body as `{"error": "SHIPMENT_NOT_FOUND"}`. His monitoring, which watches for error status codes, reports perfect health while a quarter of the requests are failing.

Then a real problem. His code calls `/createShipment`, the connection times out after thirty seconds, and he does what any reasonable client does: retries. The partner's system now holds two shipments, and a truck is dispatched twice. The support conversation reveals that this is known, and the recommended approach is to call `/shipmentStatusFetch` before retrying, which is itself a request that can time out.

None of this is exotic. It is what happens when an interface is designed one endpoint at a time by people solving one problem at a time. REST is a set of constraints that, followed, make an interface predictable enough that Sunil would not have needed the forty pages.

**Definition:** `REST`, Representational State Transfer, is an architectural style for networked systems in which the interface is organised around `resources` identified by URIs, manipulated through a small uniform set of operations with well-defined meanings, and served by a stateless server.

![Sunil's chaotic logistics API hides failures inside HTTP 200 and creates two shipments when a timed-out request is retried](images/03_intro_sunil_chaotic_api.png)

## Resources, Not Actions

The first and largest shift is from verbs to nouns. A REST interface names *things* in its URIs and expresses *actions* in the HTTP method.

```text
  Action-oriented (what Sunil received)   Resource-oriented (REST)
  ------------------------------------    ---------------------------------
  POST /createShipment                    POST   /shipments
  POST /getShipment                       GET    /shipments/8841
  POST /updateShipmentV2                  PATCH  /shipments/8841
  POST /cancelShipmentNow                 DELETE /shipments/8841
  POST /listShipmentsForCustomer          GET    /customers/57/shipments
```

The right column has one thing the left does not: it is guessable. Knowing the pattern, Sunil can work out how to fetch a single shipment without opening documentation, and so can every developer who follows him. That is the practical meaning of the **uniform interface** constraint. It trades a little expressive freedom for an enormous amount of shared understanding.

A useful test for whether a URI is a resource: it should name something that could sensibly have a lifecycle, be linked to, and be talked about in a business conversation. `/shipments/8841` passes. `/shipmentStatusFetch` does not, because it names an operation, and operations belong in the method.

## The Methods, and the Two Properties That Matter Most

HTTP methods are not decoration. Each carries a contract that clients, proxies, and infrastructure all rely on.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Method</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Meaning</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Safe</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Idempotent</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>GET</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Retrieve a representation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>POST</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Create a subordinate resource, or submit</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>PUT</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Replace the resource entirely</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>PATCH</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Apply a partial modification</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Not necessarily</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>DELETE</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Remove the resource</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
    </tr>
  </tbody>
</table>

**Safe** means the request does not change state, so a browser, a crawler, or a proxy may issue it freely. This is why putting a state-changing operation behind a GET is a genuine hazard rather than a style violation: something will eventually fetch that URL for its own reasons, and your data will change.

**Idempotent** means that making the same request twice has the same effect as making it once. This is the property Sunil needed and did not have, and it is the single most valuable idea in this lesson.

Here is why it matters so much. **On an unreliable network, a client can never distinguish "the request failed" from "the request succeeded and the response was lost."** Sunil's timeout told him nothing about whether a shipment was created. If the operation is idempotent, this ambiguity is harmless: retry, and the outcome is the same either way. If it is not, every timeout forces a client to choose between losing an operation and duplicating one, and duplicating a shipment dispatches a truck.

POST is not idempotent by nature, and creation genuinely needs POST. The standard resolution is an **idempotency key**: the client generates a unique identifier for its intent and sends it with the request, and the server records it and returns the original result for any repeat. Payment providers do exactly this, and it is why a retried payment charges once.

```text
POST /shipments
Idempotency-Key: 4f1c9e2a-77b3-4d59-9a1e-2c3d4e5f6a7b
Content-Type: application/json

{"customer_id": 57, "weight_kg": 12.5, "destination_pin": "440001"}

201 Created
Location: /shipments/8841
```

A retry with the same key returns the same `201` and the same shipment, and no second truck is dispatched.

![Sunil organises a shipment resource around uniform HTTP methods, honest status codes, stateless requests, and accurate retry rules](images/03_concept_rest_resource_methods_v2.png)

## Status Codes Are Part of the Contract

Sunil's partner returned 200 for everything, which broke his monitoring and forced every caller to parse a body to find out whether the request worked. Status codes exist so that the outcome is legible to code that knows nothing about the business domain: proxies, caches, load balancers, retry libraries, and dashboards.

The categories carry meaning worth respecting. `2xx` means it worked. `3xx` means look elsewhere. `4xx` means the client sent something wrong and retrying unchanged will not help. `5xx` means the server failed and retrying may well help. That last distinction is the one automated clients act on, and collapsing it into 200 removes their ability to behave sensibly.

A working set is small: `200` for a successful read or update, `201` with a `Location` header for a creation, `204` for a successful operation with nothing to return, `400` for a malformed request, `401` for not authenticated, `403` for authenticated but not permitted, `404` for no such resource, `409` for a conflict with current state, `422` for well-formed but semantically invalid, `429` for rate limited, and `500` for an unhandled server failure. Pair every error with a body containing a stable machine-readable code and a human-readable message, since the status code says what category of thing went wrong and the body says which specific thing.

## Statelessness, Representations, and Layers

Three more constraints complete the practical picture.

**Statelessness** means each request carries everything needed to understand it, and the server keeps no client session between requests. The consequence, as in the previous lesson, is that any server can serve any request, which is what makes horizontal scaling and load balancing straightforward.

**Representations** separate a resource from its form. `/shipments/8841` is the resource; JSON is one representation of it, and CSV or PDF could be others, negotiated through the `Accept` header. The practical value is that the resource's identity survives changes to its format.

**Layered system** means a client cannot tell whether it is talking to the origin server or to a cache, gateway, or load balancer in front of it. This is what allows a CDN or an API gateway to be introduced without any client change, and it depends on the earlier constraints being honoured, since a cache can only be safely inserted if GET is genuinely safe.

**HATEOAS**, hypermedia as the engine of application state, is the constraint that responses should include links to available next actions, so a client discovers what it can do rather than hard-coding URIs. It is part of Fielding's definition, and it is worth being honest: the large majority of APIs described as RESTful do not implement it, and most teams get the value of REST without it. Knowing it exists matters for interviews and for reading the literature; treating its absence as a scandal does not match industry practice.

## When a REST API Stops Behaving Predictably

The mistakes worth naming, since Sunil met most of them: verbs in URIs, everything as POST, 200 for failures, no pagination on collections that grow without bound, exposing the database schema directly as the API so that every internal change becomes a breaking change, and no versioning strategy at all.

On versioning, the workable options are a path prefix such as `/v1/shipments`, which is ugly and completely unambiguous, or content negotiation through an `Accept` header, which is cleaner and harder to debug. Either is acceptable; having no plan is not, because an API with external consumers cannot make breaking changes in place. The discipline that reduces how often you need a new version is to add fields rather than change them, and never to remove one without a deprecation period.

It is also worth knowing when REST is the wrong shape. **RPC-style** interfaces, including gRPC, model calls as functions rather than resources, and they suit internal service-to-service communication where both sides deploy together and performance matters. **GraphQL** lets the client specify exactly which fields it wants in one request, which suits mobile clients that would otherwise make six calls and discard most of the data. REST's strength is that it is the lingua franca: any developer, any language, any tool, no client library required, and infrastructure that already understands it. For a public API, that is usually decisive.

## Your Turn

Take Sunil's partner's API, `/createShipment`, `/getShipment`, `/updateShipmentV2`, `/cancelShipmentNow`, `/listShipmentsForCustomer`, and redesign it.

Write the resource-oriented replacement for each: method, path, request body where relevant, success status code, and the two most likely error codes. Then extend it with two operations the original did not have, adding a tracking event to a shipment and listing all shipments in a delivery run, and notice that both fall naturally out of the resource model as sub-collections without needing new vocabulary.

Then answer the question that caused the duplicate truck. For each of your operations, mark whether it is safe and whether it is idempotent, and for every one that is not idempotent, write down precisely what a client should do when the connection times out. If your answer for any operation is "call something else first to check", you have reproduced the original problem, and the fix is an idempotency key that the client controls. Getting that one detail right is worth more than any amount of URL tidiness, and the next lesson takes on what happens when the thing behind the API is not one server but dozens.
