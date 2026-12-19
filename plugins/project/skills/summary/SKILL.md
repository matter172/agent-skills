---
name: summary
description: Summarize the open epics and their open sub-issues (stories, bugs, tasks) per sprint, with links to everything, reported in chat. Use when the user runs /project:summary, or asks what is open in the sprint or on the epics.
---

# /project:summary

`/project:summary` lists what is open in the current repo's GitHub issues, grouped by sprint and then by epic. Read-only: changes nothing.

## Steps

1. **Get the repo:** `gh repo view --json nameWithOwner`.
2. **Get open issues:** `gh issue list --state open --limit 200 --json number,title,url,issueType,labels,milestone`, plus each open epic's sub-issues (GraphQL `subIssues`; epic = label `epic`).
3. **Group:** by milestone (sprint), in milestone order, with its dates from the milestone description or due date; issues with no milestone last under "No sprint". Within a sprint, by parent epic; issues with no epic under "No epic". List only open issues; epics are headings, never items (they have no sprint); skip epics with nothing open in that sprint.
4. **Type:** from the issue type or label: `story`, `bug`, `task` (chore).
5. **Reply in chat** in this layout, every sprint, epic and issue a Markdown link, no buttons, no done items:
   ```
   **[Sprint 1](<milestone url>) (2026-12-19 to 2026-12-27)**
   Epic: [AREA #N](<epic url>)
   - bug - [#N title](<issue url>)
   - story - [#N title](<issue url>)
   ```
   Nothing open: say so in one line.
