## Introduction

An analyst receives an alert at 11 p.m.: unusual sign-in activity for a finance user. Answering whether it matters takes her ninety minutes and five consoles.

The identity provider shows the sign-in and its location. The endpoint tool, in a different console with a different login, shows whether the laptop was online. The cloud console shows what the account did afterwards, but only for one of the two clouds. The network tool shows outbound connections, keyed by IP address, which she must map to a workload by hand. The ticketing system holds the note explaining that this user travels, which she finds last.

The activity turns out to be legitimate. The cost was ninety minutes, at night, and the same investigation will be repeated by someone else next week because nothing was recorded in a form that carries forward.

**Definition:** A `security information and event management` platform centralises security telemetry from many sources for search, correlation, detection, alerting, investigation, and reporting, so that a question about one identity can be answered in one place.

![A night-shift analyst spends ninety minutes across five consoles resolving one legitimate finance-user sign-in](./images/03_intro_five_console_investigation.png)

## What a SIEM Actually Does

The value is not storage; it is the pipeline that turns disparate records into answerable questions.

**Collection** brings sources together. **Normalisation** maps different vendors' fields into a common schema so that a query for an actor works across all of them. **Enrichment** adds context the raw event lacks: that this IP belongs to the corporate VPN, that this account belongs to a finance director, that this host is a production database classified Restricted. **Correlation** relates events across sources and time to form a detection. **Case management** preserves the investigation so the next analyst inherits the reasoning rather than repeating it.

Enrichment is the step most often underinvested in and the one that would have saved the analyst most of her ninety minutes. An alert saying *unusual sign-in for a finance director, from a country with no prior activity for this account, followed by four permission changes on a Restricted database* requires no pivoting. The raw events contained all of that; nothing had joined them to the context that made them meaningful.

## Ingest for Use Cases, Not for Completeness

The most common way to fail at SIEM is to buy one, connect every available source, and discover that the bill is enormous, the noise is unmanageable, and no detection has been written.

The discipline is to work from use cases. A use case names a threat, the data required to detect it, the detection logic, the expected volume, and the response. Sources are onboarded because a use case needs them.

A reasonable starting set for a cloud environment, in order:

1. Impossible travel or sign-in from an unusual location for a privileged account.
2. Disabling or modification of logging, from the previous lessons.
3. Creation of a persistent credential such as a long-lived access key, especially by a session that arrived through federation.
4. Permission escalation: a principal granting itself or another principal broader access.
5. Large-volume reads of a store classified as sensitive.
6. Public exposure of a resource that was previously private.

Six detections that fire rarely and mean something beat two hundred that nobody reads. This is the alerting principle from operations applied to security: **an alert nobody investigates is worse than no alert, because it trains people to ignore the channel.**

![A SIEM collects selected sources, normalizes and enriches them, correlates behavior, prioritizes risk, and preserves investigation reasoning](./images/03_concept_siem_value_pipeline.png)

## Tuning Is the Work, and It Never Finishes

A new detection is a hypothesis, and it is usually wrong in its first form.

The routine is to run it in a non-alerting mode against historical data, examine what it would have fired on, and adjust. Then run it live but routed to a review queue rather than to a pager. Only when its precision is acceptable does it get to wake someone.

Two metrics govern this. **Precision**, the proportion of alerts that turn out to be real, determines whether analysts trust the system. **Recall**, the proportion of real events that produce an alert, determines whether it protects you. They trade against each other, and the honest position is that you tune precision to what your team can actually process and accept the recall that results, then close the gap by adding context rather than by loosening thresholds.

Every detection also needs an owner, a documented response, and a test. A detection with no documented response produces an alert at 11 p.m. that the analyst does not know what to do with, which is the second half of the opening problem.

## Health Monitoring Is a Security Control

A SIEM that has silently stopped receiving a source is worse than no SIEM, because the absence of alerts is read as safety.

Source freshness monitoring, an alert when a source that normally reports every few minutes has been quiet for an hour, is one of the highest-value rules in the platform. It catches agent failures, credential expiry, quota exhaustion, and deliberate tampering, and it is routinely omitted because it does not detect an attacker directly.

## Cost, and the Architectures That Manage It

SIEM pricing usually scales with ingested volume, which puts security in tension with finance and frequently ends with sources being dropped.

Three techniques help. **Filter at the source**, dropping events with no security use before they are billed, such as routine health checks. **Tier the storage**, keeping recent data hot and searchable and older data in cheap archives that can be rehydrated for an investigation. **Summarise high-volume sources**, keeping aggregates for flow logs while retaining raw records only for a shorter window.

The decision to make explicitly is which sources are worth full retention. Identity and control-plane events are low volume and high value and should be kept long. Verbose application logs are the opposite. Making that judgement deliberately is better than discovering it when a budget review makes it for you.

## Native, Commercial, or Data Lake

Three architectures dominate, and the choice determines cost structure and staffing more than capability.

**Cloud-native security services**, such as the providers' own security hubs and detection services, are cheapest to start, require no infrastructure, and understand their own platform's events natively. They are weakest at cross-provider correlation and at ingesting non-cloud sources such as endpoints and on-premises systems.

**Commercial SIEM platforms** offer mature detection content, case management, and broad source support out of the box, and price on ingested volume or compute. They suit organisations that need coverage across cloud, endpoint, and corporate systems and do not want to build.

**Data lake architectures** store security telemetry in cheap object storage in an open format and run detection as scheduled queries. They are dramatically cheaper at high volume and require engineering capability to build and maintain, and increasingly this is a hybrid: a lake for retention and hunting, with a narrower stream feeding a detection platform.

The honest guidance for a team without dedicated detection engineers is to start native, add sources that native cannot see, and move to a lake only when volume economics force it. Buying a large commercial platform before having written any detections reliably produces an expensive log archive.

## The Analyst Experience Decides Whether Any of This Works

A point that budgets rarely capture: the constraint in security operations is almost never storage or licensing, it is analyst attention.

Three design choices protect it. **Alerts must arrive with context attached**, so that the first thirty seconds answer who, what, and how bad. **Investigation must not require credentials to five systems**, because each pivot costs minutes and discourages thoroughness. And **the outcome must be recorded** in a form the next analyst inherits, so that the same benign travel pattern is not investigated from scratch every month.

Measure the platform by how long a typical investigation takes and how many alerts are closed without action, not by how many sources are connected. A SIEM with six sources and fast, contextual alerts outperforms one with sixty sources and an analyst who has stopped reading them.

## Your Turn

Take the analyst's 11 p.m. alert and write down every system you would need to consult to decide whether it mattered, in an environment you know.

For each, note the identifier it keys on: a username, an email address, an IP, a device ID, a role session. Where two systems use different identifiers for the same person or machine, you have found the join that enrichment would have to perform, and the reason the investigation takes ninety minutes.

Then write one detection properly, choosing from the six use cases above. Specify the threat hypothesis in a sentence, the exact sources and fields required, the logic, the expected firing rate per week, the severity, and the first three actions a responder should take.

Finally, estimate that firing rate honestly. If your answer is more than a handful per week for a single detection, it will be ignored within a month, and tuning it before it ships is the difference between a detection and a nuisance. The next lesson goes deeper into how those detections are actually constructed.
