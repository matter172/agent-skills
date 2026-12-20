# Issue tracking

GitHub Issues only, no GitHub Projects.

## Issues
- **Epics:** one parent issue per feature area, type Feature, label `epic`, title in UPPERCASE ("LOGGING"). Stories attach as sub-issues so the epic shows progress. Epics never go into sprints.
- **Stories:** one issue each, type Feature, label `story`, title as a lowercase user story ("as a <user>, i can ..."), with an Acceptance criteria checklist. When creating one, check for stories it depends on and add them with GitHub's "Blocked by", only when the blocker is in the same sprint. Check again when a story moves into a sprint.
- **Bugs:** type Bug, label `bug`, title naming the problem. Can attach to an epic as a sub-issue and go into a sprint like a story. Reproduce it by hand before fixing.
- **Chores:** type Task, label `chore` (setup, tooling, upkeep).
- **Drafts:** written in `.temp/` first, never committed.
- **Templates:** one per kind in `.github/ISSUE_TEMPLATE` (epic, story, bug, chore). Blank issues are off.

## Types, labels and priority
- **Types:** GitHub's issue types, Feature / Bug / Task, set on every issue.
- **Labels:** `epic`, `story`, `bug`, `chore`, plus priority and effort. Created by `scripts/labels.sh`. No status labels: a linked branch or PR shows work in progress; GitHub's "Blocked by" relationship shows a block (a comment if the blocker is outside GitHub).
- **Priority:** one label on every epic, story and bug: `priority: high` / `priority: medium` / `priority: low`. The issue templates add `priority: medium`; change it when the issue is created.
- **Effort:** one label on every story, an estimate, not a date: `effort: low` (a few hours) / `effort: medium` (a day or two) / `effort: high` (several days; consider splitting the story). The story template adds `effort: medium`. (GitHub's Priority field needs an org or Projects, so it isn't used.)

## Sprints
- **Backlog:** open stories and bugs with no milestone; filter by priority label, high first. Versions are not labels: a release holds whatever is merged when it's cut (see [COMMIT.md](COMMIT.md)).
- **Sprints:** 1-week milestones (`Sprint 1`, `Sprint 2`, ...), Monday start.
- **Done:** PR merged and issue closed. Close an epic by hand once all its sub-issues are closed; reopen it if a story is added or reopened later.
- **End of sprint:** try it yourself in a real project, file feedback as new issues.
