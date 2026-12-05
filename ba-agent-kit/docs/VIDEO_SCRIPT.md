# Video script: "BA Agent: from raw epic to ready backlog" (about 7 minutes)

Format: screen recording with your voice, all in VS Code: Jira work items in the Atlassian sidebar, kb/ and output/ in the editor, Claude Code panel on the right, PR in the GitHub Pull Requests view. (Browser layout also works.)
Say the lines in your own words; the timings are a guide.

| # | Time | Screen | What you say |
|---|---|---|---|
| 1 | 0:00-0:30 | Title slide or Jira board | "Hi, I'm Aliaksandr. This is a Business Analyst agent for the SDLC. It turns a raw epic into a ready-for-development backlog draft, and it never writes to Jira without my approval. The context is the medical information chatbot from my RFP task, with synthetic data." |
| 2 | 0:30-1:15 | Jira epic MIC-1 (Atlassian sidebar in VS Code): description, attachment, 4 comments, 3 linked tickets | "Here is a typical raw epic: one vague sentence, 'minimum delay', an RFP attachment, comments from four stakeholders that partly contradict each other, and three linked tickets - masking, the golden set that blocks us, and analytics. Refining this by hand usually takes a BA half a day." |
| 3 | 1:15-2:00 | VS Code Explorer (the GitHub repo): kb/ folder, ba-agent.md, settings.json | "The agent's knowledge lives in GitHub: story template, Definition of Ready, glossary, NFR standards, compliance checklist. The agent definition sets its inputs, output format and rules - never invent facts, cite sources, draft first. It also has a skill, gherkin-ac: reusable know-how for writing acceptance criteria, plus a small linter that rejects vague words like 'fast' or 'minimum delay' and requires a negative scenario. Guardrails in settings: reading is allowed, every Jira write asks me, deletes are denied." |
| 4 | 2:00-3:15 | Terminal: `/refine-epic MIC-1`; show tool calls (getJiraIssue, comments, download attachment, linked tickets, kb files) | "I run one command. Through the Atlassian MCP server the agent reads the epic, downloads and reads the attachment, reads every comment and each linked ticket, then the knowledge base. Note it only reads at this stage." (Cut waiting time in editing.) |
| 5 | 3:15-5:00 | `output/MIC-1-refinement.md`: scroll stories, conflicts, questions, DoR | "The result: seven stories, starting with a time-boxed spike because we don't know whether Docuvera can call us. Each story has a Gherkin feature file - and the skill's linter passed on all of them, so QA can automate them directly. NFR targets and compliance checks are tagged, with sources. Here's the part I value most: conflicts. The product owner asked to skip regression tests for typo fixes - the agent didn't comply, it flagged it against our KB rule. 'Minimum delay' is turned into a question with a proposed default marked TBC, not an invented number. And the Definition of Ready check shows honestly what is blocked, and that sizing stays with the team." |
| 6 | 5:00-6:00 | Terminal: `/publish-to-jira MIC-1`, table, type APPROVE, approve prompts; Jira shows new stories and summary comment | "I review, then publish. The agent shows the planned changes; nothing happens until I type APPROVE, and each write still asks permission. Now the stories are in Jira under the epic, labelled as agent drafts, with a summary comment for the team." |
| 7 | 6:00-6:30 | Optional: `/traceability-pr MIC-1`, PR in the GitHub Pull Requests view | "Optionally it opens a pull request with the traceability matrix, so requirement-to-story coverage is version-controlled and reviewed like code." |
| 8 | 6:30-7:15 | Summary slide or README | "To sum up: one agent with one skill, three tools - Jira as the system of work, GitHub as the team's memory, Claude Code as the agent runtime through MCP. Value: faster refinement, consistent quality against our standards, and early visibility of gaps. Controls: synthetic data, read-first, human approval, no deletes. Next steps would be a QA agent generating test cases from the same stories, and running this on EPAM-approved tooling. Thank you." |

## Before you hit record
- Epic, comments, links and attachment are in place; no stories created yet; `output/` is empty.
- Terminal font 16+, browser zoom 110-125%, notifications off.
- Have `expected/MIC-1-refinement.md` open in a hidden tab as a backup if the live run is slow or fails.

## If something goes wrong while recording
- MCP auth expired: run `/mcp`, re-authenticate, restart the command.
- Agent output misses a section: say "let me ask it to complete the DoR check" and prompt it - this shows human steering, which is fine.
- Long pauses: keep recording and cut them later.
