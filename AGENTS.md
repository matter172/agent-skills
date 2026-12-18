# Agent rules

For any AI agent working in this repo (Claude Code, Codex, Cursor, Copilot...).
These rules win over any skill, plugin or default habit.
Full rules are in the repo root: `ISSUE_TRACKING.md`, `COMMIT.md`, `DESIGN.md`, `DOCUMENTATION.md`.

## Before you start
- Work only on an open GitHub issue. No issue, no code: draft one in `.temp/` and ask.
- Read the issue's Acceptance criteria checklist. That is the scope; nothing more.
- Write the smallest change that meets them.

## Branches and commits
- Never push to `main`. One branch per issue: `type/N-short-name` (`feat/12-log-a-set`).
- Conventional Commits: `type(scope): summary`, with `Refs #N` in the body.
- Atomic commits: one working change each.
- `fix:` = patch, `feat:` = minor, `feat!:` / `BREAKING CHANGE:` = major. Pick the type honestly; it sets the version.
- Never edit the version or `CHANGELOG.md` by hand.

## Checking
- No automated tests: skills are checked by running them by hand in a real project. Say in the PR what you ran and what happened.
- Python changes: run `ruff check` and `mypy` before saying you're done.

## Pull requests
- One PR per branch, using the PR template, with `Closes #N`.
- Never merge, approve or release. A person reviews and merges by hand.

## Issues
- GitHub Issues only, no GitHub Projects.
- Epics: UPPERCASE title, label `epic`; stories attach as sub-issues.
- Stories: lowercase user-story title ("as a <user>, i can ..."), with an Acceptance criteria checklist.
- Labels: `in progress`, `blocked`, `story`, `bug`, `chore`, `design`. No version labels.
- Draft in `.temp/` first. Create, edit or close issues on GitHub only when asked.

## Never commit
- `.temp/` drafts, design PNGs, secrets or `.env` files.

## Skills
Not installed by this repo (no `.claude/settings.json`); use them if you have them installed. These rules still win.
- **ponytail:** keep code minimal. Run `/ponytail-review` before opening a PR.
- **mattpocock/skills:** use `diagnosing-bugs` for bugs, `domain-modeling` and `codebase-design` for structure, `code-review` before a PR.
- Where a skill's format differs from these rules (`pr`, `to-tickets`, `implement`, `/ponytail-task-to-pr`), follow these rules.
- Don't use `retro`: this project has no retros.
