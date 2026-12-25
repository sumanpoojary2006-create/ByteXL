# Team content review

The existing ByteXL uploader now has two workspaces:

- `/reviews/content-lead`: each content lead's private drafts, submissions, requested changes and approved readings.
- `/reviews/manager`: submitted readings grouped by content lead, with filters for pending reviews, returned changes and approvals.

The role and content ownership are checked on the server. Choosing a URL or sending an email in a request does not grant access.

## Review cycle

1. A content lead prepares a final draft and completion checklist.
2. **Submit for review** shares a frozen version with the manager. This does not publish to learners.
3. The manager highlights text or comments on the whole reading. Feedback can include uploaded/pasted images, a generated snapshot of a highlighted excerpt, or a browser screen capture. Screen capture always uses the browser's normal chooser.
4. **Request changes** returns the reading to its content lead with a summary.
5. The lead edits the reading, replies to feedback and marks each required change **completed**. This is not approval. New edits stay private until resubmitted.
6. **Resubmit for review** returns the new version to the manager. Original feedback and screenshots remain associated with the version they reviewed.
7. The manager verifies and resolves required feedback, then gives **Final approval**. If further changes are needed, the cycle repeats.
8. Approved Markdown can be downloaded for handover. Content leads can also preview and push the manager-approved Markdown directly to the linked ByteXL topic. The separate legacy uploader endpoints remain unchanged.

## Verified email sign-in

Email sign-in links were selected for this product. The implementation uses Clerk's JavaScript sign-in component and verifies the Clerk session on the existing Python backend. Clerk handles email delivery and sign-in verification. The backend independently verifies the signature, expiration, issuer, authorised frontend origin and verified primary email before selecting a role from the team roster.

Provision a Clerk application, turn on **email sign-in links**, and configure its sign-in and redirect origins for the Vercel frontend. Disable unneeded social sign-in methods. Enable restricted sign-ups and invite the listed team members. A manager password or MFA can be enabled in Clerk later if required; this release does not create or distribute passwords. No passwords or Clerk secret keys should be entered into chat.

The Vercel connector returned `403 forbidden` for integration configuration access in this session. No authentication service was provisioned and no real email link was sent. The production application fails closed while authentication is unconfigured; it never logs someone in solely because they typed a known email.

Required backend variables:

- `CLERK_PUBLISHABLE_KEY`: Clerk publishable key, returned to the frontend sign-in loader.
- `CLERK_SECRET_KEY`: server-only Clerk secret, used to verify the primary email against the Clerk user account.
- `CLERK_ISSUER`: the exact HTTPS Clerk Frontend API origin for the application.
- `CLERK_JWT_KEY`: optional PEM public key for networkless signature verification; otherwise the backend uses Clerk's JWKS.
- `REVIEW_AUTHORIZED_PARTIES`: comma-separated exact frontend origins allowed to use review sessions.
- `REVIEW_TEAM_JSON`: the single manager and named content leads. Names/emails are supplied by the platform owner; they are not inferred from the browser.
- `REVIEW_DB_PATH`: an absolute path to a SQLite file on a **persistent disk**.

Roster shape (illustrative addresses only):

```json
{
  "manager": {"name": "Manager name", "email": "manager@example.test"},
  "contentLeads": [
    {"name": "Content lead name", "email": "lead@example.test"}
  ]
}
```

No authentication secrets belong in `config.js` or the Vercel static frontend. The previous shared author/reviewer access keys are no longer accepted. Legacy review records without a verified `authorEmail` are inaccessible until the platform owner explicitly migrates their ownership; never assign them automatically from a display name.

Clerk integration references:
- https://clerk.com/docs/js-frontend/getting-started/quickstart
- https://clerk.com/docs/guides/sessions/manual-jwt-verification

## Shared storage and screenshots

The existing FastAPI backend stores review records and private screenshot blobs in the same SQLite database. Use a persistent Render disk (for example `/var/data/content-reviews.sqlite3`) and one service instance for this release. Temporary storage is unsuitable: both comments and screenshots would disappear on redeployment. No hosting plan or billing change has been made.

Images are limited to four per comment/reply and 5 MB per upload, decoded and re-encoded as PNG with metadata removed. SVG/HTML is rejected. Images are retrieved through authenticated, owner-scoped endpoints with `private, no-store` responses. Each reading has a 50 MB image storage cap. Unattached uploads count toward this cap; a cleanup/retention policy should be agreed before a broader rollout.

Back up the database using SQLite's backup API and verify restoration. For multiple service replicas or larger teams, migrate review data and screenshot blobs to managed database/object storage before scaling.

## Deploy and test

1. Set up persistent storage, configure Clerk and add the real team roster.
2. Install `requirements.txt` on the external API host. It now includes `PyJWT[crypto]` and Pillow.
3. Deploy `review_auth.py`, `reviews.py` and the additive `server.py` changes to the existing FastAPI host.
4. Deploy the review HTML, JS, CSS, uploader button and review rewrites to Vercel. Keep `config.js` pointed at the external API host.
5. Include the frontend origin in both `FRONTEND_ORIGINS` and `REVIEW_AUTHORIZED_PARTIES`.
6. Verify real email-link sign-in for the manager and at least two leads. Test both ownership isolation and the full repeatable review cycle, including screenshots. Restart the backend and verify persistence.
7. Agree review turnaround times and independent tasks before the pilot.

The queue refreshes every 45 seconds while visible and flags new activity. Email is used for sign-in; scheduled review reminder emails and automatic backup reviewer assignment are not included.

## Tests and local QA

```text
PYTHONPATH=tools/image-converter python -m pytest tools/image-converter/tests/test_reviews.py tools/image-converter/tests/test_gzip_requests.py -q
node --check tools/image-converter/reviews.js
```

Tests cover independent content leads, draft privacy, repeated revision cycles, manager-only approval, stale writes, Unicode anchors, screenshot validation and access, and real signed-session verification with temporary test keys. They do not call ByteXL or alter production data.

Local browser QA uses a separate script and database under the ignored `tmp` directory. The launcher provides loopback-only workspace selection over the configured real ByteXL team; unit tests use `.test` identities. Preview login overrides are not part of the deployable source. They do not simulate email delivery or constitute a successful hosted authentication test.

## Real ByteXL library

`review_source.py` connects the review workspaces to the existing server-side ByteXL read client. `/reviews/api/library/courses` lists authorised collections, `/courses/{id}` returns their actual section/topic structure, and `/courses/{id}/topics/{id}` loads a topic's current Markdown and provenance. The API validates collection membership and source author ownership before returning a topic. Course structures are cached for 15 minutes, the catalogue and topic bodies for 5 minutes; the Refresh control requests a fresh catalogue.

The manager can browse the library, but a published ByteXL topic is **not** automatically treated as a review request. A content lead explicitly imports a topic as a private draft, adds completion criteria, and submits it in a separate step. The imported record retains ByteXL IDs, the upstream update timestamp, original publication status and content hash. Library browsing and draft import are read-only. The separate publish endpoint updates only the manager-approved Markdown after a specific preview and confirmation.

For production, each verified email in `REVIEW_TEAM_JSON` must also include its verified `bytexlId` to scope library access. Author attribution comes from ByteXL's catalogue, not a browser-supplied author name. Some older collection list counts lag the detailed structure; once indexed, the library uses actual section/topic references from the detailed course response.

The local real-data launcher is `tmp/review-live.py`. It loads the existing ByteXL credential only on the server, uses a separate local database without seeded review requests, and provides a local role selector over real ByteXL author identities. This selector is not email authentication, must stay loopback-only, and must never be deployed. Locally extracted account metadata includes only name, email, ByteXL ID and active status; broader user profile fields are not retained.


## Comments rail, request decisions and chat

The manager can select **Open review tools** on a published ByteXL topic and choose its content lead. This explicitly starts a review of the current published version, never an unsubmitted private draft. Existing open reviews are reused. The reading has a visible right-hand rail with **Comments**, **Chat** and **Review** tabs. Highlighted text exposes an Add comment action; comments support screenshot uploads, clipboard paste, excerpt snapshots and browser screen capture.

Each content lead sees **Approve request** and **Reject request** on their own change requests. Rejection requires an explanation. After approving a request, the content lead clicks Done to close it and can resubmit once required requests are closed. Final manager approval verifies completed requests together. Neither request approval nor completion grants final content approval. Shared reading chat supports private screenshot attachments and polls for new activity while the chat tab is open.

## Direct push to ByteXL

Only a content lead who owns a source-linked reading can open the publish preview, and only when its latest version is manager approved and all required feedback is resolved. The preview shows the exact ByteXL topic, version and line changes. The user then confirms **Push approved version to ByteXL**.

The backend rechecks ownership, approval, review sequence and the current source content hash, saves a pre-push backup, locks the approved version locally, preserves the existing page metadata/publication status, and updates only Markdown through the existing ByteXL save client. A fresh read verifies the exact approved content before reporting success. Identical retries do not repeat an already-applied write. Failed or unverifiable pushes are recorded; a verification action recovers interrupted pushes without resending a save. The approval gate applies to this new review-to-publish path.

ByteXL's existing save API has no known atomic compare-and-set contract. The integration checks the live content immediately before writing, but cannot provide a transaction spanning a simultaneous edit made directly in ByteXL. Use the review workflow as the editing path during a publication.

The existing server-side ByteXL token performs the external save; local audit history also records the content lead initiating it. No real reading was modified to test this integration. Publishing tests use an isolated database and a simulated upstream writer with real validation rules.

## Sending feedback and revising during review

Chat and replies no longer invalidate unrelated actions. A stale comment may append only while its submitted version is still current and open for review; content saves and decisions still reject conflicting changes. Each send displays its result beside the composer. Clicks made during a refresh are queued instead of silently dropped, and other unsent message fields and screenshot attachments remain intact after a send.

Leads can select **Edit Markdown** during an active review. Saving creates a private version and returns the manager's submitted snapshot to **Changes requested**. The lead accepts or rejects requests, saves edits, marks accepted changes completed, and uses **Review → Submit**. The manager verifies required requests and approves the submitted version before the lead previews and pushes it to ByteXL.

The local real-data roster is restricted to Smaranjit Ghose and the eight specified content leads: Akila Rengarajan, Anshul Kumar, Badal Kumar, Darsh Nath Segal, Jai Gupta, Priya Sharma, Shashwat Tripathi and Suman Poojary. The broader source library retains original ByteXL author attribution; these source authors are not additional workspace users. Local session tokens are stored in a loopback-only, owner-readable session file so a server restart does not invalidate newly issued sessions.

## Passage comments and colour matching

Selecting a rendered passage opens its composer beside the passage. Saving keeps the thread there; clicking an existing highlight or its history reference reopens the same thread. The composer and thread are moved, rather than duplicated, so screenshot uploads, replies and request decisions keep their original handlers. A close action returns the card to the sidebar. Moving away from a passage returns the card to history. Small screens use a floating card beside the visible content where space allows.

Twelve muted neutral colours distinguish comment threads. Each highlight, thread card and linked activity entry uses the same palette slot and comment number. Existing comments use their stable position in the reading's thread list. Overlapping ranges are split into segments that retain every associated thread; the card offers a choice when a passage has more than one comment. Colour is supplemented with comment numbers and keyboard-accessible highlights.

## Whole-unit reviews

A ByteXL content section is treated as a unit. Content leads choose **Prepare whole unit for review** in the collection tree, see every included reading and set one completion checklist. The import loads actual source text and creates private review drafts in one local transaction. Existing open standalone reviews are reused; an active review already assigned to another unit is rejected. Empty or oversized reading content blocks preparation with an explanation. Nothing is submitted or published automatically.

The unit overview opens individual reading editors, while submission happens through **Review → Submit whole unit**. This takes one immutable snapshot of the whole member list and the included reading versions. Managers see one unit in their review queue, can leave overview feedback or open a reading for passage comments, screenshots and chat. Required changes in any member block resubmission or final approval until completed or verified as appropriate. **Approve whole unit** atomically approves every submitted member version; individual reading approval does not approve the unit.

Changing a member creates a private reading version and reopens the unit. The manager keeps the previous submitted snapshot until the lead resubmits the entire unit. ByteXL publishing requires both the current reading's approval and the current whole-unit approval. Publishing rechecks that condition immediately before taking the publication lock; unit edits are blocked while a member has an active or unverified push. Reading pushes retain the existing preview, source conflict check, backup and read-back verification.

Browser QA for unit preparation uses a separate copy of the local review database. It does not add test requests to the working demo or push test content into ByteXL.

## Simplified screens

The default flow now uses focused screens instead of stacking the dashboard, library, unit, reading and full discussion forms on one page. Leads start in **My work**, or in the course picker if they have no work yet. **Choose a unit → Course → Prepare unit** opens the unit directly as a private draft using the standard completion checklist. The unit contains one numbered reading list. Leads open a reading, choose **Edit reading**, save, return to the unit, and select **Submit unit**. Submission keeps the completion confirmation and review due date in one panel.

Managers start in **Review queue**, grouped by content lead with a small lead filter. They open a unit or reading and select **Finish review** for the decision panel. **Comments**, **Chat** and **History** open on demand; the reading view starts without a side panel. Comment history uses compact coloured cards. Opening a card or selecting a passage reveals the full thread beside the passage, including replies, screenshots and request decisions. Version history, capture options and independent tasks are tucked into secondary controls. The approval and ByteXL publishing rules are unchanged.

Local preview access now uses one workspace button and a name selector for content leads. The manager route shows only the manager. This remains a local preview, not verified email authentication.

## Approve request → Done → Submit

A content lead may approve an open request and click **Done** while the reading is in active review, in a draft, or returned for changes. A dummy content edit or prior manager decision is not required. Unsaved reading edits must still be saved. Done closes the popup, removes the comment and highlight from the active view, retains the coloured thread in History, and removes it from the unit's open-request count. Internally this is `Addressed`; the UI calls it Closed. The audit records who marked it Done, when, and the current reading version. Repeated Done is idempotent.

Completing a reading request reopens its unit for submission. The submit panel lists any remaining required requests with links to the affected reading and disables submission until those requests are closed. Done does not approve or publish content. After resubmission, the manager can reopen a request or approve the whole unit. Final approval records verification of all completed requests (`Resolved`) together; a separate per-comment verification click is optional. Existing publication checks still require the latest manager-approved unit and reading.

## Content Studio sign-in (`/workflow`)

The studio uses the same verified email sign-in and the same `REVIEW_TEAM_JSON` roster as the review workspace. Each person's dashboard is matched to their ByteXL author name (exact match, otherwise a unique first-name match). If a name differs on ByteXL, add `"byteXLName": "<name shown on ByteXL>"` to that person in the roster.

`STUDIO_DEV_LOGIN=1` turns on a local test sign-in that accepts a roster email without verification. Never set it on a deployed host.
