# agent-skills

**Name:** a collection of my own agent skills, each one a Claude Code plugin you install separately.

**Pitch:** One repo and one marketplace for the small tools I build for coding agents. Each plugin lives in its own folder under `plugins/`, has its own version, and is switched on per project, so you take only the ones you want.

Setup choices (template version, branches, tags, release type): [project.yml](project.yml).

Features: [FEATURES.md](FEATURES.md). Stack: [STACK.md](STACK.md).

## Plugins
| Plugin | Commands | Status |
|---|---|---|
| `discord` | `/discord:setup`, `/discord:summary` | Installable |
| `agent` | `/agent:setup` | Installable |
| `project` | `/project:setup`, `/project:update`, `/project:check`, `/project:summary` | Installable |

### discord: GitHub issues and PRs to Discord
For a small team that tracks work on GitHub but talks on Discord. Replaces pasting issue links and chasing people for answers by hand. `/discord:summary <url>` posts one summary of an issue, PR or milestone, then pings each person once with only the questions they still need to answer. Run `/discord:setup` once per project first. The webhook comes from the bot vault secret `DISCORD_WEBHOOK_URL` or, as a fallback, a `DISCORD_WEBHOOK_URL=` line in the repo's git-ignored `.env`; never from your user environment.

### agent: system instructions from a repo
`/agent:setup [path] [role]` explores a repo or folder and writes system instructions for an agent working on it to `.temp/agent-si.md`. It changes nothing else.

### project: start and update projects from the template
Uses the latest tag of [`matter172/project-template`](https://github.com/matter172/project-template): `/project:setup` starts a project from it, `/project:update` brings a project up to it, `/project:check` lists what's still open, `/project:summary` lists open epics and their issues per sprint.

## Install
```
/plugin marketplace add matter172/agent-skills
/plugin install discord@matter172
```
The marketplace is named `matter172` (Claude Code reserves `agent-skills`). Install each plugin you want: `discord`, `agent`, `project`.

## Layout
```
agent-skills/               the repo
├─ README.md                this file: name, pitch, plugins, install
├─ LICENSE                  MIT
├─ FEATURES.md              features implemented or in progress
├─ STACK.md                 stack in use
├─ AGENTS.md                rules for AI agents (short version of the rule files)
├─ CLAUDE.md                loads AGENTS.md for Claude Code
├─ project.yml              setup choices: template version, release, design tool
├─ TEMPLATE_VERSION.md      template versioning and changelog
├─ ISSUE_TRACKING.md        rules: issues, types, labels, sprints
├─ BRANCH.md                rules: branches (single, 2 or 3 branch), protection
├─ COMMIT.md                rules: commits, PRs, versioning, release
├─ DOCUMENTATION.md         rules: which doc holds what
├─ .gitignore               ignores .temp/, .env, local config
├─ .gitattributes           keeps shell scripts LF
├─ .temp/                   drafts of epics, stories, issues (never committed)
├─ .claude-plugin/          marketplace.json: lists every plugin
├─ .github/                 issue templates (epic, story, bug, chore), PR template, release, dependabot
├─ release-please-config.json  one release package per plugin (tags `<plugin>-vX.Y.Z`)
├─ scripts/labels.sh        creates the label set
├─ scripts/protect-branches.sh  protects main (PR only)
├─ scripts/check-setup.sh   checks setup is complete (run locally)
└─ plugins/
   ├─ discord/              plugin
   │  ├─ .claude-plugin/plugin.json
   │  ├─ skills/setup/      SKILL.md: /discord:setup (writes .claude/discord.toml)
   │  └─ skills/summary/    SKILL.md and post.py: /discord:summary
   ├─ agent/                skills/setup/: /agent:setup
   └─ project/              skills/setup/, update/, check/, summary/: /project:setup, :update, :check, :summary
```
