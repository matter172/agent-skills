---
name: summary
description: Post a GitHub issue, PR or milestone to Discord as one summary embed, then one embed per person per link with their unanswered questions and a single ping. Lists every message in chat for approval first. Use when the user runs /discord:summary <github-url> [note], or asks to post or announce a GitHub issue, PR or milestone on Discord.
---

# /discord:summary

`/discord:summary <github issue, PR or milestone URL> [optional note]` posts to the Discord webhook, after the person approves the list of messages in chat. With `preview` in the arguments, show the list and stop. With `edit <message id>`, update that earlier summary instead of posting a new one.

Script: `python "${CLAUDE_PLUGIN_ROOT}/skills/summary/post.py" <payload> [--dry-run] [--edit <message id>]`.

## Rules

1. Every bot message is an embed.
2. Always post exactly 1 summary of the issue, PR or milestone. It pings no one.
3. Then post the questions that are still unanswered and need an answer: exactly one message per person per link (issue or PR), holding all of that person's questions for that link and pinging only them. A question for two people goes into each person's message. Different links get separate messages (a milestone: one per person per issue), never one per question.
4. A question message pings only the people whose answer it needs, mapped in the project's `.claude/discord.toml`. Only mapped people are pinged; anyone not in the map (people, organisations, bots) shows as their GitHub name with no ping.
5. Every embed is highlighted with its type and link and colour-coded: set `"kind"` (ISSUE green, PR blue, MILESTONE amber, QUESTION pink).
6. Nothing is posted until the person says OK to the list in chat.
7. **Edit or repost:** edit the earlier summary when the same issue, PR or milestone changed (title, body, labels, state) and the old post should stay current. Repost when the person asks for a fresh post, or when the earlier message ID is unknown. Never edit to deliver new questions: Discord does not notify on edits, so question messages that need a ping are always new posts.
8. **Webhook:** never print, log, echo or copy the webhook URL or the file holding it, never ask for it in chat, and never use `setx` or a saved user or system environment variable. `post.py` reads it only from `DISCORD_WEBHOOK_URL`, set for that one command only, from one of these sources in order:
   - **Bot vault:** request the secret named `DISCORD_WEBHOOK_URL` delivered as a private file (in OpenMausBot: `request_credential`, label `DISCORD_WEBHOOK_URL`, delivery `file`). It returns a file path; you never see the value. Post with
     `DISCORD_WEBHOOK_URL="$(tr -d '\r\n' < "<vault file>")" python -I "${CLAUDE_PLUGIN_ROOT}/skills/summary/post.py" <payload>`
   - **Repo `.env` (fallback):** no vault, or the request is declined or empty: use a `DISCORD_WEBHOOK_URL=` line in `.env` at the project root, only if `git check-ignore -q .env` passes (not ignored: refuse it and say so). Check it without printing: `grep -q '^DISCORD_WEBHOOK_URL=.' "<root>/.env"`. Post with
     `DISCORD_WEBHOOK_URL="$(grep -m1 '^DISCORD_WEBHOOK_URL=' "<root>/.env" | cut -d= -f2- | tr -d "\r\n\"'")" python -I "${CLAUDE_PLUGIN_ROOT}/skills/summary/post.py" <payload>`

## Steps

1. **Setup done?** If `.claude/discord.toml` is missing at the project root (`git rev-parse --show-toplevel`), say "run `/discord:setup` first" and stop. Unless `preview`, find the webhook as in rule 8 (vault, then `.env`), without printing it. Neither found: say "add DISCORD_WEBHOOK_URL to the bot vault (or to the git-ignored .env at the repo root)" and stop. `preview` and `--dry-run` need no webhook.
2. **Signed in to GitHub?** `gh auth status`; if it fails, say to run `gh auth login` and stop.
3. **Parse the URL** as `https://github.com/<owner>/<repo>/(issues|pull|milestone)/<n>`. Anything else: ask. Milestone: `gh api repos/<owner>/<repo>/milestones/<n>` plus its issues; questions come from those issues.
4. **Fetch** with `gh issue view` / `gh pr view <n> -R <owner>/<repo> --json title,body,state,author,assignees,labels,milestone,comments,url` (PRs add `reviewRequests,isDraft`).
5. **Summary payload:** note first if given, a one-line gist, at most 5 short bullets, under about 1500 characters. `"ping": []`. Title `#<n> <title>` (`PR ` / `[Draft] ` prefix for PRs). Fields: Labels, Milestone.
6. **Unanswered questions:** numbered lists and lines ending in `?` in the body and comments, skipping any a later comment answers. Who must answer: the `@login` it is addressed to, else assignees, else author.
7. **Group by link, then by person;** one payload per person per link: `"kind": "QUESTION"`, title `#<n> Questions for <login>`, description every question numbered under its bold section (with a link to its comment when it came from one), url the issue or PR URL, `"ping": [<login>]`. Only when Discord's size limit forces it (`post.py` refuses a message over 6000 characters), split into parts and ping only on the first.
8. **Save payloads** in the system temp folder (`python -c "import tempfile; print(tempfile.gettempdir())"`) as `discord-<repo>-<n>-<k>.json`, never inside the project. Run each with `--dry-run` to check it builds.
9. **List every message in chat**, in posting order: number, title, who is pinged (logins, or "no ping"), and the full text. Then ask for OK. With `preview`: stop here and say where the files are.
10. **Post after OK only:** summary first, then questions in order, without `--dry-run`, each with the webhook set for that command only (rule 8). If the person changes something, update the payloads and show the changed messages again. Delete the payload files after posting.
11. **Edit** (`edit <message id>`): build only the summary payload, show the new text in chat as in step 9 and wait for OK, then run `post.py <payload> --edit <message id>` with the webhook set as in rule 8. The ID comes from an earlier reply (step 12) or from Discord (Developer Mode on, right-click the message > Copy Message ID); the message must have been posted by the same webhook. New unanswered questions still go out as new question messages, after their own OK.
12. **Reply** in one or two lines: messages posted or edited, with each message ID `post.py` printed (for a later edit) (or the exact error), how many questions, who was pinged, any login missing from `.claude/discord.toml`.
