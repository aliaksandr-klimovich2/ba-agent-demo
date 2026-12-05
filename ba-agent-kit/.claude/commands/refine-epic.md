---
description: Refine a Jira epic into a ready-for-development backlog draft (no Jira writes)
argument-hint: <EPIC-KEY, e.g. MIC-1>
---
Use the **ba-agent** subagent to refine Jira epic $ARGUMENTS.

Follow `.claude/agents/ba-agent.md` exactly: read the epic, download and read its attachments,
read all comments and every linked ticket, read all files in `kb/`, then write
`output/$ARGUMENTS-refinement.md`. Do not write anything to Jira.
Write acceptance criteria with the gherkin-ac skill into `output/features/` and run its linter.
When done, show the chat summary (including the linter result) and stop.
