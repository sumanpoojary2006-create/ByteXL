## Introduction

A company runs workloads on two providers and believes it has logging covered, because both platforms advertise comprehensive audit logging and both are switched on.

An incident proves otherwise. The control-plane trail exists in both, which is genuinely useful. But object-level read logging on the storage service was never enabled, because it is a separate setting with a separate cost. Serverless function logs are retained indefinitely in one provider and for thirty days in the other, so the same investigation reaches back different distances depending on which cloud a component ran in. Database audit logging is a parameter group setting that was never changed from its default. The two providers name the actor field differently, format timestamps differently, and disagree about what constitutes an event.

The team has logging. What it does not have is coverage it can state, and there is a difference between a service being capable of logging and a service logging.

**Definition:** `Cloud-native logging services` collect and expose telemetry emitted by cloud control planes, managed services, networks, and workloads, using the provider's own integrated tooling.

![An incident reveals that cloud services capable of logging still have disabled sources, inconsistent retention, and incompatible fields](./images/02_intro_logging_capability_gap.png)

## The Categories That Exist on Every Provider

Vendor names differ; the categories do not. Knowing the categories lets you audit any provider for gaps rather than memorising product names.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Category</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it records</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">AWS</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Azure</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Google Cloud</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Control plane</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">API calls that create, modify, or delete resources</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CloudTrail</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Activity Log</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud Audit Logs, Admin Activity</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Data plane</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reads and writes of data within a service</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CloudTrail data events</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Diagnostic settings, resource logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data Access audit logs</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Identity</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Sign-ins, MFA, token issuance, federation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">IAM and Identity Center logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Entra ID sign-in logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud Identity logs</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Network</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Connection metadata, allowed and denied</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">VPC Flow Logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">NSG flow logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">VPC Flow Logs</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Workload and application</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What your code did</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CloudWatch Logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Azure Monitor Logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud Logging</td>
    </tr>
  </tbody>
</table>

The distinction between the first two rows is where most coverage gaps live, and it is worth being precise. Control-plane logging records that someone changed a bucket policy. Data-plane logging records that someone read forty thousand objects out of that bucket. They are different settings with very different volumes and costs, and the second is usually off by default. An investigation into data theft needs the second and will be handed the first.

## Defaults Are Set for Cost, Not for You

Every provider chooses defaults that keep the bill low for a new account, which is reasonable and is not aligned with a security team's needs. Four defaults reliably cause gaps.

**Data-access logging is off.** As above, and it is the most consequential.

**Retention is short or unbounded in the wrong direction.** Some services default to a few days; others default to never expiring, which is a cost problem rather than a security one but gets logging disabled when someone notices the bill.

**Per-resource enablement.** Many services require logging to be switched on per resource rather than per account, so every new database, cluster, or bucket starts silent. This is why enablement must be enforced by organisation policy rather than by a checklist, using the preventive guardrails from the governance lesson.

**Regional scoping.** Logs frequently stay in the region where they were generated, so an account operating in five regions has five separate log stores, and a query that covers one region silently misses the others.

![A provider-neutral matrix verifies every cloud log source by enablement, destination, retention, schema, ownership, and testing](./images/02_concept_logging_coverage_matrix.png)

## Verify Coverage by Testing, Not by Reading Settings

The reliable way to know your logging works is to generate an event and look for it. This is the operating-effectiveness idea from the auditing lesson applied to telemetry.

A useful drill takes an hour. Perform a small set of deliberate actions in a test environment: a failed sign-in, a successful sign-in from an unusual location, a permission change, a read of a sensitive object, a denied network connection. Then, for each, answer three questions. Did the event appear? How long did it take to arrive? Does it contain the fields needed to attribute it to a person and join it to other events?

Teams that run this drill routinely discover that one source is missing entirely, one takes fifteen minutes to arrive when the response plan assumed one, and one identifies the actor only by an internal service identifier that cannot be resolved to a human. All three are correctable, and none would have appeared in a settings review.

## Multi-Cloud Requires a Common Schema

The company in the opening scenario has a second-order problem: two providers describing the same concepts differently. The actor is `userIdentity.arn` in one and a principal object in another. Timestamps differ in precision. Event categories do not align.

Two approaches work. Normalise into a common schema at ingestion, using an open format such as the Open Cybersecurity Schema Framework so that detections are written once against normalised fields. Or accept per-provider detections and correlate only at the case level, which is cheaper to start and more expensive to maintain.

Whichever you choose, decide it deliberately, because the default is to write detections against whichever provider the author knows best and to discover during an incident that the other cloud is uncovered.

## Native or Third Party

Native services are deeply integrated, require no agents for platform events, scale without management, and are billed per gigabyte in ways that can surprise. Third-party platforms offer cross-provider consistency, longer retention economics at scale, and richer analytics, at the cost of egress charges and another system to run.

Most organisations end up with both: native collection at the source, because nothing else can see platform events, and forwarding of the security-relevant subset into a central platform. The decision that matters is not which product but which events justify leaving the provider, since forwarding everything is how logging budgets are destroyed. Filtering at the source, and forwarding what your detection use cases actually consume, is the sustainable pattern and it follows directly from the question-first approach of the previous lesson.

## Enabling Coverage at Scale

Configuring logging correctly in one account is straightforward. Keeping it correct across hundreds of accounts, as new resources appear daily, is the actual problem, and it is solved with the governance mechanisms from the previous chapter rather than with logging tools.

**Enable at the organisation level, not the account level.** All three major providers support organisation-wide trails or policies that apply to every current and future account, and cannot be disabled by an account administrator. This single decision eliminates the largest class of gap, because it removes the need for anyone to remember.

**Deliver to a dedicated logging account** whose write permissions are broad and whose delete permissions are held by nobody, applying the trust-boundary separation described earlier.

**Make logging part of the landing zone**, so an account arrives with delivery configured before any workload exists. Retrofitting is a project; including it in the vended account is a template change.

**Enforce per-resource settings with policy-as-code.** For services where logging is a per-resource property, a preventive policy that refuses creation without it, or a detective rule that remediates within minutes, is the only durable answer. Deny is preferable where the service supports it.

**Monitor for gaps continuously.** A scheduled check comparing the resource inventory against the set of resources reporting logs will find the service nobody knew emitted telemetry, the region someone opened, and the account that left the organisation. Coverage is a metric to track, not a state to reach.

One practical warning about cost, since it is what gets logging disabled. Enabling data-access logging indiscriminately across every storage bucket in a large estate can produce a bill larger than the workloads it monitors. Enable it where classification says the data matters, which is the classification chapter paying off again, and sample or omit it elsewhere.

## Know What the Provider Does Not Log

Coverage gaps also exist because some activity is genuinely not visible to the platform, and assuming otherwise produces false confidence.

Activity **inside** a compute instance, a container, or a function is invisible to the control plane. The platform records that an instance was launched; it does not record what a process on that instance did. Workload-level telemetry requires an agent, a sidecar, or instrumentation in your own code, and this is the single largest blind spot in most cloud environments.

Similarly, the platform records that a database instance was created and modified, and typically does not record queries unless database audit logging is separately enabled inside the engine. Reads of specific rows, the thing an investigator wants after a suspected data theft, come from the database's own audit facility rather than from the cloud provider's.

Third-party software as a service used alongside your cloud, identity providers, code repositories, ticketing systems, has its own audit logs with its own retention and its own export mechanism, and these are frequently outside the central pipeline entirely. Attacks on build pipelines and source repositories have made this gap a common one.

The corrective habit is to maintain a written list of what is logged, what is not, and what the residual blind spots are, reviewed when new technology is adopted.

## Your Turn

Take one cloud account you have access to and audit it against the five categories in the table. For each, write down whether it is enabled, where the records go, and how long they are kept.

You will almost certainly find that data-plane logging is off for at least one sensitive store. Work out what it would cost to enable it for that store alone, rather than everywhere, which is usually the affordable and correct answer.

Then run the one-hour drill. Perform a failed sign-in and a permission change in a test environment, and time how long each takes to appear in the place your responders would look. Write down the delay.

Finally, pick one event you found and check whether it can be attributed to a named human. If the actor field resolves only to a role or a service account, note what additional source would be needed to identify the person behind it. That join is the difference between an alert and an investigation, and the next lesson is about the system built to perform it at scale.
