# Executive Assistant Workspace Setup

A Claude Code skill that builds a complete personal executive-assistant workspace in any folder. It reproduces the setup from the video "Turn Claude Code Into Your Executive Assistant in 27 Mins", with the Perplexity dependency replaced by a free, keyless research stack: DuckDuckGo Lite for search and Jina Reader for page text.

No API key, account or card is needed for research.

## Install

Clone this repository into your Claude Code skills directory:

```
git clone https://github.com/aaronjames18005/ea-workspace-setup.git ~/.claude/skills/ea-workspace-setup
```

Then restart Claude Code so it picks up the new skill.

## Use

In Claude Code, run `/ea-workspace-setup`, or just ask it to set up an executive assistant workspace. The skill will:

1. Ask where to put the workspace (default `~/Desktop/EA demo`).
2. Copy the bundled template into that folder.
3. Interview you in six sections, or use context you have already given, and fill the placeholders.
4. Check for Claude Code and VS Code, and install the VS Code extension if needed.
5. Verify the free research script works.
6. Initialise a local git repo with `.env` ignored.

Nothing is pushed online without your permission.

## What the workspace contains

```
CLAUDE.md                       short brain; points to everything else
me.md / work.md / team.md       who you are, your work, key people
contexts/                       current priorities, goals and milestones
decisions/log.md                dated decisions with reasoning
projects/                       one folder and README per active project
references/                     SOPs and source material
templates/                      onboarding prompt, session summary, reference example
archives/                       old material
scripts/free_research.py        keyless research script
.claude/rules/                  communication style
.claude/skills/research/        deep research procedure
.claude/agents/research-agent.md  quick research sub-agent (haiku)
```

## Research workflow

- Deep research: the `research` skill loads your context, runs `scripts/free_research.py "query" --results 8 --pages 3`, and saves a sourced report to `projects/research/YYYY-MM-DD-topic.md`.
- Quick research: delegate to the `research-agent` sub-agent.

Both keep claims tied to the URLs returned by the script.

## Requirements

- Claude Code CLI
- Python 3 (for the research script)
- Optional: VS Code with the `anthropic.claude-code` extension

## Notes

The bundled template carries defaults for a class 9 teacher in India who works in English. The skill updates those when your answers differ. Placeholders written as `[Add ...]` or `[Fill in: ...]` are intentional; fill them or leave them as prompts.
