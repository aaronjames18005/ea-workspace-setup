# EA Workspace Setup

> Status: Active utility.

A keyless Claude Code skill for creating an executive-assistant workspace. It scaffolds a local folder with a `CLAUDE.md`, context files, working rules, a research skill and sub-agent, and a local Git repository. No API keys, accounts, or paid services are required.

## Architecture

```mermaid
flowchart LR
  Skill[EA workspace skill] --> Template[Template files]
  Template --> Brain[CLAUDE.md + context]
  Template --> Rules[Communication rules]
  Template --> Research[Research skill + agent]
  Template --> Workspace[Local Git repository]
  Research --> FreeSources[Keyless web sources]
```

## What it creates

- `CLAUDE.md` as the workspace operating guide
- context files for priorities, goals, milestones, team, and work
- reusable communication rules
- a research skill and research-agent sub-agent
- session-summary and onboarding templates
- a local Git repository with no remote dependency

## Usage

Install the skill in Claude Code, then ask it to set up an executive-assistant workspace in a target folder. The generated workspace is local Markdown that you own.

Built by [Aaron James](https://www.linkedin.com/in/aaron-james-9703a6388/).
