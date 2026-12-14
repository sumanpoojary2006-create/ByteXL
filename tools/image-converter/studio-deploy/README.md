# Content Studio: separate deployment

Two pieces, both new, neither touching image-converter-pi-rouge.vercel.app:

1. **Backend** (Render web service, Python). Does the sync, reads ByteXL, serves metrics.
2. **Frontend** (new Vercel project, static). Built by `build.py` from `workflow.html`.

## 1. Backend on Render
New Web Service from this repo: root `tools/image-converter`, build `pip install -r requirements.txt`, start `python run.py`, health check `/healthz`.

Environment:
- `BYTEXL_UPLOAD_TOKEN` your ByteXL token (server side only)
- `BYTEXL_API_BASE=https://app.bytexl.ai`
- `BYTEXL_UPLOAD_URL=https://app.bytexl.ai/api/upload/s3`
- `FRONTEND_ORIGINS=https://<your new vercel address>`
- `CLERK_PUBLISHABLE_KEY`, `CLERK_SECRET_KEY`, `CLERK_ISSUER`, `REVIEW_TEAM_JSON` (see REVIEW_SETUP.md)
- `SYNC_STATE_DIR=/var/data/sync_state` and attach a persistent disk there (the ledger; without it every redeploy forgets what was synced)
- Do NOT set `STUDIO_DEV_LOGIN`.

## 2. Frontend on Vercel
```
python3 studio-deploy/build.py https://<your render service>.onrender.com
cd studio-deploy/site
npx vercel login
npx vercel --prod      # answer: new project, name e.g. bytexl-content-studio
```
Then put the Vercel address in Render's `FRONTEND_ORIGINS` and add it to Clerk's allowed origins.

## 3. Review notifications (optional, each channel turns on by itself)
A message goes out when a lead sends a package or a new version for review (to the manager), when the manager approves or asks for changes (to the owner), and when the lead publishes (to the manager). A failed message never blocks the review.

Slack direct messages (recommended, nothing to miss in an inbox):
1. api.slack.com/apps, Create New App, From scratch, pick the ByteXL workspace.
2. OAuth & Permissions, Bot Token Scopes: `chat:write`, `im:write`, `users:read`, `users:read.email`. Install to Workspace.
3. Render environment: `SLACK_BOT_TOKEN` (the `xoxb-...` token). People are found by their ByteXL email, so it must match their Slack email.

Slack channel instead of DMs: create an Incoming Webhook for a channel and set `SLACK_WEBHOOK_URL`.

Email: `SMTP_HOST`, `SMTP_PORT` (587), `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM`. For Google Workspace use `smtp.gmail.com` and an app password of a sender account.

`STUDIO_URL` is the link put in every message (default `https://bytexl-content-studio.vercel.app`).
