"""Tell the right person when a review changes hands: Slack direct message and/or email.

Nothing here can break a review. Every send runs in a background thread and failures are only logged.
A channel is on only when its settings exist:

  Slack direct messages   SLACK_BOT_TOKEN        (bot scopes chat:write, im:write, users:read, users:read.email)
  Slack channel           SLACK_WEBHOOK_URL      (an incoming webhook, one shared channel)
  Email                   SMTP_HOST, SMTP_PORT (587), SMTP_USER, SMTP_PASSWORD, SMTP_FROM
  Link in every message   STUDIO_URL             (defaults to the Vercel site)
"""
import json
import logging
import os
import smtplib
import threading
from email.message import EmailMessage

import requests

import review_auth

log = logging.getLogger("review_notify")
SITE = "https://bytexl-content-studio.vercel.app"


def _site():
    return os.getenv("STUDIO_URL", SITE).rstrip("/")


def _person(email):
    return next((p for p in review_auth.team() if p["email"] == email), None)


def compose(event, r, actor):
    """(recipient email, subject, plain text) or None when the event needs no message."""
    title, kind, version = r["title"], r.get("kind") or "package", r.get("version", 1)
    link = _site()
    manager = next((p for p in review_auth.team() if p["role"] == "reviewer"), None)
    if event == "sent":
        who = r.get("ownerName") or actor["name"]
        body = f"{who} sent \"{title}\" ({kind}, version {version}) for your review."
        return manager and manager["email"], f"Review requested: {title}", body + f"\n\nOpen it: {link}"
    if event == "approved":
        return r["ownerEmail"], f"Approved: {title}", f"{actor['name']} approved \"{title}\" (version {version}). You can push it to the platform now.\n\nOpen it: {link}"
    if event == "changes":
        note = next((h.get("text") for h in reversed(r.get("history", [])) if h.get("action") == "Requested changes"), "") or ""
        open_n = len([c for c in r.get("comments", []) if not c.get("parent") and not c.get("done") and c.get("version") == r.get("version")])
        body = f"{actor['name']} asked for changes on \"{title}\" (version {version})."
        if open_n:
            body += f"\n{open_n} comment{'s' if open_n != 1 else ''} to address."
        if note:
            body += f"\n\n\"{note[:400]}\""
        return r["ownerEmail"], f"Changes requested: {title}", body + f"\n\nOpen it: {link}"
    if event == "published":
        return manager and manager["email"], f"Published: {title}", f"{actor['name']} published \"{title}\" (version {r.get('approvedVersion', version)}) to ByteXL.\n\nOpen it: {link}"
    if event == "edited":
        note = next((h.get("text") for h in reversed(r.get("history", [])) if h.get("action") == "Manager uploaded a new version"), "") or ""
        return r["ownerEmail"], f"Manager edited: {title}", f"{actor['name']} changed \"{title}\" and saved it as version {version}. {note}\n\nOpen it: {link}"
    if event == "lessons":
        last = next((h for h in reversed(r.get("history", [])) if h.get("action") == "Pushed lessons to ByteXL"), {})
        return manager and manager["email"], f"Lessons pushed: {title}", f"{actor['name']} pushed to the platform: {last.get('text', '')}\n\nOpen it: {link}"
    if event == "parts":
        last = next((h for h in reversed(r.get("history", [])) if h.get("action") == "Pushed parts to ByteXL"), {})
        return manager and manager["email"], f"Pushed to the platform: {title}", f"{actor['name']} pushed to the platform: {last.get('text', '')}\n\nOpen it: {link}"
    if event == "pushed":
        return manager and manager["email"], f"Published: {title}", f"{actor['name']} pushed \"{title}\" (version {r.get('approvedVersion', version)}) to the platform.\n\nOpen it: {link}"
    return None


def _slack_dm(email, text):
    token = os.getenv("SLACK_BOT_TOKEN", "")
    if not token:
        return False
    head = {"Authorization": "Bearer " + token}
    found = requests.get("https://slack.com/api/users.lookupByEmail", params={"email": email}, headers=head, timeout=15).json()
    if not found.get("ok"):
        raise RuntimeError("Slack lookup failed: " + str(found.get("error")))
    sent = requests.post("https://slack.com/api/chat.postMessage", json={"channel": found["user"]["id"], "text": text}, headers=head, timeout=15).json()
    if not sent.get("ok"):
        raise RuntimeError("Slack send failed: " + str(sent.get("error")))
    return True


def _slack_channel(text):
    url = os.getenv("SLACK_WEBHOOK_URL", "")
    if not url:
        return False
    response = requests.post(url, data=json.dumps({"text": text}), headers={"Content-Type": "application/json"}, timeout=15)
    if response.status_code >= 300:
        raise RuntimeError(f"Slack webhook failed ({response.status_code})")
    return True


def _email(to, subject, text):
    host = os.getenv("SMTP_HOST", "")
    if not host:
        return False
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = os.getenv("SMTP_FROM") or os.getenv("SMTP_USER", ""), to, subject
    msg.set_content(text)
    with smtplib.SMTP(host, int(os.getenv("SMTP_PORT", "587")), timeout=20) as smtp:
        smtp.starttls()
        if os.getenv("SMTP_USER"):
            smtp.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASSWORD", ""))
        smtp.send_message(msg)
    return True


def deliver(to, subject, text):
    """Try every configured channel; one failing never stops the others."""
    sent = []
    for name, call in (("slack-dm", lambda: _slack_dm(to, f"*{subject}*\n{text}")),
                       ("slack-channel", lambda: _slack_channel(f"*{subject}*\n{text}")),
                       ("email", lambda: _email(to, subject, text))):
        try:
            if call():
                sent.append(name)
        except Exception as exc:
            log.warning("notification via %s failed: %s", name, exc)
    return sent


def notify(event, r, actor):
    """Fire and forget. Safe to call from a request handler."""
    try:
        composed = compose(event, r, actor)
    except Exception as exc:
        log.warning("notification could not be composed: %s", exc)
        return
    if not composed or not composed[0]:
        return
    threading.Thread(target=deliver, args=composed, daemon=True).start()
