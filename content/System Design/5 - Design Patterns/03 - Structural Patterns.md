## Introduction

Sana integrates a courier called Speedex, and the integration works on the first day.

Speedex returns compact JSON: a status as an integer, a location as a three-letter code, an expected time as a Unix epoch, and the tracking reference under a key called `ref`. Sana writes a lookup from the integer to a readable status, uses it on the tracking page, and ships.

Two months later that shape has spread. The delay-alert job decodes the same integer. A report filters on `st == 4`. The customer-facing page displays `NGP` to a user in Nagpur because nobody mapped the code to a city name. And when the company signs a second courier whose response uses entirely different field names, there is no single place to change, because Speedex's vocabulary has become the application's vocabulary.

**Definition:** `Structural patterns` organise classes and objects so that incompatible or complex components can work together behind stable boundaries, without either side adopting the other's shape.

![A legacy response format translated at the boundary before it reaches clean internal code](images/03_intro_sana_vendor_shape.png)

## The Vendor's Vocabulary, Spreading

Reading the code below: `fetch_from_carrier` stands in for the vendor SDK. Notice that the status integer is decoded in two separate places, and that `loc_cd` reaches the user interface untranslated.

```python
def fetch_from_carrier(tracking_id):
    return {"st": 3, "loc_cd": "NGP", "eta_ep": 1755000000, "ref": tracking_id}


STATUS = {1: "booked", 2: "collected", 3: "in_transit", 4: "delivered"}


def shipment_page(tracking_id):
    raw = fetch_from_carrier(tracking_id)
    status = STATUS[raw["st"]]                     # vendor codes decoded here
    city = raw["loc_cd"]                           # vendor abbreviation shown to a user
    return f"Shipment {raw['ref']}: {status} at {city}"


def send_delay_alert(tracking_id):
    raw = fetch_from_carrier(tracking_id)
    if raw["st"] == 3:                             # the same vendor code, decoded again
        return f"Alert: {raw['ref']} still {STATUS[raw['st']]}"
    return "no alert"


print(shipment_page("BLR9931"))
print(send_delay_alert("BLR9931"))
```

```
Shipment BLR9931: in_transit at NGP
Alert: BLR9931 still in_transit
```

The knowledge that `3` means in transit now lives in two functions, which is knowledge duplication in the DRY sense. And the second courier cannot be added without touching both.

## Adapter: Translate Once, at the Boundary

Reading the code below: `Shipment` is the application's own vocabulary, and each adapter converts one vendor's shape into it. The consumer function at the bottom is the point of the exercise, because it works with either courier and mentions neither.

```python
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Shipment:                                    # our vocabulary, not the vendor's
    reference: str
    status: str
    city: str
    expected: datetime


CITIES = {"NGP": "Nagpur", "BLR": "Bengaluru"}


class SpeedexAdapter:
    STATUS = {1: "booked", 2: "collected", 3: "in_transit", 4: "delivered"}

    def __init__(self, api):
        self.api = api

    def track(self, tracking_id) -> Shipment:      # translation happens once, here
        raw = self.api(tracking_id)
        return Shipment(
            reference=raw["ref"],
            status=self.STATUS[raw["st"]],
            city=CITIES.get(raw["loc_cd"], raw["loc_cd"]),
            expected=datetime.fromtimestamp(raw["eta_ep"], tz=timezone.utc),
        )


class BlueDartAdapter:                             # a second carrier, same output type
    def __init__(self, api):
        self.api = api

    def track(self, tracking_id) -> Shipment:
        raw = self.api(tracking_id)
        return Shipment(
            reference=raw["awb"],
            status=raw["state"].lower(),
            city=raw["hub"],
            expected=datetime.fromisoformat(raw["eta"]),
        )


def speedex_api(tid):
    return {"st": 3, "loc_cd": "NGP", "eta_ep": 1755000000, "ref": tid}


def bluedart_api(tid):
    return {"state": "IN_TRANSIT", "hub": "Bengaluru", "eta": "2025-08-12T14:00:00+00:00", "awb": tid}


def shipment_page(shipment):                       # no vendor knowledge at all
    return f"Shipment {shipment.reference}: {shipment.status} at {shipment.city}"


for adapter, tid in ((SpeedexAdapter(speedex_api), "BLR9931"),
                     (BlueDartAdapter(bluedart_api), "BD44120")):
    print(shipment_page(adapter.track(tid)))
```

```
Shipment BLR9931: in_transit at Nagpur
Shipment BD44120: in_transit at Bengaluru
```

| Move | What it buys |
|---|---|
| `Shipment` dataclass | One vocabulary the whole application shares, independent of any vendor |
| Status decoding inside the adapter | The knowledge that `3` means in transit exists once |
| City code mapped at the boundary | A user sees Nagpur rather than `NGP` |
| Two adapters, one output type | A second courier costs one new class and no edits |
| Epoch and ISO both to `datetime` | Time handling is normalised before it spreads |

This is the anti-corruption layer from the architecture module, at its smallest useful size. The general rule it demonstrates: **translate at the boundary, and let your vocabulary win inside it.**

![Translation, simplification, enhancement, control, and part-whole relationships](images/03_concept_structural_relationships.png)

## The Other Four Relationships

Each structural pattern names a different relationship between parts, and matching the pattern to the relationship you actually have is most of the decision.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pattern</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Relationship</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The tell that you need it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Adapter</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Translate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Legacy courier API to domain type</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A vendor's field names appear in your code</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Facade</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Simplify</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One checkout entry point over six subsystems</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Callers must make several calls in a required order</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Decorator</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Enhance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Add retries or caching around a client</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Some callers want extra behaviour and others do not</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Proxy</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Control access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authorisation or lazy-loading wrapper</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Access must be intercepted while the interface stays identical</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Composite</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Part-whole</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Files and folders, nested categories</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Callers branch on whether a thing is a leaf or a group</td>
    </tr>
  </tbody>
</table>

**Decorator** deserves a note because it composes where inheritance multiplies. Three optional behaviours, retries, caching, and logging, require three decorators and can be stacked in any combination. As subclasses they require eight classes to cover the same combinations. The caution is that a deep stack produces a call path no stack trace explains clearly, so keep it shallow and the order deliberate.

**Facade** fails in a specific way worth recognising. If it becomes the only permitted route into a subsystem and then grows a method per caller, it has become a second copy of the subsystem's interface with worse names. A facade should simplify a common path, not enumerate every path.

## The Failure Is Usually the Missing Boundary

Across all five patterns, the mistake that costs most is not picking the wrong one. It is not having a boundary at all, which is exactly Sana's position in the first code block.

The symptom is easy to search for. Take a distinctive field name from a vendor's response, `loc_cd` or `awb` or `eta_ep`, and grep the codebase. If it appears in more than one or two files, the vendor's model has become yours, and the cost of replacing that vendor is proportional to the number of hits.

The fix is mechanical once the boundary exists, which is why building the adapter early is cheap and retrofitting it is not.

## Facade and Decorator, and What Each Costs

Adapter handles a shape mismatch. The other two structural patterns you will reach for most often solve different problems and carry different risks.

**Facade** addresses complexity rather than incompatibility. A subsystem may be perfectly well designed and still require six calls in a specific order to accomplish the common task, and a facade provides one entry point for that task. Its value is that callers stop needing to know the order.

Its failure mode is specific: a facade that grows a method per caller has become a second copy of the subsystem's interface with worse names, and now every change touches both. A facade should cover the common path and leave unusual cases to reach the subsystem directly, which means it should be **narrower** than what it fronts, not equal to it.

**Decorator** adds behaviour without modifying the thing it wraps, and its strength is composition. Retries, caching, and logging as three decorators can be combined in any order for any caller. As subclasses, covering the same combinations requires eight classes, and adding a fourth behaviour doubles that again.

Its cost is legibility. Four decorators around one object produce a call stack that no trace explains clearly, and a bug in the interaction between two of them is genuinely hard to locate. Keep the stack shallow, make the order deliberate rather than incidental, and name each wrapper for what it adds.

## Adapter or Facade?

The two are confused often enough to be worth a direct test, because the answer determines where the code belongs.

Ask what would happen if the thing behind it were replaced by a competitor. If the replacement would have a different **shape**, different field names, different types, different status codes, you need an Adapter, and it belongs at the boundary with your vocabulary on the inside. If the replacement would have a similar shape but you simply do not want callers making six calls, you need a Facade, and it belongs closer to your own code.

A second test: an Adapter usually has one method per operation you need and converts types. A Facade usually has one method per *task* and converts sequences. Sana's courier integration converts types, so it is an Adapter. A checkout entry point that runs validation, pricing, payment, and notification in order converts a sequence, so it is a Facade.

The two frequently appear together, which is fine as long as each layer has one job.

![Sana distinguishes Adapter, Facade, and Decorator by whether the mismatch is shape, sequence, or added behaviour](images/03_concept_adapter_facade_decorator.png)

## Structural Patterns Are Mostly About One Question

Stepping back from the five, the family reduces to a single recurring decision: **where does translation happen, and who is allowed to know about it?**

Adapter answers it at a vendor boundary. Facade answers it at a subsystem boundary. Proxy answers it at an access boundary. Decorator answers it at a behaviour boundary. Composite answers it at a structural boundary between a leaf and a group.

In every case the pattern exists so that knowledge stops at a line instead of spreading past it, and in every case the failure mode is the same: no line, so the knowledge spreads. If you remember one thing from this lesson, make it that Sana's problem was never choosing the wrong pattern, it was not having a boundary at all.

## Proxy and Composite, Where They Genuinely Fit

The two remaining structural patterns are narrower in application, and knowing their exact trigger prevents reaching for them by accident.

**Proxy** keeps the interface identical while intercepting access. That identity is the whole point: callers cannot tell they are talking to a proxy, which is what allows it to be inserted without changing anything. The three common uses are authorisation, checking whether this caller may perform this operation; laziness, deferring an expensive load until first use; and remoteness, making a network call look like a local one. The caution attached to the third is that hiding a network call makes its failure modes invisible, which is the leaky abstraction the microservices lesson warned about.

**Composite** applies when callers keep branching on whether a thing is a single item or a group. Folders containing files and folders, categories containing products and sub-categories, order lines containing bundles. The pattern removes the branch by giving both the same interface, so a caller computing a total treats a bundle exactly like an item. The tell is a conditional of the form "if this is a group, loop; otherwise, handle directly" appearing in more than one place.

## Your Turn

Take an integration in a system you know and write two lists side by side.

In the first, the vendor's vocabulary: its field names, status values, date format, and identifier naming. In the second, the vocabulary your domain would use if that vendor did not exist. The gap between them is exactly the translation an adapter would own.

Then measure the leak. Search for one distinctive vendor field name and count the files. That count is your migration cost, and it is usually higher than expected.

Finally, write the adapter for real, even if only as a sketch: the target type, one adapter class, and one consumer function that mentions no vendor. Then write the second adapter for a hypothetical competitor. If the second one requires changing the target type, your domain vocabulary has been shaped by the first vendor after all, and fixing that now is far cheaper than discovering it during a migration.
