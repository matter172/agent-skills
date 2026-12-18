---
name: discord
description: Post a GitHub issue or PR to Discord as one summary embed, then one embed per person (or group) with their unanswered questions and a single ping. Use when the user runs /discord <github-url> [note], or asks to post or announce a GitHub issue or PR on Discord.
---

# /discord

`/discord <github issue or PR URL> [optional note]` posts to the Discord webhook. Running the command is the go-ahead to post. With `preview` in the arguments, show the payloads without posting.

## Rules

1. Every bot message is an embed.
2. Always post exactly 1 summarization of the URL/issue. It pings no one.
3. Then post every question that is still unanswered and needs an answer. Each question is its own message, but if the same person must answer several questions, group them into a single message so there is a single ping only.
4. A question message pings only the people whose answer it needs, mapped with `users.json`. Only mapped people are pinged; anyone not in the map (people, organisations, bots) shows as their GitHub name with no ping.
5. Every embed is highlighted with its type and link and colour-coded: set `"kind"` (ISSUE green, PR blue, MILESTONE amber, QUESTION pink).
6. Never print, log or echo the webhook URL. `post.py` reads it only from the `DISCORD_WEBHOOK_URL` environment variable.

## Steps

1. Parse the URL as `https://github.com/<owner>/<repo>/(issues|pull|milestone)/<n>`. Anything else: ask. Milestone: `gh api repos/<owner>/<repo>/milestones/<n>` plus its issues; questions come from those issues.
2. Fetch with `gh issue view` / `gh pr view <n> -R <owner>/<repo> --json title,body,state,author,assignees,labels,milestone,comments,url` (PRs add `reviewRequests,isDraft`).
3. Summary payload: note first if given, a one-line gist, at most 5 short bullets, under about 1500 characters. `"ping": []`. Title `#<n> <title>` (`PR ` / `[Draft] ` prefix for PRs). Fields: Labels, Milestone.
4. Unanswered questions: numbered lists and lines ending in `?` in the body and comments, skipping any a later comment answers. Who must answer: the `@login` it is addressed to, else assignees, else author.
5. Group questions by who must answer; one payload per group: title `#<n> Questions for <login(s)>` (or `#<n> Q<k>: <topic>` for a single question), description every question numbered under its bold section, url the comment URL, `"ping": [<who must answer>]`. Over 4000 characters: split into parts, ping only on the first.
6. Save payloads to `.temp/discord-<n>-<k>.json`, then post the summary first and questions in order with `python post.py <payload> [--dry-run]`.
7. Reply in one or two lines: messages posted (or the exact error), how many questions, who was pinged, any login missing from `users.json`.
