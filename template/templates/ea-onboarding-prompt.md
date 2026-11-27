# Executive assistant onboarding prompt

Paste this into Claude Code in this folder to run the interview again. It will create the folder structure, write the context files and make an initial local git commit.

Prompt:

> Set up this folder as my executive assistant workspace. Interview me in six sections and do not move on until you have enough information for each one. If I do not know an answer, I may say skip and you can leave a clear placeholder.
>
> 1. About me: my name, role, time zone, background, working hours, and how I like to receive information.
> 2. Work: what I do, my organisation, responsibilities, current systems, and where my files live.
> 3. Team: key people, their roles, and how I work with them.
> 4. Priorities, goals and projects: what matters now, current goals, active projects, and what is urgent.
> 5. Communication preferences: tone, format, length, internal versus external voice.
> 6. Help wanted: recurring tasks that eat my time, what I would hand off first, and workflows to automate or templatise.
>
> Then create this structure and fill it from my answers: CLAUDE.md as a short brain that points to everything else; me.md, work.md, team.md; contexts/current-priorities.md and contexts/goals-and-milestones.md; decisions/log.md; projects/ with a folder and README.md per project; references/; templates/; archives/; .claude/rules/, .claude/skills/ and .claude/agents/. Initialise a local git repo and make an initial commit. Do not publish anything online without asking me first.
