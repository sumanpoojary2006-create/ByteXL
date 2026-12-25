## Introduction

Reema's application passes every functional test. Users can register, sign in, upload documents, share them, and download them, and each of those paths is covered by an automated test that runs on every commit.

None of those tests describes what happens when the application is used in a way nobody intended: an identifier changed in a URL, a field sent that the form never offers, a value the interface would never produce, a request replayed a thousand times.

Functional tests confirm the application does what it should when used as designed. They say nothing about what it does when used as it was not, and that gap is where essentially every security incident lives.

**Definition:** The `OWASP Top 10` is an awareness list of the most significant categories of web application security risk, used to guide design, review, and testing. It is a starting point rather than a complete checklist.

![Untrusted input arriving through APIs, browsers, and integrations](images/02_intro_reema_untrusted_input.png)

## Broken Access Control Leads for a Reason

The category that sits at the top is the same one the previous lesson identified, and it deserves the space because it is both the most common and the least detectable by tooling.

The distinction it rests on is worth stating precisely. **Authentication** asks who you are. **Authorisation** asks whether you may perform this specific action on this specific object.

Code that verifies a user is signed in and then fetches whatever identifier the request names has answered only the first question. Every signed-in user can then read every object, and no scanner will find it, because determining which customer owns which order requires knowing your business.

The fix is structural rather than vigilant. Enforce ownership **where the data is fetched**, using the requesting identity, so that the unsafe query cannot be written. A repository method requiring a caller identity and filtering by ownership makes the mistake impossible; a convention that developers should remember to check makes it inevitable, because conventions hold until someone is in a hurry.

## From Risk Category to Design Control

The list is only useful if each entry converts into something structural. A control applied where somebody remembered is not a control.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Risk area</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Design control</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How you verify it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Broken access control</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Ownership enforced at the data access layer, deny by default</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A test where user A requests user B's object and is refused</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Injection</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Parameterised queries by construction; no string concatenation available</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adversarial input tests in the pipeline</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cryptographic failures</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Managed key service, approved algorithms, TLS everywhere</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Configuration scan; no keys in source</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Insecure design</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Threat model per feature; abuse cases in requirements</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The model exists and names an owner per threat</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security misconfiguration</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hardened defaults in templates and base images</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Policy-as-code evaluated at deployment</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Vulnerable components</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dependency inventory with an update policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Automated scan with an owner for findings</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authentication failures</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One central component; MFA; rate limiting</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attempted credential stuffing is throttled and logged</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Logging and monitoring failures</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Structured audit trail of security-relevant events</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A detection exercise that someone actually responds to</td>
    </tr>
  </tbody>
</table>

The right-hand column is the part that distinguishes a security programme from a security document. Every control needs a test that would fail if the control were removed, and most of these tests are cheap to write once and run forever.

![Each risk category paired with a design control and a way to verify it](images/02_concept_risk_controls.png)

## Make the Safe Path the Only Convenient Path

The pattern connecting the strongest controls above is that they remove the possibility of the mistake rather than warning against it.

One data access mechanism that is parameterised by construction. One authentication component rather than each service implementing its own. One place secrets are read from. One template that new services start from, already hardened.

This is the paved road idea applied to security, and its advantage over training and review is that it works on the developer who has not read the guidelines, at 6 p.m., under deadline pressure. Security that depends on everyone being careful is security that degrades in exactly the conditions where it matters.

## Errors, and What They Give Away

A small detail with disproportionate consequence: error messages should be helpful to legitimate users and uninformative about internals.

A login that distinguishes "no such account" from "wrong password" hands an attacker a way to enumerate which accounts exist, which is the first step of a credential attack. A stack trace returned to a client describes the framework, the file layout, and sometimes the query. A validation error that echoes back the raw input can become a delivery mechanism for an injected script.

The pattern that solves all three: return a correlation identifier to the user, log the detail server-side, and give the same generic response for both failure cases where distinguishing them would leak information.

## The List Is a Floor, Not a Ceiling

Two cautions about using the Top 10 well.

It describes **categories**, not vulnerabilities, so "we covered the Top 10" is not a statement about your application. Broken access control in your system means specific endpoints with specific ownership rules, and the work is enumerating those rather than acknowledging the category.

And it is deliberately incomplete. It reflects what is commonly found across many applications, which is not the same as what matters most in yours. A system handling payments has concerns the list does not rank highly, and the threat model from the previous lesson is what surfaces them.

Treat it as a floor that catches the common cases, and treat your own threat model as the thing that finds the ones specific to what you built.

## Secrets Are the Failure That Keeps Recurring

One category deserves its own treatment because it accounts for a large share of real breaches and is entirely preventable.

A secret committed to a repository is compromised from the moment it lands, because it exists in the history even after removal, and the history is on every clone and every build agent. Rotation, not deletion, is the response, and the rotation must assume the secret was used.

The structural fix is that applications should not hold long-lived secrets at all. Platform-issued short-lived credentials are minted on demand, expire in minutes, and never exist in a file. Where a static secret is unavoidable, it belongs in a managed secret store with access logging, not in configuration checked into source.

The detection is cheap and worth automating regardless: a secret scanner in the editor and at the pull request catches the mistake before it enters history, which is the difference between a keystroke and an afternoon of rotation.

## Dependencies Are Most of Your Attack Surface

Modern applications are mostly other people's code, and that code is a delivery route into your system.

Three practices keep it manageable. Maintain an **inventory** of what you actually ship, generated at build time, so that when a widely used library is found vulnerable you can answer which services contain it in minutes rather than days. Apply **reachability** thinking from Module 6's indexing discipline: a critical vulnerability in a function your code never calls is real exposure that is not, and treating those as equally urgent guarantees the genuinely urgent one waits.

And **verify what you deploy is what you built**, through signing, because an attacker who can write to your artefact repository can substitute a modified image that passes every source-code check.

## Testing for What Scanners Cannot See

Automated tools find known classes of flaw in known shapes, and the findings that end up in incident reports are usually business-logic flaws.

Three techniques close that gap and belong in the pipeline rather than in an annual exercise. An **authorisation matrix test** enumerates roles against resources and asserts both what each may do and what each may not, where the negative assertions catch the regressions. **Abuse-case tests** encode the adversarial stories from the threat model: applying a discount twice, refunding more than was paid, advancing an order without payment. And **fuzzing** feeds malformed and boundary input to APIs to find handling that assumes well-formed data.

To these add a periodic manual review of the highest-risk paths, since a human reading the authorisation logic for a payment flow notices things no tool encodes.

## Your Turn

Pick one endpoint that returns an object belonging to a user, and write two tests: the owner can fetch it, and a different authenticated user is refused.

Run the second one. If it passes when it should fail, you have found broken access control in your own application, which is the most common serious web vulnerability and takes ten minutes to check.

Then audit how database queries are built across the project. Search for string concatenation or formatting near a query. If any path allows it, the convention is the only thing standing between you and injection, and the design fix is to make the unsafe construction unavailable rather than discouraged.

Finally, take one error message from a failure path and read it as an attacker would. What does it tell them about your stack, your data, or which accounts exist? Rewrite it to be useful to a user and uninformative to everyone else, and note how many other messages in the system need the same treatment. The next lesson turns from deliberate attack to ordinary failure, which is far more frequent and equally capable of taking a system down.
