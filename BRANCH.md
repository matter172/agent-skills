# Branches

## Always
- One branch per issue, `type/N-short-name` (`feat/12-log-a-set`), from `main`, merged by PR, then deleted.
- Work and fixes land in `main` first. Never commit or PR into any other long-lived branch.
- release-please tags each plugin's release `<plugin>-vX.Y.Z` on `main`. No `develop` or `hotfix/*`.

## Pick a flow
Start simple; change when the audience changes.

| Flow | Branches | Goes live | For |
|---|---|---|---|
| GitHub Flow | `main` | Each release tag | Myself, or a client with one live site/app |
| Environment branches | `main` → `staging` → `production` | `staging`, then `production`, fast-forward to the tag | A client with sign-off, or my company (dev / UAT / prod) |
| Production branch | `main` → `production` | `production` moves to a tag when ready | Public app store (review decides go-live) |
| Release branches | `main` + `X.Y-stable` | Fixes cherry-picked from `main`, patch-tagged on the branch | Public installed software with users on old versions; only once others depend on one |

The last three are GitLab Flow variants and can be combined.

**This project:** GitHub Flow (`main` only; each plugin release is a tag).
