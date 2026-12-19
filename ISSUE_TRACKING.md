# Issue tracking

GitHub Issues only, no GitHub Projects.

## Issues
- **Epics:** one parent issue per feature area, label `epic`, title in UPPERCASE ("LOGGING"). Stories attach as sub-issues so the epic shows progress. Epics never go into sprints.
- **Stories:** one issue each, title as a lowercase user story ("as a <user>, i can ..."), with an Acceptance criteria checklist.
- **Bugs:** label `bug`; reproduce it by hand before fixing.
- **Drafts:** written in `.temp/` first, never committed.

## Labels and priority
- **Labels:** status `in progress` / `blocked`; type `story` / `bug` / `chore`. Created by `scripts/labels.sh`.
- **Priority:** GitHub's Priority field (Urgent / High / Medium / Low) on every epic and story.

## Sprints
- **Backlog:** open stories with no milestone, ordered by Priority. Versions are not labels: a release holds whatever is merged when it's cut (see [COMMIT.md](COMMIT.md)).
- **Sprints:** 1-week milestones (`Sprint 1`, `Sprint 2`, ...), Monday start.
- **Done:** PR merged and issue closed.
- **End of sprint:** try it yourself in a real project, file feedback as new issues.
