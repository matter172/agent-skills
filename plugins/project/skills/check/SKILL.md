---
name: check
description: Explore the current local repo and list the open or standing questions the person must answer before work moves on, reported in chat. Use when the user runs /project:check, or asks what is open, undecided or waiting on them in this repo.
---

# /project:check

`/project:check` explores the current local repo (no GitHub needed) and lists every question the person must answer before work moves on. Read-only: changes nothing.

## Steps

1. **Explore the local repo:** README (placeholders, Planned/Later items), `project.yml`, `SETUP.md`, `FEATURES.md`, `STACK.md`, rule files (AGENTS.md, CLAUDE.md, other root `*.md`), `.temp/` drafts and reviews, `.github/` (templates, workflows), plugin or source folders, manifests, `.gitignore`, and `git status` / `git log`.
2. **Find what is open:**
   - Questions already written down and not answered (e.g. "Questions for the person", "Open questions" in `.temp/` or docs).
   - Template leftovers: `<...>` placeholders (outside issue/PR templates; skip ones inside code blocks, format examples or naming patterns such as `Done: <what was finished>` or `<type>/<issue#>-<slug>`: those are meant to stay), a `SETUP.md` still present (setup not finished), sections marked "delete once set up", a missing `template` in `project.yml` (an old README **Template** line instead: suggest `/project:update`).
   - Contradictions: files or folders a doc names that do not exist, or docs that disagree with each other or with the code.
   - Undecided items: "planned", "later", "TBD", "TODO" with no decision; config still on template defaults (e.g. release type).
   - Next step blocked on the person: approvals pending (repo creation, first commit, labels), uncommitted work.
3. **Turn each into a question for the person:** one line, with the file it comes from and a recommended answer where there is a sensible one. Skip things the agent can just fix itself; list those separately as "I can fix without asking".
4. **Reply in chat, short:** numbered questions grouped by topic, most blocking first; then "I can fix without asking"; last line: counts. Nothing open: say so in one line.
