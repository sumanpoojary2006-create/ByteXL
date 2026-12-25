## Introduction

Naveen's payment service supports two gateways, and the function that takes a payment is mostly not about payments.

Razorpay needs a key ID, a key secret, and a webhook secret. Stripe needs an API key and an account identifier, and returns a different object shape. So `take_payment` opens with a branch on the provider name, constructs whichever client is wanted, and only then does the one line of work it exists to do.

When a third gateway is added for a new market, the branch grows again, and the function about money grows more knowledge about vendor constructors. Worse, every test of the payment logic now needs credentials for whichever provider the branch selects.

**Definition:** `Creational patterns` separate object construction from the code that uses the resulting objects, so that knowing *how to build something* is not a responsibility of the code that merely needs one.

![Provider-specific setup code leaking out of construction and into business logic](images/02_intro_naveen_gateway_setup.png)

## The Construction Logic Inside the Business Logic

Reading the code below: the two client classes are stand-ins for real SDKs, and the part that matters is `take_payment`. Its first six lines are vendor setup, and its last line is the actual work.

```python
class RazorpayClient:
    def __init__(self, key_id, key_secret, webhook_secret):
        self.key_id = key_id

    def charge(self, paise):
        return f"razorpay charged {paise}"


class StripeClient:
    def __init__(self, api_key, account_id):
        self.api_key = api_key

    def charge(self, paise):
        return f"stripe charged {paise}"


def take_payment(order_total, provider):
    if provider == "razorpay":
        client = RazorpayClient("rzp_key", "rzp_secret", "whsec")   # setup, inside business logic
    elif provider == "stripe":
        client = StripeClient("sk_test", "acct_9931")               # a different shape entirely
    else:
        raise ValueError(f"unknown provider: {provider}")
    return client.charge(int(order_total * 100))


print(take_payment(1499.50, "razorpay"))
print(take_payment(1499.50, "stripe"))
```

```
razorpay charged 149950
stripe charged 149950
```

Three costs follow, and only the first is obvious. Adding a provider means editing a function that every existing provider runs through, which is the Open/Closed problem from Module 3. The function cannot be tested without deciding which real client to construct. And the credentials are now referenced from business logic, which is the wrong place for them to live.

## Factory: One Place Decides What Gets Built

Reading the code below: `register` builds a lookup of name to builder function, each provider registers itself, and `take_payment` no longer knows that providers exist. The final registration is the interesting part, because it adds a third gateway without editing anything above it.

```python
GATEWAYS = {}


def register(name):                                  # the factory's registry
    def wrap(builder):
        GATEWAYS[name] = builder
        return builder
    return wrap


class RazorpayClient:
    def __init__(self, key_id, key_secret):
        self.key_id = key_id

    def charge(self, paise):
        return f"razorpay charged {paise}"


class StripeClient:
    def __init__(self, api_key, account_id):
        self.api_key = api_key

    def charge(self, paise):
        return f"stripe charged {paise}"


@register("razorpay")
def _build_razorpay(cfg):
    return RazorpayClient(cfg["key_id"], cfg["key_secret"])


@register("stripe")
def _build_stripe(cfg):
    return StripeClient(cfg["api_key"], cfg["account_id"])


def make_gateway(name, cfg):
    return GATEWAYS[name](cfg)


def take_payment(order_total, gateway):              # knows nothing about any provider
    return gateway.charge(int(order_total * 100))


CONFIG = {"key_id": "rzp_key", "key_secret": "rzp_secret",
          "api_key": "sk_test", "account_id": "acct_9931"}

for name in ("razorpay", "stripe"):
    print(take_payment(1499.50, make_gateway(name, CONFIG)))


@register("payu")                                    # a third provider: nothing above changes
def _build_payu(cfg):
    class PayUClient:
        def charge(self, paise):
            return f"payu charged {paise}"
    return PayUClient()


print(take_payment(1499.50, make_gateway("payu", CONFIG)))
print("registered gateways:", sorted(GATEWAYS))
```

```
razorpay charged 149950
stripe charged 149950
payu charged 149950
registered gateways: ['payu', 'razorpay', 'stripe']
```

| Move | What it buys |
|---|---|
| `GATEWAYS` registry | The dispatch is data, so adding a provider is adding an entry rather than editing a branch |
| Builder functions per provider | Each provider's construction knowledge lives with that provider and nowhere else |
| `take_payment(total, gateway)` | The business logic is testable with any object that has `charge` |
| Config passed in | Credentials stop being referenced from business logic |

Note what did **not** happen: no abstract base class, no `IPaymentGateway` interface, no class hierarchy. The gateways are interchangeable because they each answer to `charge`, which is the duck typing point from the Interface lesson in Module 3.

![Selection, assembly, cloning, and restriction as four construction strategies](images/02_concept_creational_strategies.png)

## The Other Three, and When Each Applies

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pattern</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Best fit</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Main caution</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Factory</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Choosing among related implementations at runtime</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Becomes a large conditional unless the dispatch is data</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Builder</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Constructing an object with many optional settings that must end up valid</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adds types; a constructor is clearer for three fields</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Prototype</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Creation by cloning an already-configured instance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Shallow versus deep copy semantics surprise people</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Singleton</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Exactly one instance must exist process-wide</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hidden global state; see below</td>
    </tr>
  </tbody>
</table>

**Builder** earns its place when an object has many optional fields and some combinations are invalid. The value is not the fluent syntax, it is that the object cannot exist half-configured, because the build step validates before returning. If your object has three fields and no invalid combinations, a constructor with keyword arguments does the same job with less machinery.

**Prototype** is worth reaching for when configuration is expensive and repeated, such as a parsed template or a compiled rule set. The caution is real: a shallow copy shares nested structures, so mutating the clone mutates the original.

## Singleton Is Usually the Wrong Answer to the Right Question

Singleton deserves its own treatment because it is chosen for the wrong reason more often than any other pattern: not because exactly one instance must exist, but because global access is convenient.

Reading the code below: the class enforces a single instance correctly. The problem appears in the last three lines, where two independent tests interact through state neither of them declared.

```python
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.values = {}
        return cls._instance


def test_sandbox_mode():
    Config().values["mode"] = "sandbox"
    return Config().values["mode"]


def test_default_mode():
    return Config().values.get("mode", "live")


print("default test alone: ", test_default_mode())
print("sandbox test:       ", test_sandbox_mode())
print("default test again: ", test_default_mode())
```

```
default test alone:  live
sandbox test:        sandbox
default test again:  sandbox
```

The same function returns `live` and then `sandbox` depending on what ran before it. That is the defining symptom of hidden global state, and it produces the class of bug where a test suite passes locally, fails in continuous integration, and passes again when run in isolation.

The question Singleton is usually answering is "how do I get one shared instance everywhere", and the better answer is to construct it once at startup and pass it in, which is the dependency injection move from Module 3. That gives you one instance, no global reachability, and tests that can supply their own.

Genuine Singleton use exists, for a connection pool or a hardware handle, and it is rarer than its popularity suggests.

## Where Construction Belongs

Creational patterns push a question upward: if the business logic does not construct its collaborators, who does?

The answer is a **composition root**, a single place near the program's entry point where the object graph is assembled and wired. In a web application it runs at startup; in a script it is the top of `main`. Everything below it receives what it needs rather than building it.

This is why the registry version reads the way it does. `take_payment` accepts a gateway, `make_gateway` knows how to build one, and only the startup code decides which. Three responsibilities, three places, and the one that changes most often, which provider we use, is isolated in configuration.

The failure this avoids is subtle and common. When construction is scattered, the same collaborator gets built differently in different places: one call site passes a timeout and another does not, one uses the sandbox credentials because it was written during testing. Centralising construction makes those inconsistencies impossible rather than merely unlikely.

A practical marker: if you can answer "which gateway is this environment using?" by reading one file, construction is centralised. If the answer requires searching for constructor calls, it is not.

## Testability Is the Early Warning

Long before a provider change forces the issue, construction problems announce themselves in tests, which is why testability is the most reliable early signal in this whole area.

The first version cannot be tested without deciding which real client to construct, so a test of the payment arithmetic drags in credentials, network access, and a third party's sandbox availability. The usual response is an elaborate patching trick that reaches into the module and replaces the class, which works and couples the test to the implementation's internals.

The second version needs no such trick. Any object with a `charge` method serves, including a three-line fake that records what it was asked to do. The arithmetic is tested in milliseconds with no credentials anywhere.

The general rule from Module 3 applies exactly: **code that constructs its own collaborators is code you cannot isolate.** When a test requires setting up something unrelated to what it is checking, the design is reporting a construction problem, and it is reporting it months before a business change makes it expensive.

## A Note on Naming

Creational code is unusually prone to names that describe machinery rather than purpose, and the names outlive the code.

`GatewayFactoryProvider` tells a reader that a factory exists, which they can see. `make_gateway` tells them what they get. Prefer the second, and prefer naming the thing produced over the mechanism producing it.

The same applies to the registry entries. `"razorpay"` as a key is better than `"provider_1"`, because the key appears in configuration files, log lines, and error messages, where a reader has no code to consult. A creational layer's names leak further than most, so they are worth ten seconds of thought.

## Your Turn

Find a place in your own code where a class or function constructs a third-party client inside a method that does something else, which is Naveen's problem in miniature.

Write down what the caller genuinely needs to decide and what it should not have to know. Then move construction outward and count how many call sites had to change. That number is the coupling you just removed.

Then build the registry version. Convert the dispatch from a conditional into a dictionary, and prove it worked by adding a third implementation without editing any existing line. If you cannot add one without editing, the dispatch is still logic rather than data.

Finally, search your codebase for a Singleton, or a module-level object used like one, and ask the honest question: does exactly one need to exist, or was it convenient to reach from anywhere? If the second, run your tests in a different order and see whether anything changes. The failures you find were always there, waiting for a scheduler to reorder something.
