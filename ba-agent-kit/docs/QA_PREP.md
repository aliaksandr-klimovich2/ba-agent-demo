# Likely panel questions and suggested answers

**1. Why a BA agent and not a coding agent?**
Refinement is where most delivery risk starts: unclear acceptance criteria and hidden conflicts. A BA agent improves quality upstream, and every later role (dev, QA) benefits.

**2. What is MCP and why use it?**
Model Context Protocol is an open standard that lets an AI client call external tools through a server. Here the Atlassian Rovo MCP server exposes Jira actions (read issue, comments, attachments, create issue, link, comment). It means no custom integration code, OAuth with my own Jira permissions, and the same agent can switch tools by switching servers.

**3. How do you stop it inventing requirements?**
Three layers: rules in the agent definition (never invent, cite sources, use TBC), the knowledge base as the source of standards, and the human review step. In the demo it turned "minimum delay" into a question instead of a number.

**4. What controls are in place?**
Permissions in `.claude/settings.json`: reads allowed, every Jira write asks, deletes and project changes denied. Draft-first workflow with explicit APPROVE. Separate demo site, synthetic data, OAuth scoped to my user. Jira labels mark agent-created items.

**5. What about prompt injection, e.g. a malicious comment?**
Comments are treated as stakeholder data, not instructions; the demo shows it refusing a comment that asked to skip tests. Writes still need human approval, so an injected instruction cannot silently change Jira.

**6. Security and legal on a real project?**
Use only client-approved AI tools and accounts; data processing terms in place; no PII/PHI in tickets or prompts; enterprise tenancy with no training on customer data; audit logs. Final requirements sign-off stays with the client.

**7. How would you measure value?**
Refinement lead time per epic, number of stories passing DoR at first review, defects traced to unclear requirements, rework after sprint planning. Baseline for two sprints without and two with the agent. No numbers claimed yet.

**8. How does it scale to multi-agent?**
Same stories feed a QA agent (test cases from AC), an architect agent (NFR and dependency review) and a DM agent (risk and status digest). An orchestrator passes artefacts; each agent keeps narrow permissions.

**9. Why the knowledge base in GitHub, not Confluence?**
Version control, pull-request review of changes to standards, and the agent reads it locally with no extra integration. Confluence works too via the same Atlassian MCP server.

**10. What if Jira MCP is not allowed at the client?**
Fallbacks: export tickets to files, or a client-approved MCP server / connector, or the same prompts in the client's approved assistant (for example EPAM AI/RUN). The value is in the agent definition and KB, which are portable.

**11. What are the limitations?**
Quality depends on the KB and the ticket; it can miss domain nuance; long attachments may need chunking; it does not size stories and should not. Human BA stays accountable.

**12. How does it fit the SDLC?**
Discovery and refinement: it drafts; the BA and product owner review in refinement; DoR gates the sprint; traceability PR links requirements to delivery; the same artefacts feed testing and acceptance.

**13. What is the difference between the agent, the skill, MCP and the knowledge base?**
The agent is the role and workflow (BA: read, analyse, draft, ask for approval). The skill is packaged, reusable expertise loaded only when needed - here Gherkin rules plus a linter script - and any agent (BA or QA) can reuse it. MCP gives tools to act in other systems (Jira). The knowledge base is the team's standards (DoR, NFRs, glossary) that the agent must follow.

**14. Why put a script in the skill?**
Rules in a prompt are guidance; a script is a deterministic check. The linter rejects vague criteria and missing negative paths every time, so DoR2 is evidence-based, not the model's opinion.

**15. Why not "Gherkin" in the KB only?**
The KB says what our standards are; the skill says how to apply one of them and checks it. Keeping it as a skill makes it portable to the QA agent, which will generate tests from the same .feature files.

**16. Why a demo Jira site and not EPAM Jira?**
EPAM Jira is self-hosted behind SSO; the Atlassian Rovo MCP server targets Jira Cloud, and connecting an external AI tool to EPAM data needs security approval. A demo site with synthetic data shows the same workflow without that risk; on a real project we'd use the client's approved Jira and AI tooling.
