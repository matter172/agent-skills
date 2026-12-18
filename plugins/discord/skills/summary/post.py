"""Post one embed to a Discord webhook, pinging mapped GitHub users.

Usage: python post.py payload.json [--dry-run] [--edit MESSAGE_ID]

payload.json:
  {"kind": "ISSUE"|"PR"|"MILESTONE", "title": str, "url": str, "description": str, "state": "open"|"closed"|"merged",
   "fields": [{"name": str, "value": str}], "ping": ["github-login", ...]}

Webhook URL: env DISCORD_WEBHOOK_URL (required). The URL is never printed.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEBHOOK_RE = re.compile(r"^https://(?:ptb\.|canary\.)?discord(?:app)?\.com/api/webhooks/\d+/[\w-]+$")
COLORS = {"ISSUE": 0x2EA043, "PR": 0x1F6FEB, "MILESTONE": 0xD29922, "QUESTION": 0xDB2777}
DEFAULT_COLOR = 0x8B949E
LIMITS = {"title": 256, "description": 4096, "field_name": 256, "field_value": 1024, "fields": 25}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def cut(text: str, n: int) -> str:
    text = str(text or "").strip()
    return text if len(text) <= n else text[: n - 1] + "…"


def webhook_url() -> str:
    url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if not url:
        fail("no webhook: set DISCORD_WEBHOOK_URL")
    if not WEBHOOK_RE.match(url):
        fail("webhook URL is not a Discord webhook URL")
    return url


def load_users() -> dict:
    path = HERE / "users.json"
    if not path.is_file():
        return {}
    users = json.loads(path.read_text(encoding="utf-8-sig"))
    return {k.lower(): str(v).strip() for k, v in users.items() if str(v).strip().isdigit()}


def build(payload: dict) -> tuple[dict, list[str]]:
    users = load_users()
    ids, unmapped = [], []
    for login in dict.fromkeys(l.lstrip("@") for l in payload.get("ping", []) if l):
        uid = users.get(login.lower())
        if uid and uid not in ids:
            ids.append(uid)
        elif not uid:
            unmapped.append(login)

    fields = [
        {"name": cut(f["name"], LIMITS["field_name"]), "value": cut(f["value"], LIMITS["field_value"]), "inline": True}
        for f in payload.get("fields", []) if f.get("name") and f.get("value")
    ][: LIMITS["fields"] - 1]
    if unmapped:
        fields.append({"name": "Not on Discord map", "value": ", ".join(unmapped), "inline": False})

    embed = {
        "title": cut(payload["title"], LIMITS["title"]),
        "description": cut(payload.get("description", ""), LIMITS["description"]),
        "color": COLORS.get(str(payload.get("kind", "")).strip().upper(), DEFAULT_COLOR),
        "fields": fields,
    }
    kind = str(payload.get("kind", "")).strip().upper()
    if kind:
        embed["author"] = {"name": cut(kind, 256)}
    if payload.get("url", "").startswith("https://"):
        embed["url"] = payload["url"]
        embed["fields"].insert(0, {"name": "Link", "value": cut(payload["url"], LIMITS["field_value"]), "inline": False})
        embed["fields"] = embed["fields"][: LIMITS["fields"]]

    body = {
        # Mentions inside embeds never notify, so pings go in content.
        "content": " ".join(f"<@{i}>" for i in ids),
        "embeds": [embed],
        "allowed_mentions": {"parse": [], "users": ids},
    }
    return body, unmapped


def send(url: str, body: dict, edit_id: str = "") -> None:
    data = json.dumps(body).encode("utf-8")
    for attempt in range(3):
        req = urllib.request.Request(
            (f"{url}/messages/{edit_id}" if edit_id else url + "?wait=true"), data=data,
            method="PATCH" if edit_id else "POST",
            headers={"Content-Type": "application/json", "User-Agent": "DiscordWebhookSkill/1.0"},
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                msg = json.loads(resp.read())
                print(f"{'edited' if edit_id else 'posted'} message {msg.get('id')} to channel {msg.get('channel_id')}")
                return
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                wait = float(json.loads(e.read() or b"{}").get("retry_after", 1))
                time.sleep(min(wait, 10))
                continue
            detail = e.read().decode("utf-8", "replace")[:300]
            fail(f"Discord returned {e.code}: {detail}")
        except urllib.error.URLError as e:
            fail(f"network error: {e.reason}")
    fail("rate limited three times, gave up")


def main() -> None:
    argv = sys.argv[1:]
    edit_id = ""
    if "--edit" in argv:
        i = argv.index("--edit")
        edit_id = argv[i + 1] if i + 1 < len(argv) else ""
        if not edit_id.isdigit():
            fail("--edit needs a numeric message ID")
        del argv[i:i + 2]
    args = [a for a in argv if a != "--dry-run"]
    if len(args) != 1:
        fail("usage: python post.py payload.json [--dry-run]")
    payload = json.loads(Path(args[0]).read_text(encoding="utf-8-sig"))
    if not payload.get("title"):
        fail("payload needs a title")
    body, unmapped = build(payload)
    if unmapped:
        print(f"warning: no Discord ID for {', '.join(unmapped)}", file=sys.stderr)
    if "--dry-run" in sys.argv:
        print(json.dumps(body, indent=2, ensure_ascii=False))
        return
    send(webhook_url(), body, edit_id)


if __name__ == "__main__":
    main()
