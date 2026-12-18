---
name: discord
description: Post a GitHub issue or PR to Discord as one summary embed, then one embed per person per link with their unanswered questions and a single ping. Use when the user runs /discord <github-url> [note], or asks to post or announce a GitHub issue or PR on Discord.
---

# /discord

`/discord <github issue or PR URL> [optional note]` posts to the Discord webhook. Running the command is the go-ahead to post. With `preview` in the arguments, show the payloads without posting.

## Rules

1. Every bot message is an embed.
2. Always post exactly 1 summarization of the URL/issue. It pings no one.
3. Then post the questions that are still unanswered and need an answer: exactly one message per person per link (issue or PR), holding all of that person's questions for that link and pinging only them. A question for two people goes into each person's message. Different links get separate messages (a milestone: one per person per issue), never one per question.
4. A question message pings only the people whose answer it needs, mapped with `users.json`. Only mapped people are pinged; anyone not in the map (people, organisations, bots) shows as their GitHub name with no ping.
5. Every embed is highlighted with its type and link and colour-coded: set `"kind"` (ISSUE green, PR blue, MILESTONE amber, QUESTION pink).
6. Never print, log or echo the webhook URL. `post.py` reads it only from the `DISCORD_WEBHOOK_URL` environment variable.

## Steps

1. Parse the URL as `https://github.com/<owner>/<repo>/(issues|pull|milestone)/<n>`. Anything else: ask. Milestone: `gh api repos/<owner>/<repo>/milestones/<n>` plus its issues; questions come from those issues.
2. Fetch with `gh issue view` / `gh pr view <n> -R <owner>/<repo> --json title,body,state,author,assignees,labels,milestone,comments,url` (PRs add `reviewRequests,isDraft`).
3. Summary payload: note first if given, a one-line gist, at most 5 short bullets, under about 1500 characters. `"ping": []`. Title `#<n> <title>` (`PR ` / `[Draft] ` prefix for PRs). Fields: Labels, Milestone.
4. Unanswered questions: numbered lists and lines ending in `?` in the body and comments, skipping any a later comment answers. Who must answer: the `@login` it is addressed to, else assignees, else author.
5. Group questions by link, then by person; one payload per person per link: title `#<n> Questions for <login>`, description every question numbered under its bold section (with a link to its comment when it came from one), url the issue or PR URL, `"ping": [<login>]`. Only when Discord's size limit forces it, split into parts and ping only on the first.
6. Save payloads in the system temp folder (`python -c "import tempfile; print(tempfile.gettempdir())"`) as `discord-<repo>-<n>-<k>.json`, never inside the project. Post the summary first, then questions in order, with `python post.py <payload> [--dry-run]`. Delete the payload files after posting; with `preview`, keep them and say where they are.
7. Reply in one or two lines: messages posted (or the exact error), how many questions, who was pinged, any login missing from `users.json`.
