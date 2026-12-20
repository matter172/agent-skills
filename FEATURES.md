# Features

What the plugins do now: only features that are implemented or being implemented. Planned features live in GitHub issues (epics and stories), not here.

| Feature | State | Epic |
|---|---|---|
| Marketplace `matter172`: each plugin installs on its own as `<plugin>@matter172` | done | [#1](https://github.com/matter172/agent-skills/issues/1) |
| `/discord:setup [github:discord, ...] [add]`: required once per project; takes comma-separated pairs (the repo's full list, or `add` to keep existing) or asks per login; writes `.claude/discord.toml` (GitHub login → Discord user ID) and git-ignores it, writes a committed sample `.claude/discord.example.toml`, checks that `DISCORD_WEBHOOK_URL` is set | done | [#2](https://github.com/matter172/agent-skills/issues/2), [#59](https://github.com/matter172/agent-skills/issues/59) |
| `/discord:summary <issue, PR or milestone URL> [note]`: one summary embed with no ping, then one message per person per link with their unanswered questions and a single ping; refuses to run until setup is done | done | [#2](https://github.com/matter172/agent-skills/issues/2) |
| `/discord:summary`: lists every message in chat and posts only after your OK; `preview` stops after the list | done | [#2](https://github.com/matter172/agent-skills/issues/2) |
| `/discord:summary edit <message id>`: update an earlier summary instead of reposting | done | [#2](https://github.com/matter172/agent-skills/issues/2) |
| Colour-coded embeds: issue green, PR blue, milestone amber, question pink | done | [#2](https://github.com/matter172/agent-skills/issues/2) |
| Webhook read only from `DISCORD_WEBHOOK_URL`, never printed or committed | done | [#2](https://github.com/matter172/agent-skills/issues/2) |
| `/agent:setup [path] [role]`: explores a repo or folder and writes system instructions for an agent to `.temp/agent-si.md`; changes nothing else | done | [#3](https://github.com/matter172/agent-skills/issues/3) |
| `/project:setup [name] [idea]`: asks questions until the idea is clear, then creates the repo from the latest [`matter172/project-template`](https://github.com/matter172/project-template) tag and fills the README; always asks owner, repo name, visibility and folder | done | [#4](https://github.com/matter172/agent-skills/issues/4) |
| `/project:update [path]`: compares the project with the latest template, writes a change list to `.temp/template-update.md`, and changes nothing until approved; then applies it on a new branch, keeping the project's own content | done | [#4](https://github.com/matter172/agent-skills/issues/4) |
| `/project:check`: explores the local repo and lists the open questions you must answer, with a recommended answer each; read-only | done | [#4](https://github.com/matter172/agent-skills/issues/4) |
| `/project:summary`: lists open epics and their open stories, bugs and tasks per sprint, with links to everything; read-only | done | [#4](https://github.com/matter172/agent-skills/issues/4) |

Add a row when a story starts (`in progress`); set it to `done` when the PR merges. A feature dropped from the plugins is removed.
