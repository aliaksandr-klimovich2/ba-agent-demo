# Project memory: BA Agent demo (Medical Information Chatbot)

This repository holds the knowledge base and agent definition for an AI Business Analyst agent.
The agent refines Jira epics for the **GMI Oncology HCP chatbot** project (Jira space key `MIC`).

## Where things are
- `kb/` - team knowledge base. Always read it before writing requirements. It wins over general knowledge.
- `.claude/agents/ba-agent.md` - the BA agent role, rules and output format.
- `.claude/skills/gherkin-ac/` - skill: writes and lints Gherkin acceptance criteria (`.feature` files).
- `.claude/commands/` - `/refine-epic`, `/publish-to-jira`, `/seed-jira`, `/traceability-pr`.
- `seed/` - demo tickets and the RFP attachment used to set up Jira (synthetic data only).
- `output/` - drafts the agent writes. Nothing goes to Jira before a human approves.

## Non-negotiable rules
1. Synthetic demo data only. Never paste real client, patient or personal data.
2. Never invent facts. Unknowns become questions or `TBC`, with the source that raised them.
3. Draft first, publish second. Write to Jira only after the user types `APPROVE` in the chat.
4. Never delete Jira content. Never change workflow status unless asked.
5. Cite the source of every requirement: ticket key, comment author role, attachment section or KB file.
