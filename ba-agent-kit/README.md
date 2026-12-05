# BA Agent kit: Jira + GitHub + Claude Code

An AI Business Analyst agent that turns a raw Jira epic into a ready-for-development backlog draft.
It reads the **ticket, its attachment, comments, linked tickets and a knowledge base**, drafts stories with
acceptance criteria, NFRs, conflicts, client questions and a Definition of Ready check, and writes to Jira
**only after a human types APPROVE**.

| Tool | Role |
|---|---|
| Jira (free cloud site) | Epic MIC-1 with RFP attachment, 4 stakeholder comments, 3 linked tickets; receives the approved stories |
| GitHub (this repo) | Knowledge base (`kb/`), agent definition, commands, permissions; optional traceability PR |
| Claude Code | Runs the `ba-agent` subagent; connects to Jira through the Atlassian Rovo MCP server |

## Contents
```
.claude/agents/ba-agent.md     agent role, inputs, output format, rules
.claude/skills/gherkin-ac/      skill: Gherkin AC rules + linter script (lint_gherkin.py)
.claude/commands/              /seed-jira  /refine-epic  /publish-to-jira  /traceability-pr
.claude/settings.json          guardrails: read allowed, writes ask, deletes denied
.vscode/                       recommended extensions and font sizes for recording
.mcp.json                      Atlassian MCP server (https://mcp.atlassian.com/v2/mcp)
CLAUDE.md                      project memory and non-negotiable rules
kb/                            story template, DoR, glossary, NFRs, compliance, product context
seed/                          demo epic, linked tickets, comments, RFP extract PDF
expected/MIC-1-refinement.md   dry-run output: what a good run looks like
expected/features/             sample validated .feature file
docs/SETUP_GUIDE.md            step by step, about 45-60 minutes
docs/VIDEO_SCRIPT.md           7-minute script with timings
docs/QA_PREP.md                likely panel questions and answers
```
Runs in a terminal or fully inside VS Code (see section 3-VS of the setup guide).
Start with `docs/SETUP_GUIDE.md`. All data is synthetic.
