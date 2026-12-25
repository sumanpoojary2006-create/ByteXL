# Content Studio: tester's guide

Link: https://bytexl-content-studio.vercel.app

## What it does

You keep one ZIP per course. Drop it in, check the plan, press Sync. The studio publishes to ByteXL only what changed since the last upload: readings (with images), taxonomy, questions, tests and quizzes, and the course page. It also shows each person's numbers (questions, readings, courses, tests).

## Before you start (one-time)

1. **Your email must be on the team list.** The studio only lets in people who are on the list. Send the email address you will sign in with to Suman, who adds it. If it is not on the list, sign-in works but the studio says you are not authorised.
2. **Sign in.** Open the link and choose **Continue with Google** (easiest). The first time, use **Sign up** rather than Sign in. Use the same email Suman added.
3. **First load is slow.** The server sleeps when nobody uses it. The first page load, course list and ZIP check can take up to a minute. Wait; the page tells you it is loading.

## Test steps

1. **Pick a target.** In the Sync box, search for the reading series you want to sync into, or choose **New course** to create one from the ZIP. "Mine" shows series you authored on ByteXL; press it to switch to everyone's.
2. **Get the template.** Click the gear icon on the Sync box and download the template ZIP. It contains `course.xlsx` and a `reading` folder.
3. **Fill it in.** Leave any unfinished sheet empty.
   - **Setup sheet:** `courseTitle` (keep it identical on every upload), `testPrefix`, and `buildCourse` (TRUE only when readings and tests are ready; otherwise FALSE).
   - **Readings:** Markdown files inside `reading/<Unit>/<Chapter>/NN - Title.md`. Images go in an `assets` folder next to them and are referenced with normal Markdown image links. PNG and SVG are both fine.
   - **Questions, labs, tests, course outline:** the matching sheets in `course.xlsx`.
   - A lesson listed in the course outline must have its Markdown file in the ZIP, and the title must match the file's title.
4. **Choose the code option.** The switch **Convert code to OneCompiler editors** turns Python code blocks into runnable editors. Leave it off for a first test unless you want that.
5. **Drop the ZIP.** The studio checks it against ByteXL and shows a step-by-step progress panel. The first check takes about a minute; later ones a few seconds. Nothing is published yet.
6. **Read the plan.** Each card (Readings, Taxonomy, Questions, Tests, Course) shows counts: added, updated, unchanged, waiting. Open Details for the reason on each item.
7. **Press Sync.** Progress bars show images, readings, questions and tests. Large courses with hundreds of images take several minutes. If it stops, press Sync again: finished images are not re-uploaded.
8. **Check on ByteXL.** Open a lesson that has diagrams and confirm the images show. SVG diagrams are converted to PNG on upload because ByteXL cannot display SVG files directly.

## What the labels mean

| Label | Meaning |
|---|---|
| Add | New. Not on ByteXL yet. |
| Update | Changed since your last upload. |
| Unchanged | Same as last time, skipped. |
| Waiting | Listed in the outline but the Markdown file is not in the ZIP. |

## Good to know

- **Edit later:** change a file and upload the same ZIP again. Only the changed items are updated.
- **Re-upload everything:** the gear icon has this option; it ignores the unchanged check.
- **Name clash:** if a course with your title belongs to someone else, the upload stops. Change `courseTitle`.
- **Tests edited on ByteXL** after your last upload are left alone, and the report says so.
- **Your numbers** are counted by the author name ByteXL shows for you, plus syncs you ran here.
- The sync history is held on the server and can be cleared when the server is redeployed; ByteXL itself is always the source of truth.

## If something goes wrong

- **"Not authorised":** your email is not on the team list yet.
- **Course list empty or spinner for a long time:** wait up to a minute, then refresh.
- **Failed to fetch:** the server was waking up or restarting; refresh and try again.
- **Sync stopped part-way:** press Sync again.
- Send Suman a screenshot of the red message.

## Question bank (no course needed)

1. Click **Question bank** at the top. The numbers across the whole bank (total, MCQs, coding, descriptive, difficulty, subjects, per month) show first. The first load can take about a minute.
2. Download the **MCQ template** or the **Coding template**. They use the same columns as the course workbook.
3. Fill the rows. Pick `subjects`, `topics` and `subTopics` from the drop-downs; they come from the ByteXL taxonomy.
4. Drop the `.xlsx`. Every row is checked and marked New, On ByteXL or Problem, with the row number and reason.
5. Press **Upload**. Four steps (Read, Taxonomy, Compare, Upload) light up and a meter counts the questions.
6. A title already on ByteXL is skipped unless **Update existing** is ticked.

If a content lead's questions are in another format, the guide page has a ready-made prompt and a sample ZIP. They paste the prompt into their own LLM, attach their questions and the sample, and get back a ZIP (`questions.xlsx` plus an `images` folder) that the Question bank accepts as it is.

## Review before publishing

Reviews works like the ClickUp board: **Open → Under Review → Changes Requested → Approved → Published**, with a List view and a "Waiting on me" filter.

1. A content lead opens **Reviews**, presses **New package** and picks a course ZIP or a question file. It stays **Open** and private.
2. The lead presses **Send for review** (a due date is optional). The manager (Smaranjit) now sees it under **Under Review**.
3. The manager reads each lesson or question and comments, then presses **Request changes** or **Approve**.
4. After changes, the lead replies, marks comments done and sends a new version. The manager approves a version once every comment is resolved.
5. The lead presses **Publish**. The approved file loads into Course sync or Question bank, and the lead uploads it as usual.

Setup on Render: `REVIEW_GITHUB_REPO` (for example `owner/review-store`, a private repository with at least one commit) and `REVIEW_GITHUB_TOKEN` (fine-grained, Contents read and write on that repository only). Without them the store is a local folder that is lost on redeploy.
