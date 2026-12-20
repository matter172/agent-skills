# Features

What the plugins do now: only features that are implemented or being implemented. Planned features live in GitHub issues (epics and stories), not here.

Each feature is one checklist line with its epic: `- [ ]` in progress, `- [x]` done. Grouped by component, one section per plugin (manifest tagging).

## marketplace
- [x] Marketplace `matter172`: each plugin installs on its own as `<plugin>@matter172` (#1)

## discord
- [x] `/discord:setup [github:discord, ...] [add]`: required once per project; takes comma-separated pairs (the repo's full list, or `add` to keep existing) or asks per login; writes `.claude/discord.toml` (GitHub login → Discord user ID) and git-ignores it, writes a committed sample `.claude/discord.example.toml`, checks the webhook is in the bot vault or the repo `.env` (#2, #59, #64)
- [x] `/discord:summary <issue, PR or milestone URL> [note]`: one summary embed with no ping, then one message per person per link with their unanswered questions and a single ping; refuses to run until setup is done (#2)
- [x] `/discord:summary`: lists every message in chat and posts only after your OK; `preview` stops after the list (#2)
- [x] `/discord:summary edit <message id>`: update an earlier summary instead of reposting (#2)
- [x] Colour-coded embeds: issue green, PR blue, milestone amber, question pink (#2)
- [x] Webhook from the bot vault secret `DISCORD_WEBHOOK_URL` (a private file), else a `DISCORD_WEBHOOK_URL=` line in the git-ignored repo `.env`; set only for the `post.py` command, never printed, committed or saved with `setx` (#2, #64)

## agent
- [x] `/agent:setup [path] [role]`: explores a repo or folder and writes system instructions for an agent to `.temp/agent-si.md`; changes nothing else (#3)

## project
- [x] `/project:setup [name] [idea]`: asks questions until the idea is clear, then creates the repo from the latest [`matter172/project-template`](https://github.com/matter172/project-template) tag and fills the README; always asks owner, repo name, visibility and folder (#4)
- [x] `/project:update [path]`: compares the project with the latest template, writes a change list to `.temp/template-update.md`, and changes nothing until approved; then applies it on a new branch, keeping the project's own content (#4)
- [x] `/project:check`: explores the local repo and lists the open questions you must answer, with a recommended answer each; read-only (#4)
- [x] `/project:summary`: lists open epics and their open stories, bugs and tasks per sprint, with links to everything; read-only (#4)

Add a line, unchecked, when a story starts; check it when the PR merges. A feature dropped from the plugins is removed.
