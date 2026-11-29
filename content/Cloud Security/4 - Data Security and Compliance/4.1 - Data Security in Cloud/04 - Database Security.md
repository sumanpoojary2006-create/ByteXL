## Introduction

A customer reports a bug that only happens with their own account, and the engineering team cannot reproduce it with test data. So somebody does the reasonable thing: restores last night's production snapshot into the staging environment, to reproduce the problem against real records.

The bug is found and fixed within a day. The staging database stays.

Eleven months later, an attacker finds staging. It has no multi-factor requirement, because it is only staging. Its database accepts connections from the internet, because that was convenient when a contractor needed access. Its credentials are in a configuration file in a repository that four former employees still have on their laptops. Its access is not logged, because logging costs money and it is only staging.

It contains a complete copy of the production customer database from eleven months ago.

Nothing in the production environment was touched. Production had private networking, workload identity, encryption with a customer-managed key, and query auditing, all of it well built and all of it irrelevant, because the same data was sitting in a system that had none of those things and was never treated as though it held anything.

That asymmetry is the most common way real databases are breached, and it frames the whole of **database security**: the protection a dataset receives is the protection of the weakest place it exists, not the strongest.

**Definition:** `Database security` is the set of controls protecting the data held in a database across five layers: how the database is reachable, how callers authenticate, what those callers are permitted to do, how queries are constructed, and what record exists of who read what.

![A strongly protected production snapshot becomes an exposed staging database for eleven months](./images/04_intro_snapshot_to_staging.png)

## The Five Layers

Each layer stops a different attack, and each is commonly the one that was missing.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Layer</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The control</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it stops</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reachability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Private subnet, private endpoint, no public access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Internet scanning, and credentials used from elsewhere</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authentication</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Workload identity rather than a stored password</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Leaked connection strings and shared credentials</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authorisation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Narrow grants, separate roles, row-level policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A compromised application reading everything</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Query construction</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Parameterised statements</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Injection</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Accountability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Query audit logs, written where the database cannot edit them</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A breach nobody can scope afterwards</td>
    </tr>
  </tbody>
</table>

## Reachability: The Setting That Should Never Be Yes

Every managed database service has a setting that decides whether it accepts connections from the internet. On most providers it defaults to no, and it is switched on constantly, because it is the fastest way to connect a laptop, a reporting tool, or a contractor.

There is almost never a good reason for a production database to be publicly reachable. The alternatives all exist and all work: the application connects from inside the network, engineers connect through a brokered session or a bastion, and reporting tools connect through a private endpoint or a read replica inside the network.

Two consequences of getting this right are worth stating, because they are stronger than they first appear.

A database with no public endpoint cannot be found by internet-wide scanners, which removes the entire class of untargeted attacks described in Module 1. And it means a stolen password is not sufficient on its own, because the attacker also needs a position inside your network, which is a much higher bar than obtaining a credential. This is the network and identity combination from Module 3 applied to the single most valuable asset most organisations own.

## Authentication and the Credential You Should Not Have

The default arrangement is a database username and password, placed in the application's configuration. Everything in Module 2 argued against exactly this, and databases are where the argument matters most.

The better arrangement, supported by all major managed database services, is for the application to authenticate using its cloud workload identity. The platform issues a short-lived token, the database validates it, and no password exists to be committed, copied, or found in a repository eleven months later. Access is then granted and revoked through IAM rather than through database user management, which means offboarding actually works.

Where a password is unavoidable, it belongs in a secrets manager with automated rotation, and the rotation must be genuinely automated, because a manual rotation process for database credentials is one of those tasks that quietly stops happening.

Human access deserves its own treatment. Engineers should not hold standing database credentials. They should obtain access through the brokered, time-bound, recorded path from the privileged access lesson, where the broker holds the credential and the engineer never sees it.

## Authorisation: The Application Account Is Almost Always Too Powerful

Ask any team what permissions their application's database account holds, and the honest answer is usually that it owns the schema and can do anything.

This is nearly always wrong, and it converts an application compromise into a total data loss. If the application can only read six tables and write two, an attacker who compromises it can only do that as well. Dropping tables, reading the audit log, or altering another tenant's records requires permissions the account does not have.

The remedy is ordinary and rarely done. Separate the roles: one identity that owns the schema and performs migrations, used only by the deployment pipeline, and a different identity used at runtime that cannot alter structure at all.

```sql
-- Runtime role: exactly what the application does, and nothing else
CREATE ROLE app_runtime LOGIN;

GRANT CONNECT ON DATABASE orders TO app_runtime;
GRANT USAGE ON SCHEMA public TO app_runtime;

GRANT SELECT, INSERT, UPDATE ON orders, order_items TO app_runtime;
GRANT SELECT ON products TO app_runtime;

-- Deliberately absent: DELETE, DROP, TRUNCATE, ALTER,
-- and any access at all to payment_tokens or audit_log
```

Read the comment at the bottom rather than the grants above it. The security value of this script is entirely in what it does not contain. An application that never deletes an order does not need `DELETE`, and giving it that permission means an attacker holding the application's credentials can erase the business.

Two further mechanisms are worth knowing.

`Row-level security` lets the database itself enforce which rows an identity may see, based on a policy attached to the table. In a multi-tenant application this is a genuine defence in depth: if the application forgets a tenant filter in one query, which is one of the most common serious bugs in software, the database still refuses to return another tenant's rows. The application-level check remains necessary, and the database check is what saves you when the application check is wrong.

`Views and column permissions` let a reporting user query orders without ever seeing customer names, by granting access to a view that excludes or masks those columns. This is usually a better answer than copying data into a separate reporting database, because it does not create another copy to protect.

## Query Construction: Injection, Still

Injection remains among the most damaging application vulnerabilities, and it has one reliable fix that has existed for decades.

The vulnerability appears whenever user input is concatenated into a query string, so that the input can change the query's structure rather than merely its values.

```python
# Vulnerable: the input becomes part of the statement
cursor.execute("SELECT * FROM users WHERE email = '" + email + "'")

# Safe: the statement is fixed, the input is only ever data
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
```

In the second form, the database receives the statement and the value separately. Whatever the user typed, including quotation marks and SQL keywords, is treated as a value to compare against, never as instructions. This is not sanitising or escaping the input, which is an error-prone approach that has failed repeatedly; it is a structural separation that makes the attack impossible for that query.

Three supporting points complete the picture. Object-relational mappers parameterise by default, which is a real security benefit, and they usually offer a raw query facility that does not, which is where injection reappears in modern codebases. Stored procedures are not automatically safe, because a procedure that builds a string dynamically has the same flaw. And the narrow database role above is what limits the damage when a query is vulnerable despite everything, which is the defence in depth argument in miniature.

## Accountability: Knowing What Was Read

Module 1 noted that a confidentiality breach can leave no trace, because reading changes nothing. Databases are where this bites hardest, and the question asked after every incident is the one organisations cannot answer: which records did the attacker actually read?

Managed database services can log queries, and this is usually off or minimal by default because the volume and cost are real. The pragmatic configuration logs administrative actions and schema changes always, logs all access to tables holding restricted data, and samples or omits the high-volume ordinary reads.

Two design points matter more than the setting itself.

Audit logs must be written where the database's own credentials cannot alter them, in a separate account, ideally with the immutability described in the backup lesson. A log an attacker can edit is not evidence.

And detection needs a baseline. A single query returning four hundred thousand rows is not obviously wrong, since some report may legitimately do that monthly. What is anomalous is the application account, which normally reads one customer at a time, suddenly reading them all, at three in the morning, from a session that has been open for six hours. Behavioural rules of that shape catch real intrusions, and pattern-matching rules generally do not.

![Five database defense layers combine reachability, authentication, authorization, query safety, and independent auditing](./images/04_concept_database_defense_layers.png)

## The Copies, Again

The staging database from the introduction is the point of this section, and the rule is short.

**Non-production environments must not contain production data.** The correct approach is to generate synthetic data that has the right shape and none of the reality, or to mask a production extract by replacing identifiers, names, contact details, and financial values with realistic substitutes before it ever leaves production.

Masking must happen inside the production boundary. An export that leaves in the clear and is masked afterwards has already created the copy you were trying to avoid.

When a genuine production copy is unavoidable, for a specific investigation, it needs a defined lifetime, the same controls as production, and an automatic deletion that does not depend on anyone remembering. The engineer in the introduction did nothing unreasonable; what was missing was the expiry.

The same logic covers snapshots. A database snapshot contains the whole database, so sharing one with another account, or making one public to hand data to a partner, exposes everything in it. Snapshots inherit the sensitivity of their source and deserve the same access controls, which they very often do not receive.

## Your Turn

Take any application with a database, including a college project.

Write down the database account it uses at runtime and list every permission that account holds. Then write the list it actually needs, derived from what the application does: which tables it reads, which it writes, whether it ever deletes anything. The difference between the two lists is what an attacker inherits along with your application.

Now trace every copy of that database: replicas, snapshots, backups, staging and development environments, any extract in a spreadsheet, and any analytics store. For each copy, note whether it is reachable from the internet, whether access is logged, and whether it contains real data or masked data.

Finally, answer the question that would follow a breach. If someone read every row in your most sensitive table last Tuesday at two in the morning, what evidence would exist today, and how long would it take you to produce it? If the honest answer is that no record exists, that is your highest-priority finding, and it is worth noticing that it costs a configuration change rather than a project.
