## Introduction

Karthik's company sends one-time passwords through an SMS provider called FastSMS. On a Tuesday the provider raises its per-message price by sixty percent, and the finance head asks how long it would take to move to a cheaper competitor.

Karthik searches the codebase for `FastSmsGateway` and finds thirty-one references across nine files. Signup uses it. Password reset uses it. The delivery-partner app uses it. Two background jobs use it. Every one of them constructs the gateway itself and calls a method named `push_text`, and reads a dictionary with a key named `status` and a key named `ref`, because that is the shape FastSMS returns.

The competitor's library has a method called `send_message` and returns an object, not a dictionary. So the migration is not a configuration change. It is thirty-one edits, in nine files, each of which must be tested, several of which sit in code paths that only run during a password reset at 3 a.m.

Nobody made a bad decision here. Each of the thirty-one call sites did the simplest thing available at the time. What was missing was a single sentence, written once, saying what the rest of the system is allowed to know about sending a message. That sentence has a name.

**Definition:** An `interface` is the contract a component offers to its callers, the operations available, what they promise, and what they may fail with, while the `implementation` is the hidden machinery that fulfils that contract. Code should depend on the first and never on the second.

![Karthik introduces one stable message contract after a provider price increase exposes thirty-one concrete dependencies](images/04_intro_karthik_provider_lockin.png)

## The Contract and the Machine

Every component has two faces. The interface is the face turned outward: what you can ask it to do. The implementation is the face turned inward: how it does it.

A wall socket is the standard analogy and it is a good one, provided you take it further than usual. The interface is the shape of the socket and the promise of 230 volts. The implementation is a coal plant, a solar farm, or a diesel generator in the basement. You can change the implementation entirely, and no appliance in the building needs modification, because no appliance was ever allowed to know.

Now notice the part of the analogy people skip. The socket's contract is not only its shape. It includes the voltage, the frequency, what happens during a surge, and how much current you may draw before something trips. An appliance designed against the shape alone, ignoring the rest, would fit the socket and still burn out. **An interface is a behavioural contract, not merely a list of method names**, and most integration failures come from honouring the names while violating the behaviour.

Karthik's problem is that his thirty-one call sites are plugged into an implementation, not a socket. They know the vendor's method name, response shape, and dictionary keys.

![Callers depend on a send-message interface while FastSMS and a cheaper provider remain interchangeable implementations](images/04_concept_interface_contract.png)

## Depending on a Vendor by Name

Reading the code below: two things leak. The function constructs `FastSmsGateway` itself, so the choice of provider is frozen inside a function about OTPs. And it inspects `result["status"]`, a shape that belongs to one vendor's API and to nothing else.

```python
class FastSmsGateway:
    def push_text(self, mobile, body):
        print(f"[fastsms] {mobile}: {body}")
        return {"status": "OK", "ref": "FS-4471"}

def send_otp(mobile, code):
    gateway = FastSmsGateway()                  # the vendor choice is frozen here
    result = gateway.push_text(mobile, f"Your OTP is {code}. Valid for 5 minutes.")
    if result["status"] != "OK":                # a FastSMS-specific response shape
        raise RuntimeError("could not send OTP")
    return result["ref"]

print("Sent, reference:", send_otp("98XXXXXX21", 481902))
```

```
[fastsms] 98XXXXXX21: Your OTP is 481902. Valid for 5 minutes.
Sent, reference: FS-4471
```

Two costs follow immediately, and the second is the one that hurts daily rather than once. Swapping providers means editing every caller, which is the migration Karthik is facing. And this function cannot be tested without sending a real SMS, or without an elaborate patching trick, because the dependency is created inside rather than handed in. Code that constructs its own collaborators is code you cannot isolate.

## Naming the Contract, Then Honouring It

Reading the code below: `MessageSender` is the contract and contains no logic at all, only a signature and a docstring stating the promise. Three classes satisfy it. `send_otp` now accepts a sender rather than building one, which is the single change that unlocks everything else.

```python
from typing import Protocol

class MessageSender(Protocol):                       # the contract, no machinery
    def send(self, mobile: str, body: str) -> str:
        """Deliver body to mobile. Return a provider reference.
        Raise DeliveryFailed if the message was not accepted."""

class DeliveryFailed(Exception):
    pass

class FastSmsSender:                                 # implementation one
    def send(self, mobile, body):
        print(f"[fastsms] {mobile}: {body}")
        return "FS-4471"

class TelcoDirectSender:                             # implementation two, the cheaper vendor
    def send(self, mobile, body):
        print(f"[telco] {mobile}: {body}")
        return "TD-90012"

class RecordingSender:                               # implementation three, for tests
    def __init__(self):
        self.sent = []

    def send(self, mobile, body):
        self.sent.append((mobile, body))
        return "TEST-1"

def send_otp(sender: MessageSender, mobile: str, code: int) -> str:
    return sender.send(mobile, f"Your OTP is {code}. Valid for 5 minutes.")

print("Sent, reference:", send_otp(FastSmsSender(), "98XXXXXX21", 481902))
print("Sent, reference:", send_otp(TelcoDirectSender(), "98XXXXXX21", 481902))

recorder = RecordingSender()
send_otp(recorder, "98XXXXXX21", 481902)
print("Recorded:", recorder.sent)
assert "481902" in recorder.sent[0][1]
print("Test passed without touching any network")
```

```
[fastsms] 98XXXXXX21: Your OTP is 481902. Valid for 5 minutes.
Sent, reference: FS-4471
[telco] 98XXXXXX21: Your OTP is 481902. Valid for 5 minutes.
Sent, reference: TD-90012
Recorded: [('98XXXXXX21', 'Your OTP is 481902. Valid for 5 minutes.')]
Test passed without touching any network
```

| Element | Why it is there |
|---|---|
| `MessageSender` Protocol | States the contract once so callers can be written against a promise, not a product |
| The docstring naming `DeliveryFailed` | Errors are part of the contract; without this, every caller invents its own failure handling |
| `send_otp(sender, ...)` | The dependency arrives from outside, which is what makes substitution possible at all |
| `RecordingSender` | The same contract, implemented for tests, which is how the OTP logic becomes testable in milliseconds |
| Vendor names appearing only at the bottom | Thirty-one call sites become one wiring line |

Karthik's sixty-percent price rise is now a one-line change in whichever startup file constructs the sender. That is the whole return on writing five lines of contract.

## The Contract Is Wider Than the Signature

The most expensive mistakes in this area are made by people who got the syntax right. Two implementations can share a method name and still not be substitutable, because a contract silently includes more than its signature.

- **Behaviour.** Does `send` deliver immediately or queue for later? If one vendor is synchronous and the other returns before delivery, a caller that shows "OTP sent" is telling the truth in one case and guessing in the other.
- **Errors.** Which exceptions may escape? A caller that handles `DeliveryFailed` will not survive an implementation that raises a vendor's own `HttpError`. Wrapping foreign errors at the boundary is part of implementing the contract, not an optional courtesy.
- **Performance envelope.** If one implementation returns in 40 milliseconds and another takes 8 seconds, code that calls it inside a web request is correct in one case and broken in the other.
- **Idempotency.** If a caller retries after a timeout, does the user receive one message or two? This is the difference between an annoyed user and a duplicate payment, depending on what the interface represents.
- **Ordering and concurrency.** May two threads call it at once? Is the order of two sends preserved?

Write these into the docstring or the specification, and treat a violation as a defect in the implementation. An interface whose promises are undocumented is a contract signed with a blank page, and the substitution that "should have just worked" is the ordinary way production incidents begin.

## Python's Three Ways to Say It

Python offers a spectrum, and choosing sensibly is worth a paragraph.

**Duck typing** is the default: no declaration at all, just pass anything with a `send` method. It is flexible and costs nothing, and its weakness is that the contract exists only in people's heads, which is where Karthik's original problem started.

**`typing.Protocol`**, used above, is structural: any class with a matching `send` satisfies it, with no inheritance required, and type checkers verify it. This suits most application code, and it is particularly good for third-party classes you cannot modify.

**Abstract base classes** with `abc.ABC` and `@abstractmethod` are nominal: an implementation must explicitly inherit, and Python refuses to instantiate a subclass that forgot a method. The extra rigidity buys an early, loud failure and a place to put shared default behaviour, which suits a stable contract with several in-house implementations.

The distinction that matters is not which one you pick but that you pick something and write the promise down. A Protocol with a real docstring beats an ABC with none.

## When Not To Do This

Interfaces have a price, and pretending otherwise produces the other failure mode, a codebase where every class has an `IWhatever` beside it and following any call takes four jumps.

The honest guidance is that an interface earns its keep when at least one of these is true: there is a genuine second implementation, or one is clearly coming; the dependency is external and outside your control, such as a payment gateway, an SMS vendor, or cloud storage; or the real thing is slow, costly, or unsafe to use in tests. Karthik's SMS gateway satisfies all three.

An interface with exactly one implementation, no prospect of a second, and no testing problem is usually **speculative generality**, a code smell in its own right. The instinct that produces it is good and the timing is wrong. The alternative discipline is to keep concrete code well factored so that extracting an interface later is a mechanical, fifteen-minute change, which it is when the calls are already in one place, and is not when they are in thirty-one.

## Interface and Implementation at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Interface</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Implementation</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What it states</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What can be asked, and what is promised</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How the promise is kept</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who may depend on it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Everyone</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Only the wiring that constructs it</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How often it should change</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rarely; a change breaks every caller</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Freely; that is the point</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Includes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Signatures, errors, behaviour, timing guarantees</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Vendor libraries, retries, credentials, parsing</td>
    </tr>
  </tbody>
</table>

## Your Turn

Search your own code for the name of an external service, a database driver, a cloud SDK, a payment library, an email package, and count the files that mention it. That number is your migration cost, in files, and it is worth knowing before someone asks.

Now write the contract you wish those files had depended on. Keep it to the smallest set of operations they actually use, which is usually two or three even when the vendor library offers forty. Then write the docstring properly: what each operation returns, which exception it raises on failure, whether it is safe to retry, and whether it blocks. Getting that docstring right is the real exercise; the class declaration is five minutes.

Finally, write a second implementation that touches no network, records what it was asked to do, and returns plausible values. Point one of your tests at it and watch a test that used to need credentials run instantly. That fake is not a testing trick; it is proof that the abstraction is honest, because an interface you cannot implement twice was never an interface. The next lesson takes on the principle most likely to be misapplied in exactly this area: the temptation to remove every repetition you can see.
