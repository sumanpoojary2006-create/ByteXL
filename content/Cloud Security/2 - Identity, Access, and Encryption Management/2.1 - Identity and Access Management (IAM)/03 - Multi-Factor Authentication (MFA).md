## Introduction

At 1:40 in the morning, Harsha's phone buzzes with a notification from her company's login app. Approve sign-in? She is asleep and ignores it.

At 1:43 it buzzes again. And at 1:47, 1:52, 1:58, 2:04. By ten past two she has eleven notifications, her phone has woken her family, and she has to be up at six.

At 2:14 she taps approve, because it makes the buzzing stop and she assumes some background service of hers is stuck in a retry loop.

The attacker who had bought her password from a credential dump three weeks earlier now has a valid session on the company's cloud console. Nothing was broken. The password was correct, the second factor was correct, the login was clean, and the audit log records a normal successful authentication by Harsha at 2:14 am.

This attack has a name, `MFA fatigue`, and it is worth opening a lesson on multi-factor authentication with it, because it makes an uncomfortable point immediately: **multi-factor authentication** is not one thing with one strength. The choice of second factor decides whether you have blocked the attacker or merely inconvenienced them.

**Definition:** `Multi-factor authentication` requires a principal to present evidence from two or more independent categories before access is granted. The categories are something you know, something you have, and something you are. Two pieces of evidence from the same category, such as a password and a security question, are not multi-factor.

![Harsha compares MFA fatigue from repeated push prompts with a phishing-resistant security key](images/03_intro_harsha_mfa_fatigue.png)

## The Three Categories

The definition depends entirely on the word independent, so the categories are worth taking seriously rather than memorising.

**Something you know.** A password, a PIN, the answer to a security question. Its weakness is that knowledge can be copied without the owner losing it, and copied silently. An attacker who learns your password does not deprive you of it, so nothing signals the theft.

**Something you have.** A phone, a hardware security key, a smart card, a certificate on a specific device. Its strength is that possession is exclusive: if the attacker has it, in principle you do not. Its weakness is that the link between the physical object and the login is often indirect, and it is that indirection that attackers exploit.

**Something you are.** A fingerprint, a face, a voice. Its strength is convenience and difficulty of transfer. Its weaknesses are permanent and worth stating clearly, because beginners tend to treat biometrics as the strongest factor. A biometric cannot be changed after a compromise, since you cannot be issued new fingerprints. It is also better understood as a way to unlock a device that holds a credential than as a credential transmitted to a remote service, and that is exactly how well-designed systems use it.

The reason two factors help is that the two categories usually require different attacks from different places. Stealing a password is remote, silent, and scalable. Stealing a phone is local, physical, and noticed. An attacker who is good at one is rarely positioned for the other.

That is the theory, and the rest of this lesson is about how attackers collapse the distance between the two.

![MFA factor categories and common second factors are ranked by resistance to phishing](images/03_concept_mfa_factor_strength.png)

## Not All Second Factors Are Equal

The single most useful table in this unit ranks the common second factors by how they fail.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Second factor</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How an attacker defeats it</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Resists real-time phishing?</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SMS one-time code</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SIM swap, network interception, or simply asking for it on a fake page</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authenticator app code</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">User types the code into a fake page, attacker relays it within 30 seconds</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Simple approve or deny push</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fatigue, as in Harsha's night</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Push with number matching</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Harder; user must read a number from the real screen</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Partly</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hardware security key or passkey</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Physical theft of the key plus the device unlock</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
    </tr>
  </tbody>
</table>

The final column is the one that separates a control from a ritual, and it deserves explaining properly.

## Why the Last Row Is Different

Consider how a modern phishing attack works, because it is not the clumsy thing most people imagine.

The victim receives a link to a page that looks exactly like the real login, because the attacker's server is fetching the real page and passing it through. The victim types the password, which the attacker relays instantly to the genuine service. The genuine service asks for a second factor. The attacker relays that prompt to the victim, who supplies a code from an authenticator app, which the attacker relays back within the thirty seconds it stays valid.

The real service now issues a session token, and the attacker keeps it. The victim sees a successful login and suspects nothing. This is called an `adversary-in-the-middle` attack, and it defeats every second factor in which the user copies something from one place to another, because copying is exactly the action being relayed.

A hardware security key or passkey breaks this, and the mechanism is worth understanding rather than trusting. During registration, the key generates a keypair bound to the site's actual domain. At login, the browser gives the key the domain of the page that is really being visited, and the key signs a challenge only if that domain matches the one the credential was created for. The attacker's page is on a different domain, so the key produces nothing, and there is no code for the user to helpfully type into the wrong box.

Notice the shape of that defence: it does not depend on the user detecting the deception. Every other row in the table ultimately does. This is why security teams describe hardware keys as `phishing-resistant` rather than merely stronger, and why organisations that face targeted attacks move their administrators to them first.

## The Other Ways MFA Gets Defeated

Four more failure modes appear constantly in real incidents, and each has a corresponding fix.

**SIM swap.** The attacker persuades a mobile operator to move the victim's number to a new SIM, usually with some social engineering and a little personal information. Every SMS code then arrives on the attacker's phone. This has been used in high-value account takeovers repeatedly, and it is the main reason SMS is now regarded as the weakest acceptable second factor rather than a good one. It is still enormously better than no second factor at all, and that nuance matters when you are advising an organisation that cannot deploy hardware keys to eighty thousand people next week.

**Fatigue and social engineering combined.** Harsha's attacker sent eleven prompts. A more sophisticated one sends two prompts and then calls, claiming to be from the IT help desk, apologising for the noise and asking her to approve the next one to complete a maintenance task. The fix is number matching, which requires the user to read a number displayed by the thing initiating the login, plus context in the prompt showing location and application, plus rate limiting so eleven prompts is not possible.

**Recovery paths.** An organisation deploys excellent hardware keys and leaves a help desk that will reset MFA for anyone who calls and knows an employee number and a date of birth. The attacker never touches the strong factor; they attack the process for replacing it. Recovery is not a footnote to an MFA project, it is part of the design, and it should require identity verification at least as strong as the factor being replaced.

**Legacy protocols and exceptions.** MFA is enforced on the modern login flow and an old mail protocol, an API path, or a service account exception bypasses it entirely. Attackers look for exactly this, because a single unprotected door makes the other ninety-nine irrelevant. The audit question is not "is MFA enabled" but "through which paths can this identity authenticate, and which of them ask for a second factor".

## Where MFA Must Be Non-Negotiable

Enforcing MFA everywhere for everyone is the ideal and rarely the starting point. When an organisation must sequence the work, this order reflects real risk.

1. **The root or global administrator account.** The one account that can undo everything else, at every provider. It should carry a hardware key, be used almost never, and its recovery details should be held under the same care as a legal seal.
2. **Anyone who can change identity or permissions.** Administrators of the identity system itself, because whoever controls identity controls everything downstream.
3. **Anyone who can reach production or customer data.** Engineers, support staff with wide read access, database administrators.
4. **Every remaining human account.** Ordinary employees, contractors, and interns, because attackers do not start at the top; they start wherever they can, then escalate.
5. **Every external and vendor account.** These are frequently forgotten and frequently the entry point.

Workloads are deliberately absent from that list, and it is worth saying why. A running application cannot tap a phone. The equivalent control for a workload is not a second factor but the short-lived platform identity from the previous lesson, bound to the context in which the workload runs. Asking "how do we do MFA for our batch job" usually means the job is holding a credential it should not have.

## Making It Bearable: Conditional Access

The honest objection to strong authentication is friction, and friction has a security cost of its own, because people route around it.

`Conditional access`, also called risk-based authentication, resolves most of this. Instead of a fixed rule, the system evaluates signals at each login: is this a managed device, a familiar network, a normal location, a normal time, an unusual sequence of actions? A low-risk sign-in from a corporate laptop on a known network proceeds without a prompt. A sign-in to the same account from an unfamiliar country, on an unmanaged device, at an unusual hour, demands a strong factor or is refused outright.

The effect is that most legitimate logins become easier while the unusual ones become harder, which is the opposite of a blanket policy that annoys everybody equally and is therefore eventually weakened. Attempting a sensitive action, such as changing a permission or exporting data, can also re-trigger verification even mid-session, which is a direct answer to the stolen session token problem from the previous lesson.

There is one control that must never be conditional, and it is the break-glass account: a single, tightly held emergency identity, excluded from conditional access policies precisely so that a misconfigured policy cannot lock the entire organisation out of its own cloud. Its credentials live in a safe, its use raises an immediate alert, and it is tested twice a year. Every mature cloud environment has one, and every organisation that does not have one eventually wishes it did.

## Your Turn

List the five accounts of yours that would cause the most damage if taken over. Be honest about the ordering: for most people the top entry is the email account that can reset all the others, which is itself an insight worth having.

For each account, write down which second factor is currently enabled, and locate it in the table from this lesson. Then write down the account's recovery path: what happens if you lose your phone tomorrow, and what would someone need to know or possess to trigger that same recovery on your behalf.

Compare the strength of the factor against the strength of the recovery path. If your recovery path is weaker, and for most accounts it will be, you have found the actual way your account will be taken over, and no upgrade to the second factor will change it.

Finally, describe in three sentences how you would have to be attacked for your strongest account to fall, given what you now know about adversary-in-the-middle attacks. If your description involves you noticing something suspicious, rewrite it assuming you notice nothing, because that assumption is what separates a design that works from one that depends on a good day.
