# agent-skills

**Name:** a collection of my own agent skills, each one a Claude Code plugin you install separately.

**Pitch:** One repo and one marketplace for the small tools I build for coding agents. Each plugin lives in its own folder under `plugins/`, has its own version, and is switched on per project, so you take only the ones you want.

**Type:** portfolio (own tools, Claude Code plugins). Client and first user: me.

**Template:** v0.2.2

## Plugins
| Plugin | Commands | Status |
|---|---|---|
| `discord` | `/discord:setup`, `/discord:summary` | Installable |
| `agent` | `/agent:setup` | Installable |
| `project` | `/project:setup`, `/project:update`, `/project:check` | Installable |

### discord: GitHub issues and PRs to Discord
For a small team that tracks work on GitHub but talks on Discord. Replaces pasting issue links and chasing people for answers by hand. `/discord:summary <url>` posts one summary of an issue, PR or milestone, then pings each person once with only the questions they still need to answer.

Planned features (full list: epic [#2](https://github.com/matter172/agent-skills/issues/2)):
- `/discord:setup`: required once per project; writes `.claude/discord.toml` (GitHub login → Discord user ID) and adds it to the project's root `.gitignore`; writes a committed sample `.claude/discord.example.toml` for teammates to copy; checks that `DISCORD_WEBHOOK_URL` is set
- `/discord:summary <issue, PR or milestone URL> [note]`: one summary embed, no ping; refuses to run until setup is done
- Unanswered questions from the body and comments, grouped per person, one ping each
- Colour-coded embeds by kind: issue green, PR blue, milestone amber, question pink
- `preview` mode: show the payloads without posting
- Webhook read from the `DISCORD_WEBHOOK_URL` environment variable (required), never printed or committed
- `edit <message id>`: update an earlier summary instead of reposting
- Works in Codex too: `$discord-setup`, `$discord-summary` (see Install)

### agent: system instructions from a repo
`/agent:setup [path] [role]` explores a repo or folder (README, rule files, `.github/`, manifests, tree, git state) and writes system instructions for an agent working on it to `.temp/agent-si.md`: source of truth, project shape, state, job, how to work, what to ask first, open questions. It changes nothing else.

### project: start and update projects from the template
Uses the latest tag of [`matter172/project-template`](https://github.com/matter172/project-template).
- `/project:setup [name] [idea]`: asks questions until the idea is clear enough to fill the README, then (after a yes) creates the repo from the latest template, fills the README and its **Template** tag; always asks owner, repo name, visibility and folder (no defaults). Writing the bot's SI is a separate step: `/agent:setup`
- `/project:update [path]`: compares the project's template tag (or, for a legacy project, its files) with the latest template, writes a change list to `.temp/template-update.md` (add / update / migrate / conflict), and changes nothing until approved; then applies it on a new branch, keeping the project's own content
- `/project:check`: explores the current local repo (README, rule files, `.temp/` drafts, `.github/`, plugins, git state) and lists the open questions you must answer before work moves on, with a recommended answer each; read-only

## Planned stack
- **Plugins:** Claude Code plugins (`SKILL.md`); this repo is their marketplace (`.claude-plugin/marketplace.json`)
- **Scripts:** Python 3.11+, standard library only (`tomllib` reads TOML)
- **Data (discord):** `gh` CLI for issues, PRs and milestones; Discord webhook for posting
- **Dev tools:** ruff (lint + format), mypy (typecheck), installed in a git-ignored `.venv/` (`python -m venv .venv`, then `.venv/Scripts/pip install ruff mypy`). No automated tests: skills are checked by hand in a real project
- **Hosting:** none; installed from this GitHub repo

## Install
```
/plugin marketplace add matter172/agent-skills
/plugin install discord@matter172
```
The marketplace is named `matter172` (Claude Code reserves `agent-skills`). Install each plugin you want: `discord`, `agent`, `project`.

### Codex
Codex has no install from this marketplace, so copy the skills into its user skills folder (`~/.agents/skills`):
```
git clone https://github.com/matter172/agent-skills
cd agent-skills
python scripts/codex_install.py discord
```
Then start a new Codex session and run `$discord-setup` once per project, then `$discord-summary <url>`. To update: `git pull`, then run the script again. The skills and rules are the same as in Claude Code; only the names change (`/discord:summary` → `$discord-summary`).

## Layout
```
agent-skills/               the repo
├─ README.md                this file: pitch, plugins, stack, status
├─ AGENTS.md                rules for AI agents (short version of the rule files)
├─ CLAUDE.md                loads AGENTS.md for Claude Code
├─ ISSUE_TRACKING.md        rules: issues, types, labels, sprints
├─ COMMIT.md                rules: branches, commits, PRs, versioning, release
├─ DOCUMENTATION.md         rules: which doc holds what
├─ .gitignore               ignores .temp/
├─ .temp/                   drafts of epics, stories, issues (never committed)
├─ .claude-plugin/          marketplace.json: lists every plugin
├─ .github/                 issue templates, PR template, release
├─ release-please-config.json  one release package per plugin (tags `<plugin>-vX.Y.Z`)
├─ scripts/labels.sh        creates the label set
├─ scripts/codex_install.py copies a plugin's skills into Codex (~/.agents/skills)
└─ plugins/
   ├─ discord/              plugin
   │  ├─ .claude-plugin/plugin.json
   │  ├─ skills/setup/      SKILL.md: /discord:setup (writes .claude/discord.toml)
   │  └─ skills/summary/    SKILL.md and post.py: /discord:summary
   ├─ agent/                skills/setup/: /agent:setup
   └─ project/              skills/setup/, update/, check/: /project:setup, :update, :check
```

## Status
2026-12-19: repo created from the project template (v0.1.0) as `discord-gh-skill`, then widened to `agent-skills` so more plugins can live here. The working discord skill was copied into `plugins/discord/skills/summary/` (`SKILL.md`, `post.py`; `users.json` git-ignored); the original stays in `~/.claude/skills/discord`. First commit pushed; labels, `Sprint 1` (19 to 27 Dec) and epics MARKETPLACE (#1), DISCORD (#2), AGENT (#3), PROJECT (#4) with their stories are on GitHub. Design rules removed: no screens here.

Marketplace and `plugin.json` files added (#7): all three plugins install as `<plugin>@matter172`.`/discord:setup` added (#10). `/discord:summary` is now a plugin command (#11): it reads `.claude/discord.toml` and lists every message in chat for your OK before posting. Sprint 1 is done.

The backlog moved into Sprint 1: #26 done (bugs #40-#42 filed), `/discord:summary edit <message id>` added (#12); the discord skills install into Codex with `scripts/codex_install.py` (#13).

**Next step:** Sprint 1: bugs #40, #41, #42.
