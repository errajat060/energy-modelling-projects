"""Email a three-day summary of this repository's GitHub traffic."""

from datetime import date, datetime, timedelta, timezone
from email.message import EmailMessage
import json
import os
import smtplib
import ssl
from urllib.request import Request, urlopen

OWNER = "errajat060"
REPO = "energy-modelling-projects"
REPOSITORY_URL = f"https://github.com/{OWNER}/{REPO}"
API_URL = f"https://api.github.com/repos/{OWNER}/{REPO}/traffic"


def required_env(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set the {name} GitHub Actions secret before running this report.")
    return value


def get_json(endpoint, token):
    request = Request(
        f"{API_URL}/{endpoint}",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "energy-modelling-traffic-report",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def report_text(views, paths, referrers, today=None):
    today = today or datetime.now(timezone.utc).date()
    days = [today - timedelta(days=offset) for offset in range(3, 0, -1)]
    by_day = {row["timestamp"][:10]: row for row in views.get("views", [])}
    daily = [(day, by_day.get(day.isoformat(), {})) for day in days]
    total_views = sum(row.get("count", 0) for _, row in daily)
    unique_days = sum(row.get("uniques", 0) for _, row in daily)
    start, end = days[0], days[-1]

    lines = [
        f"GitHub repository traffic for {OWNER}/{REPO}",
        f"Three complete UTC days: {start.isoformat()} through {end.isoformat()}",
        "",
        f"Total repository views: {total_views}",
        f"Daily unique visitors summed: {unique_days}",
        "Daily unique counts may include the same visitor on more than one day.",
        "",
        "Daily detail (UTC):",
    ]
    lines.extend(
        f"- {day.isoformat()}: {row.get('count', 0)} views; {row.get('uniques', 0)} unique visitors"
        for day, row in daily
    )
    lines.extend(("", "Top repository paths over GitHub's rolling 14-day window:"))
    if paths:
        lines.extend(
            f"- {row['title']} ({row['path']}): {row['count']} views; {row['uniques']} unique visitors"
            for row in paths[:10]
        )
    else:
        lines.append("- No popular paths were returned.")

    lines.extend(("", "Top referrers over GitHub's rolling 14-day window:"))
    if referrers:
        lines.extend(
            f"- {row['referrer']}: {row['count']} views; {row['uniques']} unique visitors"
            for row in referrers[:10]
        )
    else:
        lines.append("- No referrers were returned.")

    lines.extend(
        (
            "",
            "Scope: these are GitHub repository metrics, not website page views or email-link clicks. "
            "The counts do not identify individual people.",
            f"Repository and source: {REPOSITORY_URL}",
            f"Traffic dashboard: {REPOSITORY_URL}/graphs/traffic",
            f"Report script: {REPOSITORY_URL}/blob/main/scripts/traffic_report.py",
            f"Schedule: {REPOSITORY_URL}/blob/main/.github/workflows/traffic-report.yml",
        )
    )
    subject = f"GitHub traffic: {start.isoformat()} to {end.isoformat()}"
    return subject, "\n".join(lines)


def send_email(sender, app_password, recipient, subject, body):
    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context, timeout=30) as smtp:
        smtp.login(sender, app_password.replace(" ", ""))
        rejected = smtp.send_message(message)
    if rejected:
        raise RuntimeError(f"Gmail rejected the report recipient: {', '.join(rejected)}")


def main():
    token = required_env("GH_TRAFFIC_TOKEN")
    sender = required_env("GMAIL_SENDER")
    password = required_env("GMAIL_APP_PASSWORD")
    recipient = required_env("TRAFFIC_REPORT_TO")
    views = get_json("views?per=day", token)
    paths = get_json("popular/paths", token)
    referrers = get_json("popular/referrers", token)
    subject, body = report_text(views, paths, referrers)
    send_email(sender, password, recipient, subject, body)
    print(f"Sent the repository traffic report for {OWNER}/{REPO}.")


if __name__ == "__main__":
    main()
