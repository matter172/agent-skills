#!/usr/bin/env bash
# Creates the project label set in the current repo. Safe to rerun (--force updates existing labels).
set -euo pipefail
cd "$(dirname "$0")/.."
command -v gh >/dev/null || { echo "gh CLI not found" >&2; exit 1; }
gh auth status >/dev/null 2>&1 || { echo "Run: gh auth login" >&2; exit 1; }

labels='epic|5319e7|Feature area; stories are its sub-issues
story|a2eeef|Feature: one thing a user can do
bug|d73a4a|Bug: something isn'"'"'t working
chore|ededed|Task: setup, tooling, upkeep
priority: high|b60205|Do first
priority: medium|fbca04|Do next
priority: low|0e8a16|Do when there is room
effort: high|1d4ed8|Story: several days
effort: medium|60a5fa|Story: a day or two
effort: low|bfdbfe|Story: a few hours'
# Only if the project kept the client feedback template (SETUP.md).
[ -f .github/ISSUE_TEMPLATE/feedback.md ] && labels+=$'\nfeedback|c2e0c6|Task: client feedback, to turn into stories or bugs'

while IFS='|' read -r name color desc; do
  gh label create "$name" --color "$color" --description "$desc" --force
done <<< "$labels"
