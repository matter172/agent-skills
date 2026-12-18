# agent-skills

**Name:** a collection of my own agent skills, each one a Claude Code plugin you install separately.

**Pitch:** One repo and one marketplace for the small tools I build for coding agents. Each plugin lives in its own folder under `plugins/`, has its own version, and is switched on per project, so you take only the ones you want.

**Type:** portfolio (own tools, Claude Code plugins). Client and first user: me.

**Template:** v0.1.0

## Plugins
| Plugin | Commands | Status |
|---|---|---|
| `discord` | `/discord:setup`, `/discord:summary` | Planned (first plugin) |
| `agent` | `/agent:setup` | Skill written, not yet a plugin |
| `project` | `/project:setup`, `/project:update`, `/project:check` | Skills written, not yet a plugin |

### discord: GitHub issues and PRs to Discord
For a small team that tracks work on GitHub but talks on Discord. Replaces pasting issue links and chasing people for answers by hand. `/discord:summary <url>` posts one summary of an issue, PR or milestone, then pings each person once with only the questions they still need to answer.

Planned features (full list: the repo's epics on GitHub, to be created):
- `/discord:setup`: required once per project; writes `.claude/discord.toml` (GitHub login → Discord user ID) and adds it to the project's root `.gitignore`; writes a committed sample `.claude/discord.example.toml` for teammates to copy; checks that `DISCORD_WEBHOOK_URL` is set
- `/discord:summary <issue, PR or milestone URL> [note]`: one summary embed, no ping; refuses to run until setup is done
- Unanswered questions from the body and comments, grouped per person, one ping each
- Colour-coded embeds by kind: issue green, PR blue, milestone amber, question pink
- `preview` mode: show the payloads without posting
- Webhook read from the `DISCORD_WEBHOOK_URL` environment variable (required), never printed or committed
- Later: edit an earlier post instead of reposting; support for other agents (Codex)

### agent: system instructions from a repo
`/agent:setup [path] [role]` explores a repo or folder (README, rule files, `.github/`, manifests, tree, git state) and writes system instructions for an agent working on it to `.temp/agent-si.md`: source of truth, project shape, state, job, how to work, what to ask first, open questions. It changes nothing else.

### project: start and update projects from the template
Uses the latest tag of [`matter172/project-template`](https://github.com/matter172/project-template).
- `/project:setup [name] [idea]`: asks questions until the idea is clear enough to fill the README, then (after a yes) creates the repo from the latest template, fills the README and its **Template** tag; always asks owner, repo name, visibility and folder (no defaults). Writing the bot's SI is a separate step: `/agent:setup`
- `/project:update [path]`: compares the project's template tag (or, for a legacy project, its files) with the latest template, writes a change list to `.temp/template-update.md` (add / update / migrate / conflict), and changes nothing until approved; then applies it on a new branch, keeping the project's own content
- `/project:check`: explores the current local repo (README, rule files, `.temp/` drafts, `.github/`, plugins, git state) and lists the open questions you must answer before work moves on, with a recommended answer each; read-only

## Planned stack
- **Plugins:** Claude Code plugins (`SKILL.md`); this repo is their marketplace (`.claude-plugin/marketplace.json`)
- **Scripts:** Python 3, standard library only
- **Data (discord):** `gh` CLI for issues, PRs and milestones; Discord webhook for posting
- **Dev tools:** ruff (lint + format), mypy (typecheck). No automated tests: skills are checked by hand in a real project
- **Hosting:** none; installed from this GitHub repo

## Install
```
/plugin marketplace add matter172/agent-skills
/plugin install discord@agent-skills
```

## Layout
```
agent-skills/               the repo
├─ README.md                this file: pitch, plugins, stack, status
├─ AGENTS.md                rules for AI agents (short version of the rule files)
├─ CLAUDE.md                loads AGENTS.md for Claude Code
├─ ISSUE_TRACKING.md        rules: issues, labels, sprints
├─ COMMIT.md                rules: branches, commits, PRs, versioning, release
├─ DESIGN.md                rules: design file and design stories (no screens here)
├─ DOCUMENTATION.md         rules: which doc holds what
├─ .gitignore               ignores .temp/
├─ .temp/                   drafts of epics, stories, issues (never committed)
├─ .claude-plugin/          marketplace.json: lists every plugin (planned)
├─ .github/                 issue templates, PR template, release
├─ release-please-config.json  one release package per plugin (tags `<plugin>-vX.Y.Z`)
├─ scripts/labels.sh        creates the label set
└─ plugins/
   ├─ discord/              skill copied in (skills/summary/); plugin files still planned
   │  ├─ .claude-plugin/plugin.json
   │  ├─ skills/setup/      SKILL.md: /discord:setup
   │  └─ skills/summary/    SKILL.md and summary.py: /discord:summary
   ├─ agent/                skills/setup/: /agent:setup (plugin.json still planned)
   └─ project/              skills/setup/, update/, check/: /project:setup, :update, :check (plugin.json still planned)
```

## Status
2026-12-19: repo created from the project template as `discord-gh-skill`, then widened to `agent-skills` so more plugins can live here; `discord` is the first. The working skill was copied as-is into `plugins/discord/skills/summary/` (`SKILL.md`, `post.py`; `users.json` git-ignored); the original stays in `~/.claude/skills/discord`. Stories turn it into the plugin (`plugin.json`, `/discord:setup`, `summary.py`). GitHub repo `matter172/agent-skills` created (public, empty, nothing pushed).

**Next step:** first commit and push (needs your OK), labels and Sprint 1, then draft epics and stories in `.temp/`.

---

## Using this template
<Delete this section once the project is set up.>

A reusable setup taken from Repcarry. Works for any project with a client (or yourself as client), one repo and a release. The template is the repo's starting structure.

### Apply it (about 1 hour)
1. Either press **Use this template** on GitHub (fresh history), or copy this folder (hidden files too), rename it, `git init` and push it as a new repo. First commit: `chore: add project template`. Set **Template** to the template tag used.
2. Fill in this README. Replace every `<...>`.
3. `bash scripts/labels.sh` (needs `gh auth login`).
4. Create milestones `Sprint 1`, `Sprint 2`, ... (1 week each, Monday start).
5. Turn the client's feature list into epics and stories: draft in `.temp/`, then create on GitHub. Attach stories to their epic as sub-issues.
6. Agents (optional): install the ponytail and mattpocock/skills plugins yourself, then run `/setup-matt-pocock-skills` once (answers: GitHub Issues, the labels in `scripts/labels.sh`, docs in the repo root). Review ponytail's hooks before trusting them.
7. Set up releases: fill in `.github/workflows/release.yml` (release type) and turn on Settings > Actions > General > "Allow GitHub Actions to create and approve pull requests".

### What changes per project
| Part | Fixed | Changes |
|---|---|---|
| Tracking | GitHub Issues, epics, sub-issues, weekly milestones | Epic areas |
| Git | Branch per issue, Conventional Commits, PR with `Closes #N` | Commit scopes |
| Design | One file, one page per stage | Tool (Lunacy, Figma) |
| Release | SemVer from commits, release PR, tag `v*` | Release type, store or host |

### Changelog
- 2026-12-19: one repo per project: the template is the repo itself. `repo/` flattened into the root; planning folder and nested repos dropped.
- 2026-12-19: stories with a screen run their E2E flow locally with automated screen recording; the recording is attached to the PR.
- 2026-12-19: `AGENTS.md`, `CLAUDE.md` and `.claude/settings.json` added to `repo/`; repos use the ponytail and mattpocock/skills plugins.
- 2026-12-19: testing rules moved out of `COMMIT.md` into `TESTING.md`, with test levels, tools and commands.
- 2026-12-19: `v1`/`v2` labels removed; versions come from Conventional Commits via release-please (`release.yml`).
- 2026-12-19: retros and `docs/` removed.
- 2026-12-19: phases and `docs/plan.md` removed; work runs as agile 1-week sprints.
- 2026-12-19: `HOW-TO-USE.md` merged into this README.
- 2026-12-19: workflow rules moved out of `docs/plan.md` into rule files at the root: `ISSUE_TRACKING.md`, `COMMIT.md`, `DESIGN.md`, `DOCUMENTATION.md`.
