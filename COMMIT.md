# Commits, branches, PRs and releases

## Branches
- Never push to `main`.
- One branch per open issue: `type/N-short-name` (`feat/12-log-a-set`).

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
