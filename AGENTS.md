# Agent rules

For any AI agent working in this repo (Claude Code, Codex, Cursor, Copilot...).
These rules win over any skill, plugin or default habit.
Full rules are in the repo root: `ISSUE_TRACKING.md`, `BRANCH.md`, `COMMIT.md`, `DOCUMENTATION.md`.

## Before you start
- Never edit `template` in `project.yml` or `TEMPLATE_VERSION.md` except when bringing in a template update.
- Work only on an open GitHub issue. No issue, no code: draft one in `.temp/` and ask.
- Read the issue's Acceptance criteria checklist. That is the scope; nothing more.
- Write the smallest change that meets them.
- Keep `FEATURES.md` (implemented or in progress only) and `STACK.md` (in use only) current in the same PR. Planned work stays in issues.

## Branches and commits
- Never push to `main` (`scripts/protect-branches.sh` protects it: PR only). One branch per issue: `type/N-short-name` (`feat/12-log-a-set`).
- The project's branches and tagging are in `project.yml` (rules in `BRANCH.md`, `COMMIT.md`). Work lands only in `main`. Merged branches are deleted.
- Conventional Commits: `type(scope): summary`, with `Refs #N` in the body.
- Atomic commits: one working change each.
- `fix:` = patch, `feat:` = minor, `feat!:` / `BREAKING CHANGE:` = major. Pick the type honestly; it sets the version.
- Never edit the version or `CHANGELOG.md` by hand. Tags are per plugin (`<plugin>-vX.Y.Z`, manifest mode in `COMMIT.md`): keep each commit to one plugin.

## Checking
- No automated tests: skills are checked by running them by hand in a real project. Say in the PR what you ran and what happened.
- Python changes: run `ruff check` and `mypy` before saying you're done.

## Pull requests
- One PR per branch, using the PR template, with `Closes #N`.
- Merge a PR only when the person specifically asks for it in that request. Never approve or release.

## Issues
- GitHub Issues only, no GitHub Projects.
- Issue types: Feature (epics, stories), Bug, Task (chores).
- Epics: UPPERCASE title, type Feature, label `epic`; stories attach as sub-issues. An epic is closed by hand once all its sub-issues are closed; when you close an epic's last sub-issue, say so, and close the epic only when asked.
- Stories: type Feature, label `story`, lowercase user-story title ("as a <user>, i can ..."), with an Acceptance criteria checklist.
- When creating a story, check for blockers and add them with "Blocked by", only those in the same sprint. Check again when a story moves into a sprint.
- Labels: `epic`, `story`, `bug`, `chore`, one of `priority: high` / `priority: medium` / `priority: low` on every epic, story and bug, and one of `effort: low` / `effort: medium` / `effort: high` on every story. No status or version labels: link the branch/PR; mark blocks with "Blocked by".
- Use the issue template for each kind (`.github/ISSUE_TEMPLATE`: epic, story, bug, chore). They add `priority: medium` (and `effort: medium` on stories); set the real values.
- Draft in `.temp/` first. Create, edit or close issues on GitHub only when asked.

## Never commit
- `.temp/` drafts, secrets or `.env` files (`.gitignore` covers the usual paths; check `git status` for others).
