---
name: setup
description: Set up a new project from the latest project template (matter172/project-template), flesh out the idea with questions first, and fill in the README. Use when the user runs /project:setup, or asks to start a new project from the template.
---

# /project:setup

`/project:setup [name] [idea]` creates a project from the **latest** template. A general idea of the project is required first, so the README (and later the bot's SI from `/agent:setup`) is right.

Template: `matter172/project-template` (Stencil's repo). Latest = highest `vX.Y.Z` tag from `git ls-remote --tags --refs --sort=-v:refname https://github.com/matter172/project-template.git`; never an older tag, never a local copy.

## Steps

1. **Idea first.** No idea given, or too thin to fill the README: ask the questions below in one message and wait. Ask only what is still unknown, except the always-ask line, which is asked every time.
   - What does it do, in one or two lines? Who is it for, and what does it replace?
   - Type: portfolio, client or product? Who is the client and first user?
   - Main features for the MVP; what comes later?
   - Has screens? (decides design stories)
   - Stack preferences or limits (language, database, hosting, budget)?
   - **Always ask, every time, no defaults:** GitHub owner, repo name, public or private, and the local folder to create it in. Different users and project types differ (portfolio vs client work); never assume.
   Repeat with follow-ups until every README `<...>` can be filled. Then show a short summary of the idea and get a yes.
2. **Find the latest template tag** (above). Say which one.
3. **Ask before creating anything outward-facing:** show the repo name, visibility and folder, and wait for a yes. Ask which way, both work:
   - **GitHub template:** `gh repo create <owner>/<name> --template matter172/project-template --<public|private> --clone` in the chosen folder. This copies the template's default branch; if it is ahead of the latest tag, replace the files with the tag's (`git archive` from a temp clone) and say so.
   - **Copy:** shallow-clone the tag (`git clone --depth 1 --branch <tag>`) to a temp folder, copy its files (hidden ones too, not `.git`) into the chosen folder, `git init`, then `gh repo create <owner>/<name> --<public|private> --source . --remote origin` (no push).
4. **Fill the README:** every `<...>` from the answers (name, pitch, layout folders). Leave `template` in `project.yml` as it came: it records the tag the project started from. Leave `SETUP.md` in place (it is the setup checklist); it is deleted once every box is ticked.
5. **Leave the rest to `SETUP.md`:** do not fill `project.yml`, run `scripts/labels.sh`, create milestones or issues, or commit, unless the user says so in this run.
6. **Reply** in a few lines: repo link and folder, template tag, what was filled, what is left (the rest of `SETUP.md`: `project.yml`, labels, milestones, epics, first commit, then deleting `SETUP.md`). Next step: run `/agent:setup` in the new folder to write the SI for the bot that will run it (separate plugin, separate step).
