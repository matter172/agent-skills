---
name: update
description: Bring an existing project up to the latest project template (matter172/project-template), migrating its own content from the old (legacy) template into the new one. Lists every change and waits for approval before editing. Use when the user runs /project:update, or asks to update or migrate a project to the latest template.
---

# /project:update

`/project:update [path]` moves the project (default: current folder) onto the **latest** template tag, keeping the project's own content. Nothing changes until the user approves the list.

Template: `matter172/project-template`. Latest = highest `vX.Y.Z` tag from `git ls-remote --tags --refs --sort=-v:refname https://github.com/matter172/project-template.git`.

## Steps

1. **Uncommitted changes?** Say so and stop until the person commits or stashes them.
2. **Find both versions.** Old = `template` in `project.yml`; older projects (before template v0.3.0) keep it in the README **Template** line instead. Neither (legacy project): say so, then guess it: for each template tag, count the lines that differ between the template files and the project's files; the tag with the fewest is the old version. Say which tag you picked. Already on the latest tag: say so in one line and stop.
3. **Get the template change:** clone the template to a temp folder outside the project; `git diff <old>..<latest>` (legacy: use the guessed tag). Read the changelog for the versions in between in the template's `TEMPLATE_VERSION.md` (README Changelog for tags before v0.3.0).
4. **Sort every difference:**
   - **Template change to bring in:** new files, new or changed rules, renamed sections, workflow updates.
   - **Project content to keep:** filled-in README fields, the project's own rules, stack, layout, status, release settings. Move it into the new structure where sections moved or were renamed; never drop it.
   - **Conflict:** the project edited something the template also changed. Never pick silently; list both and recommend one.
5. **Write the plan** to `.temp/template-update.md`: old → new tag (legacy: mark the old tag as guessed so the person can correct it), changelog summary, then one line per file: `add` / `update` / `remove` / `rename` / `migrate` (what content moves where) / `conflict` (both sides, recommendation) / `no change`. Show it in chat, short.
6. **Ask for approval** and wait. The user may approve all, some lines, or change conflicts. Do nothing else until then.
7. **Apply only what was approved**, on a new branch, never on `main`: `chore/<N>-template-<latest>` with an open issue; no issue yet: draft one in `.temp/` and ask first (no branch without an issue). Set `template` in `project.yml` to the latest tag (creating `project.yml` from the template if the project has none, and removing an old README **Template** line). Do not commit, push or open a PR unless asked.
8. **Reply:** what changed, what was skipped and why, anything left for the user (for example rule changes that need their OK, a new workflow setting on GitHub).
