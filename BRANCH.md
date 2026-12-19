# Branches

## Always
- One branch per issue, `type/N-short-name` (`feat/12-log-a-set`), from `main`, merged by PR, then deleted.
- Work and fixes land in `main` first. Never commit or PR into any other long-lived branch.
- release-please tags each plugin's release `<plugin>-vX.Y.Z` on `main`. No `develop` or `hotfix/*`.

## Pick a flow
Start with single branch; move up when going live needs a gate. Set it as `release.branches` in `project.yml`.

| Release | Branches | Goes live | For |
|---|---|---|---|
| Single branch | `main` | Each release tag | Myself, or a client with one live site/app. The default. |
| 2 branch | `main` → `production` | `production` moves to a tag when ready | Going live is decided elsewhere (app store review) |
| 3 branch | `main` → `staging` → `production` | `staging`, then `production`, fast-forward to the tag | A client signs off on staging first, or dev / UAT / prod |

Single branch is GitHub Flow; 2 and 3 branch are GitLab Flow.
