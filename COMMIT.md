# Commits, PRs and releases

Branches: see [BRANCH.md](BRANCH.md).

## Commits
- Conventional Commits: `type(scope): summary`.
- Atomic: one working change each.
- `Refs #N` in the body.

## Pull requests
- One per branch, with `Closes #N`.
- Reviewed by hand before merge. Agents merge only when the person specifically asks in that request; never approve or release.
- Done = merged and issue closed.

## Versioning
- One version per plugin (`plugins/<name>/`), each with its own `plugin.json` version and `CHANGELOG.md`.
- Semantic versioning, decided by commit type (only commits touching that plugin's folder count):
  - `fix:` → patch (0.3.0 → 0.3.1)
  - `feat:` → minor (0.3.1 → 0.4.0)
  - `feat!:` or a `BREAKING CHANGE:` footer → major
  - `chore:`, `docs:`, `test:`... → no release
- Stay on `0.x` until the MVP is in real use; then add the footer `Release-As: 1.0.0` to a commit.
- Never edit the version or `CHANGELOG.md` by hand.

## Release
- `.github/workflows/release.yml` (release-please, manifest mode: `release-please-config.json`, `.release-please-manifest.json`) keeps one release PR open per changed plugin.
- Release when ready by reviewing and merging that PR: it tags `<plugin>-vX.Y.Z` (`discord-v0.1.0`), bumps that plugin's `plugin.json` and creates the GitHub Release.

## Tagging mode
Set as `release.tags` in `project.yml`; change only when the project's parts start shipping separately.

| Mode | Tags | For |
|---|---|---|
| Single | `vX.Y.Z` | One thing ships: one app, site or package. The default. |
| Manifest | `{component}-vX.Y.Z` per part (`discord-v1.1.0`, `project-v1.0.0`) | Several parts in one repo that ship on their own schedules |

This repo uses manifest mode: each plugin is a part.
- Each part is a folder (`plugins/<name>/`) with its own version, `CHANGELOG.md`, release PR and GitHub Release.
- A commit belongs to the part whose folder it changes (not its scope). Keep commits to one part.
- `release-please-config.json` lists one package per plugin (component = plugin name); `.release-please-manifest.json` holds each plugin's version; `release.yml` uses `config-file` and `manifest-file`, and `project.yml` has `release.type: manifest`.
- Release jobs read per-part outputs (`plugins/discord--release_created`, `plugins/discord--tag_name`) instead of `release_created` and `tag_name`.
