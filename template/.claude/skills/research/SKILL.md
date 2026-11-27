---
name: research
description: Deep, context-aware research using free keyless sources, loading the user's context and saving a sourced report. Use when the user asks for research that goes beyond a simple web search, or says "use the research skill". For quick research, delegate to the research-agent sub-agent instead.
---

# Research skill

When to use: research requests tied to the user's work, priorities or projects. Not for a one-line web lookup.

## Steps
1. Understand the question and restate it in one line.
2. Load context: `me.md`, `work.md`, `team.md`, `contexts/current-priorities.md`, `contexts/goals-and-milestones.md`, and the relevant project README.
3. Formulate focused queries, including angles the user may not have thought of.
4. Run the free research script from the workspace root:
   `python3 scripts/free_research.py "focused query" --results 8 --pages 3`
   It searches DuckDuckGo Lite and reads result pages through Jina Reader. No API key, account or card is needed.
5. If results are thin, retry with a simpler query or increase `--results`. Never invent a source.
6. Synthesise into the report format below, keeping claims tied to the URLs returned by the script.
7. Save the full report to `projects/research/YYYY-MM-DD-topic.md`.
8. Present a short summary with the saved file path and the key takeaways.

## Quick research
If the user says keep it quick, cheap, or asks for the research agent, delegate to `.claude/agents/research-agent.md` (model haiku) and then summarise its report.

## Report format
- Question
- Date
- Key findings (bullets)
- Details and implications for the user's context
- Sources with links
- Open questions

Never put API keys, tokens or secrets into a report.
