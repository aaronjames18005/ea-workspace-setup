---
name: ea-workspace-setup
description: Build a complete Claude Code executive-assistant workspace in any folder. Use when the user asks to set up an executive assistant, EA workspace, personal assistant "brain" or second brain, or wants to reproduce the "EA demo" setup. Creates CLAUDE.md, context files, rules, a keyless research skill and sub-agent, and a local git repo. No API keys, accounts or paid services required.
---

# Executive assistant workspace setup

Create a self-contained Claude Code workspace that acts as a personal executive assistant. Context, decisions, projects and reusable procedures live in plain Markdown. Research uses a free, keyless script, so no Perplexity key or any paid API is needed.

## When to use

- The user asks to set up an executive assistant, EA workspace, personal assistant brain or second brain.
- The user wants to reproduce the `EA demo` setup in a new folder or on a new machine.
- The user wants to add this structure to an existing project.

## What gets created

```
<destination>/
├── CLAUDE.md                          short brain; points to everything else
├── me.md                              who the user is
├── work.md                            work and school context
├── team.md                            key people
├── contexts/
│   ├── current-priorities.md
│   └── goals-and-milestones.md
├── decisions/log.md
├── projects/
│   ├── research/                      research reports land here
│   └── <project>/README.md            one folder per active project
├── references/                        SOPs and source material
├── templates/
│   ├── ea-onboarding-prompt.md        the interview prompt, reusable
│   ├── example-reference.md
│   └── session-summary.md
├── archives/
├── scripts/free_research.py           DuckDuckGo Lite + Jina Reader, no key
├── .env                               reserved for future keys, git-ignored
├── .gitignore
└── .claude/
    ├── rules/communication-style.md
    ├── skills/research/SKILL.md       deep research procedure
    └── agents/research-agent.md       quick research sub-agent (haiku)
```

## Procedure

### 1. Pick the destination

Use the folder the user names. If none is named, default to `$HOME/Desktop/EA demo`. If that folder already has files, do not overwrite them; ask before replacing anything.

### 2. Copy the template

This skill's `template/` directory is an exact copy of the finished workspace. Copy its contents into the destination, creating the destination if needed:

```
cp -R "<this skill's directory>/template/." "<destination>/"
```

Preserve hidden files (`.env`, `.gitignore`, `.claude/`). Copy only files that are missing when working inside an existing folder.

### 3. Interview the user

Use `templates/ea-onboarding-prompt.md` as the question set. Work through six sections and do not move on until there is enough to fill each one. If the user does not know an answer, they can say "skip" and a clear placeholder stays in place.

1. About me: name, role, time zone, background, working hours, how they like to receive information.
2. Work: what they do, organisation, responsibilities, current systems, where files live.
3. Team: key people, their roles, how the user works with them.
4. Priorities, goals and projects: what matters now, current goals, active projects, what is urgent.
5. Communication preferences: tone, format, length, internal versus external voice.
6. Help wanted: recurring tasks that eat time, what they would hand off first, workflows to automate or templatise.

If the user has already supplied context in the conversation, use it instead of re-asking. Skip the interview entirely for a straight reproduction.

### 4. Tailor the defaults

Replace every `[Add ...]`, `[Fill in: ...]` and `[Name, role, ...]` placeholder with the interview answers. If a section is genuinely unknown, keep the placeholder rather than inventing a fact.

The bundled template carries defaults for a class 9 teacher in India who works in English. When those are not the user's circumstances, update:

- `me.md` and `work.md` (role, location, time zone, curriculum)
- `CLAUDE.md` (the "Who you are" section and top priority)
- `contexts/current-priorities.md` and `contexts/goals-and-milestones.md`
- `projects/teaching-class-9/README.md` (rename the folder if the project is different)
- `.claude/rules/communication-style.md` (language and audience)

Keep `CLAUDE.md` under 200 lines. Point to other files rather than copying their content.

### 5. Check the tooling

Run `claude --version` and `code --version`. If either is missing, tell the user plainly what is missing and that it needs installing; do not invent an install command for Claude Code.

For VS Code on macOS with Homebrew:

```
brew install --cask visual-studio-code
code --install-extension anthropic.claude-code --force
code "<destination>"
```

Only install tools that are actually missing.

### 6. Verify the free research stack

From the workspace root:

```
python3 scripts/free_research.py "test query" --results 3 --pages 1
```

It should print search results and page text. No key, account or card is involved. If it fails, check the network connection; do not ask the user for an API key.

Research workflow for the finished workspace:

- Deep research: follow `.claude/skills/research/SKILL.md` and save reports to `projects/research/YYYY-MM-DD-topic.md`.
- Quick research: delegate to the `research-agent` sub-agent.

### 7. Initialise local git

```
git -C "<destination>" init
git -C "<destination>" add -A
git -C "<destination>" check-ignore -v .env
git -C "<destination>" commit -m "Initial executive assistant workspace"
```

Confirm `.env` is ignored before committing. Never push, publish or upload the folder without explicit permission.

### 8. Report back

Give the absolute destination path, list what was created, and name any remaining placeholders. State that research needs no API key. If tooling was missing, say exactly what the user still needs to install.

## Rules

- Do not ask for API keys, passwords or one-time codes. This setup needs none.
- Do not invent facts to fill placeholders.
- Do not publish the workspace online without explicit permission.
- Do not overwrite files the user has already edited.
- Write everything in the user's preferred language (English by default in this template).
