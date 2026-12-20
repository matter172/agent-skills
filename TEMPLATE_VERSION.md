# Template versioning

The version is `template` in `project.yml`. In `project-template` it is the current version. In a project, it is the version the project started from or was last updated to: never edit it except when bringing in a template update.

## Versioning
The template is versioned by hand with git tags (`vX.Y.Z`), not by its own release workflow. `template` in `project.yml` must always match the latest tag.
- patch: wording fixes
- minor: a new rule or file
- major: a rule change that breaks an existing project's workflow

Each change: bump `template`, add it to the changelog below, merge, then tag `main`. A new or changed placeholder also goes in the list in `scripts/check-setup.sh`.

The workflows in `.github/workflows` skip their jobs while the repo is a template, so they only run in projects made from it.

## Updating a project
Diff the project's `template` tag against the latest template tag, bring in the changes that apply, then set `template` to the new tag.

```bash
git diff <project's version> <latest tag> -- . ':!README.md' ':!project.yml'   # run in a project-template clone
```

## Changelog
#### v0.9.0 (2026-12-20)
- `.gitignore` covers what `AGENTS.md` says never to commit: `.env` files, design PNGs in the root, E2E recordings and reports.
- Issue templates trimmed to the minimum, with `chore` and `design` templates added and blank issues turned off. Epic, story and bug templates add `priority: medium`.
- PR template checks that `FEATURES.md` and `STACK.md` are updated.
- `design_tool` can be `none`; `check-setup.sh` now only accepts lunacy, figma or none. It also fails while the sample stack steps in `ci.yml` / `release.yml` are left in.
- `scripts/protect-branches.sh` protects `main` (PR only, CI required, admins included) and, for 2 and 3 branch, `staging` / `production` (forward only), from `project.yml`. Run at the end of setup.
- Standalone: no agent plugins needed. `AGENTS.md` drops its Skills section (ponytail, mattpocock/skills) and `SETUP.md` its plugin install step; the rules work with any agent as they are.
- `close-epics.yml` removed: epics are closed and reopened by hand.
- `effort: low` / `medium` / `high` labels on stories, an estimate like priority. The story template adds `effort: medium`.
- Client feedback issue template and `feedback` label, kept only if the project has a client giving feedback (`SETUP.md` asks; `labels.sh` skips the label otherwise).
- `SETUP.md` has a licence step (no `LICENSE` means all rights reserved).
- `.github/dependabot.yml` opens a PR weekly when an action in the workflows has a new version.
- `BRANCH.md` says how to go live in 2 and 3 branch: push the release tag to `staging` / `production` by hand, fast-forward only.

#### v0.8.0 (2026-12-20)
- `FEATURES.md` is a checklist instead of a table (`- [ ]` in progress, `- [x]` done), with a choice of layouts: by major version (minor version on each line), by custom heading, by component, or flat. `SETUP.md` has the project pick one.

#### v0.7.0 (2026-12-19)
- `.github/workflows/close-epics.yml`: when an issue closes, its parent epic closes too once all the epic's sub-issues are closed. GitHub doesn't do this itself.

#### v0.6.1 (2026-12-19)
- `check-setup.sh` flags only the template's own placeholders, so a project's own `<...>` text (a `<plugin>` example) no longer fails it. It runs without CI or a release workflow; `SETUP.md` says to run it locally.

#### v0.6.0 (2026-12-19)
- `project.yml` holds the setup choices: template version, branches, tags, release type, design tool. It replaces the README's **Release** line and `TEMPLATE_VERSION.md`'s **Version** line.
- `scripts/check-setup.sh` replaces the placeholder grep: it also checks `project.yml` values and that `release.yml` matches. CI runs it. Test tools and commands stay in `TESTING.md`.

#### v0.5.0 (2026-12-19)
- `FEATURES.md` (features implemented or in progress) and `STACK.md` (stack in use) replace the README's planned features and planned stack. Planned work stays in issues.
- README's status, next step, type and client removed. A **Release** line (single / 2 / 3 branch, single / manifest tags) holds the project's choices; `BRANCH.md` and `COMMIT.md` lose their **This project:** lines. Release branches (`X.Y-stable`) dropped until a project needs them.

#### v0.4.0 (2026-12-19)
- Tagging mode in `COMMIT.md`: single (`vX.Y.Z`, default) or manifest (`{component}-vX.Y.Z` per part, release-please manifest mode). `SETUP.md` makes the project pick one, and its placeholder check now covers `COMMIT.md`.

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
