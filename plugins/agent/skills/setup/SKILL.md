---
name: setup
description: Explore a repo or folder and write system instructions (SI) for an agent that will work on it. Use when the user runs /agent:setup [path], or asks to read a project and write or update an agent's system instructions for it.
---

# /agent:setup

`/agent:setup [path] [role]` reads a repo or folder (default: the current one) and writes the system instructions an agent needs to work on it (default role: project manager). Read-only on the project: the only file it writes is the SI draft.

## Steps

1. **Explore, top down:** README, AGENTS.md / CLAUDE.md, other rule files (`*.md` at the root, `docs/`), `.github/` (templates, workflows), manifests (`package.json`, `pyproject.toml`, `*.csproj`, `.claude-plugin/`...), the folder tree (depth 3, skip `node_modules`, `.git`, build output), and `git log --oneline -20` / `git status`. Skim code only to confirm the stack. **Never open secrets:** skip `.env*`, keys (`*.pem`, `*.key`, `id_*`), credential and token files, and `.claude/settings.local.json`; note only that they exist.
2. **Note facts, not guesses:** what it is, stack, layout, how to build/test/release, rules already written down, current state (branch, commits, open work, leftovers like template placeholders). Anything unclear goes into "Open questions", not into the SI as fact.
3. **Ask how the person works** when it isn't known from the folder or the chat: 2 or 3 short questions in one message (language, units / currency / time zone, how they like work reported or approved), then wait.
4. **Write the SI** to `.temp/agent-si.md` in the explored folder (or the path given). First check `.temp/` is git-ignored there (`git check-ignore -q .temp/agent-si.md`); if it isn't, ask before writing. **Already have an SI** (the file exists, or the person points to one): read it, then show the changes you propose (add / change / remove, section by section, with why) and wait for a yes before writing; never overwrite without it. Plain Markdown that any agent can use (Claude Code, Codex, a bot): no app-specific tool names or settings. Sections, short bullets, under about 5 KB:
   - `# <Name> — <role> for <project>`: one-paragraph who and what, working folder
   - `## Source of truth`: which files are the rules; "when this note and the files disagree, the files win"
   - `## Project shape`: stack, layout, commands
   - `## State (<today's date>)`: where things stand, what is unfinished
   - `## Your job`: what the agent does for this role
   - `## How you work`: the person's language, units, preferences, from step 3
   - `## Ask the person first before`: anything outward-facing or hard to undo (pushing, publishing, creating issues, deleting, spending money, writing outside the folder)
   - `## Open questions`: what the files did not answer
5. **Reply** in a few lines: where the SI was written, what it is based on, the open questions. Never apply it to an agent's settings yourself; the person does that.
