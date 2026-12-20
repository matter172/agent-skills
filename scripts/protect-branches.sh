#!/usr/bin/env bash
# Protects the branches of the flow set in project.yml (release.branches). Safe to rerun.
# main: changes only by PR, CI must pass (if ci.yml exists), no force push or delete, admins included.
# production / staging (2 and 3 branch): created from main if missing; no force push or delete,
#   so they only move forward to a release tag (BRANCH.md).
# Needs a public repo, or GitHub Pro for a private one.
set -euo pipefail
cd "$(dirname "$0")/.."
command -v gh >/dev/null || { echo "gh CLI not found" >&2; exit 1; }
gh auth status >/dev/null 2>&1 || { echo "Run: gh auth login" >&2; exit 1; }

flow=$(grep -E '^\s*branches:' project.yml | head -1 | sed -E 's/^\s*branches:\s*//; s/\s+#.*$//')
case "$flow" in
  single) extra=() ;;
  2) extra=(production) ;;
  3) extra=(staging production) ;;
  *) echo "Set release.branches in project.yml first (single, 2 or 3)" >&2; exit 1 ;;
esac
repo=$(gh repo view --json nameWithOwner -q .nameWithOwner)

checks=null
[ -f .github/workflows/ci.yml ] && checks='{"strict":true,"contexts":["check"]}'
gh api -X PUT "repos/$repo/branches/main/protection" --input - >/dev/null <<JSON
{"required_status_checks":$checks,"enforce_admins":true,
 "required_pull_request_reviews":{"required_approving_review_count":0},
 "restrictions":null,"allow_force_pushes":false,"allow_deletions":false}
JSON
echo "✓ main"

for b in "${extra[@]}"; do
  if ! gh api "repos/$repo/branches/$b" >/dev/null 2>&1; then
    sha=$(gh api "repos/$repo/git/ref/heads/main" -q .object.sha)
    gh api "repos/$repo/git/refs" -f ref="refs/heads/$b" -f sha="$sha" >/dev/null
  fi
  gh api -X PUT "repos/$repo/branches/$b/protection" --input - >/dev/null <<JSON
{"required_status_checks":null,"enforce_admins":true,"required_pull_request_reviews":null,
 "restrictions":null,"allow_force_pushes":false,"allow_deletions":false}
JSON
  echo "✓ $b"
done
