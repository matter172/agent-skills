---
name: setup
description: Set up a project for /discord:summary once - map GitHub logins to Discord user IDs in .claude/discord.toml (git-ignored), from comma-separated github:discord pairs or by asking, write a committed sample, and check the webhook variable. Use when the user runs /discord:setup [pairs] [add], or asks to set up or change who gets pinged on Discord.
---

# /discord:setup

`/discord:setup [github:discord, github:discord, ...] [add]` gets the current project ready for `/discord:summary`. Run it once per project, and again to add or change people. It writes only inside `.claude/` and the root `.gitignore`.

Example: `/discord:setup matter172:123456789012345678, other-login:234567890123456789`.

## Rules

1. `.claude/discord.toml` holds real Discord IDs: it is always git-ignored and never committed.
2. `.claude/discord.example.toml` is the committed sample with placeholders only. If it already exists, never overwrite it.
3. Never print, log or echo the webhook URL, not even part of it. Only check whether `DISCORD_WEBHOOK_URL` is set.
4. Never post to Discord here.
5. People are set per repo. Never copy them in from another repo, an old `users.json` or `~/.claude/skills/discord`.
6. Never echo Discord IDs back in the reply: logins only.

## Steps

1. **Find the project root:** `git rev-parse --show-toplevel`. Not a git repo: say so and stop.
2. **Pairs given?** First take out the word `add` wherever it stands on its own (before, between or after the pairs). Split the rest on commas, trim spaces, and split each pair on the first `:` into GitHub login and Discord ID. The login must be non-empty. List every bad pair and ask again for just those; write nothing until all are valid. Then skip to step 3. The pairs given are this repo's full list: `.claude/discord.toml` gets exactly those, and logins not given are dropped (say which). With `add`, keep the existing entries and add or change only the ones given.
   **No pairs given:** collect people. Read `.claude/discord.toml` if it exists and show who is mapped. Suggest GitHub logins from `gh api repos/{owner}/{repo}/collaborators -q '.[].login'` (if that fails, `gh api repos/{owner}/{repo}/contributors`). Ask the person, in one message, for the Discord user ID of each login to map, and which to leave out. Tell them how to get an ID: Discord Settings > Advanced > Developer Mode on, then right-click the user > Copy User ID. Wait for the answer.
3. **Check each ID** is 17 to 20 digits. Anything else: ask again for that one.
4. **Write `.claude/discord.toml`** (with no pairs given, keep existing entries unless the person changed or removed them):
   ```toml
   # GitHub login -> Discord user ID. Git-ignored: never commit this file.
   [users]
   "matter172" = "123456789012345678"
   ```
   Quote every login and ID. Check it reads back: `python -c "import tomllib; tomllib.load(open('.claude/discord.toml','rb'))"`.
5. **Git-ignore it:** if `git check-ignore -q .claude/discord.toml` fails, add the line `.claude/discord.toml` to the root `.gitignore` (create the file if missing). If the file was already tracked, say so and suggest `git rm --cached .claude/discord.toml`; don't run it.
6. **Write the sample** `.claude/discord.example.toml` only if it does not exist:
   ```toml
   # Copy to .claude/discord.toml (git-ignored) or run /discord:setup.
   # GitHub login -> Discord user ID (Discord: Developer Mode, right-click user, Copy User ID).
   [users]
   your-github-login = "000000000000000000"
   ```
7. **Check the webhook variable** without printing it:
   `python -c "import os,sys; sys.exit(0 if os.environ.get('DISCORD_WEBHOOK_URL') else 1)"`
   Not set: say so and how to set it (the webhook comes from Discord: channel Settings > Integrations > Webhooks > Copy Webhook URL), for example `setx DISCORD_WEBHOOK_URL "<url>"` on Windows or `export DISCORD_WEBHOOK_URL=...` in the shell profile, then restart the terminal. Never ask the person to paste the URL into chat.
8. **Reply** in a few lines: who is mapped (login only, no IDs needed), files written or left alone, whether `.gitignore` changed, whether the webhook variable is set, and that `.claude/discord.example.toml` and `.gitignore` should be committed.
