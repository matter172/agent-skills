"""Post one embed to a Discord webhook, pinging mapped GitHub users.

Usage: python post.py payload.json [--dry-run] [--edit MESSAGE_ID]

payload.json:
  {"kind": "ISSUE"|"PR"|"MILESTONE"|"QUESTION", "title": str, "url": str, "description": str,
   "fields": [{"name": str, "value": str}], "ping": ["github-login", ...]}

People: the project's .claude/discord.toml ([users] login = "discord id"), written by /discord:setup.
Webhook URL: env DISCORD_WEBHOOK_URL (required to post). The URL is never printed.
"""

import json
import os
import re
import subprocess
import sys
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, NoReturn

WEBHOOK_RE = re.compile(
    r"^https://(?:ptb\.|canary\.)?discord(?:app)?\.com/api/webhooks/\d+/[\w-]+$"
)
COLORS = {
    "ISSUE": 0x2EA043,
    "PR": 0x1F6FEB,
    "MILESTONE": 0xD29922,
    "QUESTION": 0xDB2777,
}
DEFAULT_COLOR = 0x8B949E
LIMITS = {
    "title": 256,
    "description": 4096,
    "field_name": 256,
    "field_value": 1024,
    "fields": 25,
}
EMBED_TOTAL = 6000  # Discord's limit for all text in one message's embeds

Json = dict[str, Any]


def fail(msg: str) -> NoReturn:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def cut(text: object, n: int) -> str:
    s = str(text or "").strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def webhook_url() -> str:
    url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if not url:
        fail("no webhook: set DISCORD_WEBHOOK_URL")
    if not WEBHOOK_RE.match(url):
        fail("DISCORD_WEBHOOK_URL is not a Discord webhook URL")
    return url


def project_root() -> Path:
    out = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=False,
        capture_output=True,
        text=True,
    )
    return Path(out.stdout.strip()) if out.returncode == 0 else Path.cwd()


def load_users() -> dict[str, str]:
    path = project_root() / ".claude" / "discord.toml"
    if not path.is_file():
        fail(f"{path} not found: run /discord:setup first")
    try:
        users = tomllib.loads(path.read_text(encoding="utf-8-sig")).get("users", {})
    except tomllib.TOMLDecodeError as e:
        fail(f"{path} is not valid TOML: {e}")
    return {
        str(k).lower(): str(v).strip()
        for k, v in users.items()
        if str(v).strip().isdigit()
    }


def embed_size(embed: Json) -> int:
    size = len(embed.get("title", "")) + len(embed.get("description", ""))
    size += len(embed.get("author", {}).get("name", ""))
    return size + sum(len(f["name"]) + len(f["value"]) for f in embed.get("fields", []))


def build(payload: Json, users: dict[str, str]) -> tuple[Json, list[str]]:
    ids: list[str] = []
    unmapped: list[str] = []
    for login in dict.fromkeys(
        str(x).lstrip("@") for x in payload.get("ping", []) if x
    ):
        uid = users.get(login.lower())
        if uid is None:
            unmapped.append(login)
        elif uid not in ids:
            ids.append(uid)

    fields = [
        {
            "name": cut(f["name"], LIMITS["field_name"]),
            "value": cut(f["value"], LIMITS["field_value"]),
            "inline": True,
        }
        for f in payload.get("fields", [])
        if f.get("name") and f.get("value")
    ][: LIMITS["fields"] - 2]
    if unmapped:
        fields.append(
            {
                "name": "Not on Discord map",
                "value": ", ".join(unmapped),
                "inline": False,
            }
        )

    kind = str(payload.get("kind", "")).strip().upper()
    embed: Json = {
        "title": cut(payload["title"], LIMITS["title"]),
        "description": cut(payload.get("description", ""), LIMITS["description"]),
        "color": COLORS.get(kind, DEFAULT_COLOR),
        "fields": fields,
    }
    if kind:
        embed["author"] = {"name": kind}
    url = str(payload.get("url", ""))
    if url.startswith("https://"):
        embed["url"] = url
        fields.insert(
            0,
            {"name": "Link", "value": cut(url, LIMITS["field_value"]), "inline": False},
        )

    size = embed_size(embed)
    if size > EMBED_TOTAL:
        fail(
            f"message is {size} characters, over Discord's {EMBED_TOTAL}: split it into parts"
        )

    body = {
        # Mentions inside embeds never notify, so pings go in content.
        "content": " ".join(f"<@{i}>" for i in ids),
        "embeds": [embed],
        "allowed_mentions": {"parse": [], "users": ids},
    }
    return body, unmapped


def send(url: str, body: Json, edit_id: str = "") -> None:
    data = json.dumps(body).encode("utf-8")
    for attempt in range(3):
        req = urllib.request.Request(
            f"{url}/messages/{edit_id}" if edit_id else url + "?wait=true",
            data=data,
            method="PATCH" if edit_id else "POST",
            headers={
                "Content-Type": "application/json",
                "User-Agent": "DiscordWebhookSkill/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                msg = json.loads(resp.read())
                print(
                    f"{'edited' if edit_id else 'posted'} message {msg.get('id')} to channel {msg.get('channel_id')}"
                )
                return
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                wait = float(json.loads(e.read() or b"{}").get("retry_after", 1))
                time.sleep(min(wait, 10))
                continue
            fail(
                f"Discord returned {e.code}: {e.read().decode('utf-8', 'replace')[:300]}"
            )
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
        del argv[i : i + 2]
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    if len(args) != 1:
        fail("usage: python post.py payload.json [--dry-run] [--edit MESSAGE_ID]")
    payload = json.loads(Path(args[0]).read_text(encoding="utf-8-sig"))
    if not payload.get("title"):
        fail("payload needs a title")
    body, unmapped = build(payload, load_users())
    if unmapped:
        print(f"warning: no Discord ID for {', '.join(unmapped)}", file=sys.stderr)
    if dry:
        print(json.dumps(body, indent=2, ensure_ascii=False))
        return
    send(webhook_url(), body, edit_id)


if __name__ == "__main__":
    main()
