# Template version

**Version:** v0.3.0

In `project-template` this is the current version. In a project, it is the version the project started from or was last updated to: never edit it except when bringing in a template update.

## Versioning
The template is versioned by hand with git tags (`vX.Y.Z`), not by its own release workflow. The **Version** line above must always match the latest tag.
- patch: wording fixes
- minor: a new rule or file
- major: a rule change that breaks an existing project's workflow

Each change: bump **Version**, add it to the changelog below, merge, then tag `main`.

The workflows in `.github/workflows` skip their jobs while the repo is a template, so they only run in projects made from it.

## Updating a project
Diff the project's **Version** tag against the latest template tag, bring in the changes that apply, then set **Version** to the new tag.

```bash
git diff <project's version> <latest tag> -- . ':!README.md'   # run in a project-template clone
```

## Changelog
#### v0.3.0 (2026-12-19)
- `SETUP.md` added: the setup checklist, moved out of the README. Setup is done only when every placeholder is replaced and the branch flow is picked.
- `TEMPLATE_VERSION.md` added: records the template version a project is on, plus the versioning rules and changelog moved out of the README. The README's **Template** line is removed.
- `BRANCH.md` added; branch rules moved out of `COMMIT.md`. Default `main` only, merged branches deleted automatically (`gh repo edit --delete-branch-on-merge`). GitHub Flow for one environment (deploy on release tag); GitLab Flow (environment branches, production branch, release branches) for more.

#### v0.2.2 (2026-12-19)
- New stories get "Blocked by" links to their blockers in the same sprint.
- Priority labels `priority: high` / `priority: medium` / `priority: low` replace GitHub's Priority field, which personal repos don't have.

#### v0.2.1 (2026-12-19)
- `bug` label restored; bugs carry the Bug type and the `bug` label.

#### v0.2.0 (2026-12-19)
- GitHub issue types used: Feature (epics, stories), Bug, Task (chores, design). Issue templates set the type.
- Labels cut to `epic`, `story`, `chore`, `design`. `bug` replaced by the Bug type; `in progress` and `blocked` dropped (linked branch/PR and "Blocked by" instead).

#### v0.1.0 (2026-12-19)
- Template published as a GitHub template repository, versioned with git tags.
- One repo per project: the template is the repo itself. `repo/` flattened into the root; planning folder and nested repos dropped.
- Stories with a screen run their E2E flow locally with automated screen recording; the recording is attached to the PR.
- `AGENTS.md` and `CLAUDE.md` added; repos use the ponytail and mattpocock/skills plugins.
- Testing rules moved out of `COMMIT.md` into `TESTING.md`, with test levels, tools and commands.
- `v1`/`v2` labels removed; versions come from Conventional Commits via release-please (`release.yml`).
- Retros and `docs/` removed.
- Phases and `docs/plan.md` removed; work runs as agile 1-week sprints.
- `HOW-TO-USE.md` merged into the README.
- Workflow rules moved out of `docs/plan.md` into rule files at the root: `ISSUE_TRACKING.md`, `COMMIT.md`, `DESIGN.md`, `DOCUMENTATION.md`.
