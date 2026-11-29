# Unit 5 - Securing Access to a Backend - MCQ

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - U.S.Q`
**Set 1 (questions 1 to 10) is the upload set.** It covers all 11 subtopics of this unit.
**Set 2 (questions 11 to 30) is the reserve bank.**

## Subtopic coverage in the upload set

| Subtopic | Covered by |
| --- | --- |
| `authentication-and-authorization` | 5.1.1 |
| `secure-password-storage` | 5.1.2 |
| `user-registration-and-login` | 5.1.3 |
| `oauth2-and-bearer-authentication` | 5.1.4 |
| `jwt-authentication` | 5.1.5 |
| `refresh-tokens-and-sessions` | 5.1.6 |
| `identifying-the-current-user` | 5.1.7 |
| `roles-and-permissions` | 5.1.8 |
| `resource-ownership` | 5.1.9 |
| `user-and-tenant-scoping` | 5.1.10 |
| `application-wide-access-control` | 5.1.10 |

## Question type mix

No question in this set asks "what will the code print". The types used are: authentication-versus-authorization attribution, hashing-property reasoning, information-leak diagnosis, credential-transport reasoning, token-confidentiality judgement, replay-safety evaluation, per-request-state fault spotting, role-indirection reasoning, ownership-gap attribution, and default-posture evaluation.

**Every technical claim in this set was verified against bcrypt 5.0, PyJWT 2.13 and FastAPI 0.141.**

---

# Set 1

## FastAPI - MCQ - 5.1.1

**description**
A document endpoint requires a valid token before it will run. Ravi presents his own token, entirely valid, for a document owned by Asha, and receives her document back.

Where is the defect?

- **option1** There is no defect, since any authenticated caller may read any document
- **option2** Authentication failed silently, since Ravi's token was accepted for Asha's document
- **option3** The token itself is too weak, and a longer one would have prevented this
- **option4** Authentication succeeded and no authorization check was ever made

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** authentication-and-authorization

**explanation**
Authentication answered its question correctly: the request genuinely came from Ravi, and the token was valid. What never happened is the separate question of whether Ravi is permitted to read this particular document, which no token, however strong, can answer on its own. Strengthening the credential does not help, because the credential was never the problem. Every protected route has to ask both questions in turn, and it is precisely the routes that authenticate properly that make the missing second check easy to overlook.

## FastAPI - MCQ - 5.1.2

**description**
Two students independently choose the identical password. Their stored bcrypt hashes are compared and found to be completely different from one another.

What explains this, and what does it defeat?

- **option1** A deliberate slowdown factor, which defeats attackers with fast hardware
- **option2** A per-user encryption key, which defeats anyone who steals the database
- **option3** A fresh random salt per hash, which defeats precomputed lookup tables
- **option4** A bug, since the same password must always produce the same stored hash

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** securing-access-to-a-backend
**subTopics** secure-password-storage

**explanation**
`bcrypt.gensalt()` produces new random bytes for every hash and embeds them in the stored value, so identical passwords land on different hashes and an attacker cannot crack many accounts at once from one precomputed table. Verification still works because the salt is read back out of the stored hash. bcrypt's cost factor is real but is a separate property addressing guessing speed, and nothing here is encryption, which would be reversible; hashing deliberately is not.

## FastAPI - MCQ - 5.1.3

**description**
A login endpoint answers an unregistered email with `404 No account with that email`, and a registered email with a wrong password with `401 Incorrect password`.

What can someone learn from this without ever guessing a password correctly?

- **option1** The password hashing algorithm, from the difference between the two codes
- **option2** Which email addresses have accounts, by reading the status code alone
- **option3** Nothing useful, since neither response reveals any password material
- **option4** The number of failed attempts already recorded against each account

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** user-registration-and-login

**explanation**
The two distinct responses turn the endpoint into an oracle answering "does this account exist," so a list of candidate addresses can be sorted into real and unreal accounts with no password guessing at all. That is valuable on its own for phishing or credential stuffing. The fix is a single identical response for every failure, wording included, which is why the usual message is "incorrect email or password" rather than naming which half was wrong.

## FastAPI - MCQ - 5.1.4

**description**
A colleague argues that a bearer token is safe to log in plain text because "it only works for the user it was issued to."

Why is that reasoning wrong?

- **option1** The reasoning is correct, provided the token has not yet expired
- **option2** Bearer tokens are bound to an IP address, which logging would not capture
- **option3** Logging strips the token's signature, so the logged copy cannot be reused
- **option4** A bearer token grants access to whoever presents it, issued or not

**answer** 4
**difficulty** medium
**bloomTaxonomy** understand
**topics** securing-access-to-a-backend
**subTopics** oauth2-and-bearer-authentication

**explanation**
The word bearer is literal: possession is the whole credential, exactly like a paper ticket, and the server has no way to distinguish the original holder from anyone who copied the value out of a log, a screenshot or an error report. Nothing binds a standard bearer token to an address or a device. This is why such tokens are kept out of logs and URLs, given short lifetimes, and made revocable, since the mechanism itself offers no protection once the value escapes.

## FastAPI - MCQ - 5.1.5

**description**
A JWT is signed with HS256 using a secret held only by the server. A developer proposes putting a student's home address in the payload, reasoning that the token is protected by the secret.

What is wrong with that reasoning?

- **option1** Nothing is wrong, since the payload cannot be read without the secret
- **option2** Signing conceals the payload, but HS256 specifically is too weak to rely on
- **option3** Signing proves the payload was not altered; it does not conceal it
- **option4** The payload is concealed, but only until the token's expiry has passed

**answer** 3
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** jwt-authentication

**explanation**
A JWT's payload is base64-encoded, not encrypted, so anybody holding the token can decode and read every claim in it without the secret and without any tooling beyond a base64 decoder. What the signature provides is integrity: a modified payload no longer matches, and verification fails. Confidentiality is a different property the format does not offer, so anything genuinely private belongs on the server, referenced by an identifier, rather than carried inside the token.

## FastAPI - MCQ - 5.1.6

**description**
A service issues a fifteen-minute access token and a seven-day refresh token. Each time a refresh token is used, it is removed from the store of valid refresh tokens and a new one is issued in its place.

What does that rotation achieve that a long-lived token alone does not?

- **option1** A copied refresh token stops working as soon as the real client next refreshes
- **option2** It prevents the refresh token from ever being copied out of the client
- **option3** It removes the need to verify the refresh token's signature on later uses
- **option4** It allows the access token's lifetime to be extended indefinitely instead

**answer** 1
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** refresh-tokens-and-sessions

**explanation**
Rotation does not prevent theft; it shortens how long a stolen copy stays useful. Once the legitimate client performs its next ordinary refresh, the old value is retired, and the attacker's copy is rejected on presentation, without anyone having to detect the theft first. Signature verification still applies on every use, and the point of the pattern is to keep access tokens short-lived rather than to extend them.

## FastAPI - MCQ - 5.1.7

**description**
To avoid re-decoding a token on every request, a developer stores the resolved user in a module-level variable inside the dependency and returns it on subsequent calls. Ravi's request arrives first, then Asha's.

What does Asha's response contain?

- **option1** An error, because the cached entry no longer matches her token
- **option2** Her own identity, because her token is decoded before the cache is consulted
- **option3** Ravi's identity, because the cached value outlived his request
- **option4** Her own identity, because FastAPI clears module state between requests

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** identifying-the-current-user

**explanation**
A module-level variable belongs to the process, not to a request, so the first request to populate it answers for every request afterward and Asha receives Ravi's identity despite sending a perfectly valid token of her own. Nothing in FastAPI resets module state between requests; the per-request guarantee comes from resolving the dependency each time, which this cache deliberately bypasses. Identity must be derived fresh from the credentials actually presented.

## FastAPI - MCQ - 5.1.8

**description**
A service grants permissions to roles and assigns roles to users, rather than granting permissions to individual users. Asha needs access to an administrative operation.

What has to change, and what does that reveal about the design?

- **option1** Nothing, since roles are fixed once a user account has been created
- **option2** Every route she needs, each granting her the permission individually
- **option3** The permission list stored on her own user record, route by route
- **option4** Her role assignment alone, since access follows from the role she holds

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** securing-access-to-a-backend
**subTopics** roles-and-permissions

**explanation**
The indirection through a role is the point: permissions belong to roles, users hold roles, and changing what one person may do is a single reassignment that every permission check picks up on the next request. Granting permissions directly to users produces exactly the sprawling per-user list that becomes impossible to audit or revoke cleanly, which is the problem role-based access control was formalised to solve. Roles are data and can change at any time.

## FastAPI - MCQ - 5.1.9

**description**
A delete endpoint checks that the caller's role includes `delete_albums`, then deletes the album whose id appears in the URL. Ravi holds that role and sends the id of an album belonging to Asha, which is deleted.

What is missing?

- **option1** A check that this specific album belongs to the caller making the request
- **option2** A stronger role, since `delete_albums` is too broad a permission to grant
- **option3** Authentication, since Ravi should not have reached the endpoint at all
- **option4** Nothing, since holding the role is what authorises the deletion

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** resource-ownership

**explanation**
The role check answers whether Ravi may delete albums as a general capability, which he legitimately may; it says nothing about whether this particular album is his. Ownership is a question about the specific record named in the request, and only comparing the album's owner against the authenticated caller can answer it. Ravi authenticated correctly and holds a reasonable permission, which is exactly why the missing check is easy to miss and why both are needed together.

## FastAPI - MCQ - 5.1.10

**description**
An orders endpoint reads a `hostel` value from the query string and filters by it. Separately, a new internal router is added to the same application and nobody attaches a dependency to it.

Which pair of changes addresses both problems?

- **option1** Reject unknown hostel values with a 404, and add the router to the API documentation
- **option2** Validate the hostel against a list of real hostels, and document the new router
- **option3** Paginate the orders response, and move the internal router behind a longer prefix
- **option4** Derive the hostel from the caller's identity, and require credentials by default

**answer** 4
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** user-and-tenant-scoping, application-wide-access-control

**explanation**
A scope the caller supplies is not a scope at all, since anyone can name a hostel that is not theirs; the fix is to take it from the already-verified identity so the route has no other hostel available to query. The unprotected router is the second failure, and the durable answer is a default that requires credentials everywhere, so a route added later is protected unless someone deliberately exempts it. Validating the value, documenting the router or paginating the response leaves both gaps exactly as they were.

---

# Set 2

## FastAPI - MCQ - 5.2.11

**description**
A route must respond to three cases: no credentials at all, valid credentials for a resource the caller does not own, and valid credentials for the caller's own resource.

Which status codes fit those three cases in order?

- **option1** 401, 401, 200
- **option2** 403, 401, 200
- **option3** 401, 403, 200
- **option4** 400, 403, 200

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** securing-access-to-a-backend
**subTopics** authentication-and-authorization

**explanation**
A missing or unusable credential is a 401, meaning the request has not established who is asking. A valid credential belonging to someone with no claim to that resource is a 403, meaning the caller is known and still not permitted. Collapsing the two into one code discards the distinction a client needs to decide whether to prompt for a login or report a refusal, and a 400 would wrongly describe a well-formed request as malformed.

## FastAPI - MCQ - 5.2.12

**description**
A breached database contains passwords hashed with unsalted SHA-1. An analyst observes that a single precomputed table cracked a large share of the accounts almost immediately.

What property of the storage scheme made that possible?

- **option1** SHA-1 collisions let arbitrary inputs match every stored hash at once
- **option2** SHA-1 output is reversible, so each hash was decoded back to its input
- **option3** The hashes retained the password length, which narrowed the search space
- **option4** Identical passwords produced identical hashes across every account

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** secure-password-storage

**explanation**
Without a salt the hash depends only on the password, so every account sharing a common password shares a hash, and one table of precomputed hashes for common passwords matches many accounts in a single pass. The weakness is the absence of per-account variation, compounded by SHA-1 being fast enough to build such a table cheaply. Hashing is not reversible, the output length is fixed regardless of input, and this attack is guessing rather than collision-finding.

## FastAPI - MCQ - 5.2.13

**description**
A team benchmarks bcrypt, finds it markedly slower than SHA-256, and proposes switching to gain performance on the login endpoint.

What does that proposal misunderstand?

- **option1** SHA-256 is slower than bcrypt once a salt is added to each password
- **option2** The slowness is the defence, since it applies to every attacker guess too
- **option3** bcrypt's cost is fixed and cannot be tuned, so the comparison is unfair
- **option4** Login speed is unaffected by the hash, so the benchmark measured nothing

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** secure-password-storage

**explanation**
bcrypt is deliberately expensive, and that cost is what makes an offline guessing attack against a stolen hash file impractical, since the attacker pays it on every one of billions of candidate passwords. A legitimate login pays it once, imperceptibly. Choosing a fast general-purpose hash optimises the one case that does not matter at the expense of the one that does, and bcrypt's cost factor is explicitly tunable so it can keep pace with faster hardware.

## FastAPI - MCQ - 5.2.14

**description**
A login endpoint is corrected to return one identical response for every failure. A reviewer points out that an unknown email still returns noticeably faster than a known email with a wrong password.

Why does that matter, and what fixes it?

- **option1** The timing reveals the hashing cost factor; lower it to equalise the two paths
- **option2** The timing is harmless, since only the response body can leak information
- **option3** The timing still reveals which emails exist; hash a decoy for unknown emails
- **option4** The timing reveals the password length; pad every stored hash to one size

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** user-registration-and-login

**explanation**
An unknown email short-circuits before any password check, so it skips bcrypt's deliberate cost and returns measurably sooner, which restores exactly the account-existence oracle the identical response was meant to remove. Running a verification against a fixed decoy hash when no account is found makes both paths do comparable work. Lowering the cost factor would weaken the hashing itself, and neither the cost factor nor the password length is what the timing exposes here.

## FastAPI - MCQ - 5.2.15

**description**
A registration endpoint answers an attempt to sign up with an already-registered email using `409 An account with this email already exists`. A reviewer flags this as the same enumeration leak the login endpoint was fixed for.

Is the reviewer right?

- **option1** No, since the person is choosing that address themselves and needs the feedback
- **option2** Yes, and registration should return a generic success regardless of the outcome
- **option3** Yes, and the endpoint should return 201 whether or not the account was created
- **option4** No, because a 409 conveys strictly less information than a 401 ever could

**answer** 1
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** user-registration-and-login

**explanation**
The enumeration concern is about someone probing addresses that are not theirs, which is the situation at a login or password-reset form. At registration the person is proposing an address to use and genuinely needs to know it is taken, otherwise the form cannot work at all. It is a deliberate and accepted trade-off rather than an oversight, and pretending an account was created when it was not would produce a worse outcome than the leak it avoids.

## FastAPI - MCQ - 5.2.16

**description**
A service already has a working `/login` route that returns a token in a shape the team chose themselves. They now need protected routes to read that token from the `Authorization` header.

Which choice fits with the least imposed structure?

- **option1** `OAuth2PasswordBearer`, which additionally requires the documented token URL
- **option2** `HTTPBearer`, which reads the header without dictating how tokens are issued
- **option3** A custom `Header` parameter, since neither built-in scheme reads bearer tokens
- **option4** `OAuth2PasswordRequestForm`, which reads the header on each protected route

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** securing-access-to-a-backend
**subTopics** oauth2-and-bearer-authentication

**explanation**
Both built-in schemes read the same `Authorization: Bearer <token>` header; they differ in what else they assume. `OAuth2PasswordBearer` also describes a token endpoint and expects the OAuth2 password-grant shape, which is valuable for interoperability and for the documentation's authorise button but is more than a team with its own login route needs. `OAuth2PasswordRequestForm` reads form-encoded credentials on the issuing route, not the header on protected ones.

## FastAPI - MCQ - 5.2.17

**description**
A route protected by `HTTPBearer` receives a request carrying no `Authorization` header at all.

What does the caller receive, and does the route body run?

- **option1** A 422, since a required header was missing from the request
- **option2** A 401, but only after the route body has already executed
- **option3** A 403, and the route body never runs
- **option4** A 401, and the route body never runs

**answer** 4
**difficulty** easy
**bloomTaxonomy** remember
**topics** securing-access-to-a-backend
**subTopics** oauth2-and-bearer-authentication

**explanation**
The security scheme is resolved as a dependency, so it runs before the route body and raises when the header is absent, producing a 401 with a standard "Not authenticated" detail and no execution of the handler. A 403 would wrongly imply a known caller was refused, and although a missing required value elsewhere in a request produces a 422, the security schemes deliberately report a missing credential as an authentication failure instead.

## FastAPI - MCQ - 5.2.18

**description**
A token was issued with an `exp` claim that has now passed. It is otherwise untouched and correctly signed with the right secret.

What happens when it is decoded with the expected algorithm?

- **option1** Verification fails specifically because the token has expired
- **option2** Verification succeeds, since the signature still matches the payload
- **option3** Verification fails, reported identically to a tampered signature
- **option4** Verification succeeds, and the caller must compare `exp` themselves

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** securing-access-to-a-backend
**subTopics** jwt-authentication

**explanation**
The `exp` claim is checked automatically during decoding and produces a distinct expiry error, separate from the error raised when a signature does not match, so the two failures are told apart in code even though a route typically answers both with the same 401. The signature genuinely is still valid here; expiry is an independent condition. Leaving the comparison to each caller would be exactly the kind of check that gets forgotten.

## FastAPI - MCQ - 5.2.19

**description**
A forged token is presented whose header declares `"alg": "none"` and whose signature segment is empty. The payload claims an administrator role.

What happens if the server decodes it with the accepted algorithms stated explicitly as HS256?

- **option1** It is rejected, because the declared algorithm is not one the server accepts
- **option2** It is accepted, because an empty signature satisfies the "none" algorithm
- **option3** It is accepted, but with the role claim stripped out as untrusted
- **option4** It is rejected, but only if the payload is also checked for a role claim

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** jwt-authentication

**explanation**
Stating the accepted algorithms explicitly is what makes this forgery fail: the server demanded HS256, the token offered none, and the mismatch is refused before any claim is read. The historic vulnerability arose in libraries that trusted the algorithm named inside the token itself, which lets an attacker choose to be verified by no algorithm at all. Nothing selectively strips claims; the whole token is either verified or rejected.

## FastAPI - MCQ - 5.2.20

**description**
An attacker decodes a JWT, edits the payload to raise their role, re-encodes it, and presents the result. They do not have the signing secret.

What happens on verification?

- **option1** It succeeds, because the payload was validly encoded before being sent
- **option2** It fails, because the signature no longer matches the altered payload
- **option3** It fails, but only if the server separately compares the role to a stored copy
- **option4** It succeeds, because the signature covers only the header, not the payload

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** securing-access-to-a-backend
**subTopics** jwt-authentication

**explanation**
The signature is computed over the header and payload together, so any edit to a claim invalidates it, and without the secret the attacker cannot produce a matching replacement. This is exactly the integrity guarantee that makes it safe to carry a role claim inside a token at all, even though the payload is readable by anyone. No extra comparison against stored data is required for the tampering itself to be detected.

## FastAPI - MCQ - 5.2.21

**description**
A team wants to stop querying the user table on every request. One proposal is to place the user's full record, including their phone number, into the JWT payload so routes can read it directly.

What is the objection?

- **option1** Anyone holding the token can read the phone number, since payloads are not secret
- **option2** A payload that large exceeds the maximum size a signed JWT may carry
- **option3** Claims other than the standard ones are discarded during verification
- **option4** There is no objection, since the signature keeps the payload confidential

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** jwt-authentication

**explanation**
A JWT payload is encoded rather than encrypted, so every claim is readable by anyone who obtains the token, including through a log or a browser's storage. Personal data therefore does not belong there, however convenient the saving. Custom claims are perfectly well preserved through verification and there is no fixed size limit that this would breach; the problem is confidentiality alone, and the usual answer is to carry an identifier and look the rest up server-side.

## FastAPI - MCQ - 5.2.22

**description**
A service issues access tokens valid for fifteen minutes and refresh tokens valid for seven days, rather than a single token valid for seven days.

What does the split actually buy?

- **option1** The refresh token can be transmitted without encryption, unlike an access token
- **option2** A stolen access token stops working quickly, without forcing frequent logins
- **option3** The access token no longer needs its signature checked on each request
- **option4** The user is required to re-enter their password every fifteen minutes

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** securing-access-to-a-backend
**subTopics** refresh-tokens-and-sessions

**explanation**
The credential sent on every request, and therefore the one most exposed, is deliberately short-lived, while the longer-lived credential is used rarely and can be stored more carefully and revoked centrally. That combination limits the damage from a stolen access token without asking the user to log in repeatedly, which is the trade a single long-lived token cannot make. Both tokens are still verified on use and both need protection in transit.

## FastAPI - MCQ - 5.2.23

**description**
Refresh tokens are validated purely by checking their signature and expiry, with no server-side record of which ones remain valid. A user reports their device was stolen.

What can the service do about the refresh token on that device?

- **option1** Revoke it immediately, since verification consults the signing secret
- **option2** Nothing until it expires, since no record exists to revoke it against
- **option3** Revoke it by rotating the signing secret, with no effect on other users
- **option4** Nothing, because refresh tokens cannot be revoked under any design

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** refresh-tokens-and-sessions

**explanation**
A token validated only by its own signature is self-contained, so the server has no per-token state to mark as withdrawn and the stolen credential stays usable for its full remaining lifetime. Rotating the signing secret would invalidate it but would also log out every other user at once, which is why a store of currently valid refresh tokens exists: it makes revoking exactly one credential possible, and it is what rotation on each use depends on.

## FastAPI - MCQ - 5.2.24

**description**
A refresh endpoint issues a replacement token by signing the same claims, `sub` and `type`, that the previous one carried. Under test, the token issued as a replacement turns out to be byte-for-byte identical to the one being retired, so rotation appears to do nothing.

What causes this, and what fixes it?

- **option1** The retired token was never removed, so the same value was returned unchanged
- **option2** The library caches signed tokens by subject; disable the cache before signing
- **option3** Identical claims sign to an identical token; add a unique claim such as `jti`
- **option4** Signing is non-deterministic, so identical output indicates a corrupted secret

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** refresh-tokens-and-sessions

**explanation**
HS256 signing is deterministic: the same header and payload always produce the same token, so two refresh tokens minted for the same subject within the same second are indistinguishable, and retiring one retires the other. Adding a unique identifier claim, or a timestamp of sufficient resolution, makes each issued token distinct so rotation can actually retire the specific credential it means to. No caching is involved, and determinism here is expected rather than a sign of corruption.

## FastAPI - MCQ - 5.2.25

**description**
A dependency decodes the token and looks the user up on every request, with no caching of any kind. A reviewer calls this wasteful and asks whether the result could be reused across requests.

What is the correct response?

- **option1** It may be, since FastAPI already scopes any cached value to a single request
- **option2** It may be, provided the cache is cleared whenever a user changes their password
- **option3** It must not be, since each request's identity comes from its own credentials
- **option4** It must not be, because decoding a token twice would invalidate the signature

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** identifying-the-current-user

**explanation**
Identity is a property of the individual request, and any store that outlives one request can serve one caller's identity to another, which is a far worse outcome than the cost of a lookup. FastAPI does cache a resolved dependency, but only within a single request, which is exactly the scope that makes it safe; a cache the developer adds at module level has no such boundary. Decoding a token repeatedly is harmless.

## FastAPI - MCQ - 5.2.26

**description**
An administrator changes Asha's role from `student` to `kitchen_staff` while she is logged in. Her permission checks read her role from the user record at request time.

When does the change take effect for her?

- **option1** Immediately for reads, but only after re-login for any write operation
- **option2** Only after her current access token expires and a new one is issued
- **option3** Only after she logs out and logs in again, re-establishing her session
- **option4** On her next request, since the check reads her current role each time

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** securing-access-to-a-backend
**subTopics** roles-and-permissions

**explanation**
Because the permission check consults the stored role while handling each request, the very next request reflects the new assignment with no re-login required. This is a real advantage of looking the role up rather than baking it into the token as a claim: a role written into a token cannot be changed until that token expires, which is precisely why privilege changes and revocation are easier when the token carries an identifier and the authoritative data stays server-side.

## FastAPI - MCQ - 5.2.27

**description**
Several routes each repeat the same two steps: load the album by id, then compare its owner against the authenticated caller. A developer proposes extracting both steps into one dependency that returns the album.

What does that change beyond removing duplication?

- **option1** The ownership rule moves out of the application and into the database
- **option2** A route added later inherits the ownership check by depending on it
- **option3** The check runs once per application rather than once per request
- **option4** Ownership no longer has to be recorded on the album record itself

**answer** 2
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** resource-ownership

**explanation**
Consolidating the lookup and the comparison into a single dependency means any future route that needs an owned album asks for it by depending on that one function, and receives the check as part of the deal rather than as something its author has to remember. That is the difference between a rule that is available and a rule that is applied. The check still runs per request, the rule stays in application code, and the album still records its owner.

## FastAPI - MCQ - 5.2.28

**description**
An endpoint filters orders using a `customer_id` taken straight from the query string, against a table holding every customer's orders. Callers are authenticated.

Where exactly is the defect?

- **option1** There is no defect, since only authenticated callers can reach the endpoint
- **option2** The filter is applied after the query rather than inside it, wasting resources
- **option3** The `customer_id` is not validated as an integer before being used
- **option4** The scope comes from the request rather than from the verified identity

**answer** 4
**difficulty** hard
**bloomTaxonomy** analyze
**topics** securing-access-to-a-backend
**subTopics** user-and-tenant-scoping

**explanation**
The filter works exactly as written, which is the problem: nothing stops an authenticated caller from supplying an identifier that is not their own and receiving another customer's orders. Scope has to be derived from the identity the server has already verified, so the request has no opportunity to name a different one. Type-checking the value or optimising where the filter runs leaves the gap untouched, and authentication alone never established which customer this caller is entitled to see.

## FastAPI - MCQ - 5.2.29

**description**
An application declares a dependency requiring a valid identity at the application level. A genuinely public menu endpoint is then added and returns 401 to anonymous callers.

What does this outcome demonstrate about the chosen posture?

- **option1** Public routes are incompatible with an application-level dependency
- **option2** Application-level dependencies apply only to routers registered before them
- **option3** Making a route public now requires a deliberate exemption rather than an omission
- **option4** The dependency should be removed, since one public route makes it unusable

**answer** 3
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** application-wide-access-control

**explanation**
The 401 is the posture working as intended: everything is closed until something explicitly opens it, so the failure mode of forgetting is a route that refuses rather than one that leaks. Publishing the menu becomes a visible, reviewable decision. Application-level dependencies apply regardless of registration order, and the existence of public routes is an argument for carving them out deliberately, not for abandoning a default that protects everything else.

## FastAPI - MCQ - 5.2.30

**description**
A reviewer asks why a single endpoint needs a role check, an ownership check, and a query scoped to the caller, arguing that any one of the three should be sufficient.

Which response is best supported?

- **option1** Each answers a different question, and passing one says nothing about the others
- **option2** Only the role check is needed, since a role already implies the other two
- **option3** Only the scoped query is needed, since it filters out everything unauthorised
- **option4** The reviewer is right, and the redundant checks should be consolidated into one

**answer** 1
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** securing-access-to-a-backend
**subTopics** application-wide-access-control, resource-ownership

**explanation**
A role establishes what kind of action the caller may perform, ownership establishes whether this particular record is theirs, and scoping establishes which rows a collection query may return at all. An endpoint can satisfy any one while failing another: a correctly permitted role can still reach someone else's record, and a correct ownership check on a single item says nothing about an unscoped list elsewhere. They are layers over different questions rather than three attempts at the same one.
