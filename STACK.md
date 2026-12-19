# Stack

What the project runs on now: only what is in use. Ideas and options being weighed go in an issue, not here.

| Part | Choice | Why |
|---|---|---|
| Plugins | Claude Code plugins (`SKILL.md`); this repo is their marketplace (`.claude-plugin/marketplace.json`) | Claude Code only; each plugin installs on its own |
| Scripts | Python 3.11+, standard library only (`tomllib` reads TOML) | Nothing to install for people using the plugins |
| Data (discord) | `gh` CLI for issues, PRs and milestones; Discord webhook for posting | Uses the GitHub sign-in people already have; a webhook needs no bot |
| Dev tools | ruff (lint + format), mypy (typecheck), in a git-ignored `.venv/` (`python -m venv .venv`, then `.venv/Scripts/pip install ruff mypy`) | Catch Python mistakes without automated tests; skills are checked by hand in a real project |
| Releases | release-please, manifest mode, one version per plugin | Plugins ship on their own schedules |
| Hosting | none; installed from this GitHub repo | |

Add or change a row in the PR that adds, swaps or removes a framework, database, host or service.
