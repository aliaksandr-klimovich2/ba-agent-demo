# Setup guide (about 45-60 minutes, once)

> Use synthetic data only. Check that using Claude Code and a personal Atlassian/GitHub account for this homework is allowed by EPAM policy.

## 0. What you need
- Windows 11 laptop with internet access (VPN off if it blocks atlassian.com).
- A Claude account with Claude Code access (Pro, Max, Team/Enterprise or Anthropic Console).
- Git for Windows (https://git-scm.com/download/win), needed by Claude Code on Windows.
- Optional: GitHub CLI `gh` (https://cli.github.com) for the pull-request step.

## 1. Jira: free cloud site and project (10 min)
1. Go to https://www.atlassian.com/software/jira/free and create a free site, e.g. `yourname-demo.atlassian.net`.
2. Create a project: **Scrum** template, **team-managed**, name `Medical Info Chatbot`, key **MIC**.
3. Make sure the issue types Epic and Story exist (they do in the Scrum template).

## 2. GitHub: repository (5 min)
1. Create a private repo `ba-agent-demo` on github.com.
2. Unzip this kit into a folder, e.g. `C:\demo\ba-agent-demo`, then in PowerShell:
   ```powershell
   cd C:\demo\ba-agent-demo
   git init; git add .; git commit -m "BA agent kit"
   git branch -M main
   git remote add origin https://github.com/<you>/ba-agent-demo.git
   git push -u origin main
   ```
   (Or drag the files into the repo page with "Add file > Upload files".)

## 3. Claude Code (10 min)
1. Install (PowerShell):
   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```
   Alternative if you have Node.js 18+: `npm install -g @anthropic-ai/claude-code`.
2. Open the repo folder and start it: `cd C:\demo\ba-agent-demo` then `claude`. Sign in when asked.
3. Claude Code detects `.mcp.json` and asks to approve the project server **atlassian**: approve it.
   If it does not, add it manually:
   ```powershell
   claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp
   ```
4. In the Claude Code session type `/mcp`, choose **atlassian**, authenticate in the browser (OAuth), and allow access to your demo site.
5. Check: type `/agents` - you should see **ba-agent**. Ask "What skills are available?" - you should see **gherkin-ac**.
   Test the linter: `python .claude/skills/gherkin-ac/scripts/lint_gherkin.py expected/features` -> PASS (needs Python 3; on Windows try `py`).
   Type `/` - you should see `/seed-jira`, `/refine-epic`, `/publish-to-jira`, `/traceability-pr`.
6. Quick test: ask "List my Jira projects". You should see MIC.

If the Atlassian MCP connection is refused on the free plan, check the plan requirements on
https://developer.atlassian.com/cloud/rovo-mcp/ . Fallback: create the tickets manually (step 4b) and,
for the agent, use an API-token based Jira MCP server approved by your team.

## 3-VS. Option: everything inside VS Code (recommended for the video)
Same kit, nothing to change. VS Code shows the repo, the agent, Jira and the pull request in one window.
1. Install VS Code (https://code.visualstudio.com) and open the repo folder: File > Open Folder > `C:\demo\ba-agent-demo`.
2. VS Code offers the recommended extensions from `.vscode/extensions.json`; install all three:
   - **Claude Code** (Anthropic) - the agent, in a side panel (Spark icon) or via `claude` in the VS Code terminal.
   - **Atlassian: Jira, Rovo Dev, Bitbucket** - shows Jira work items (epic, comments, attachments) inside VS Code.
   - **GitHub Pull Requests** - shows the traceability PR inside VS Code.
3. Open the Claude Code panel, sign in, approve the project MCP server **atlassian**, then type `/mcp` and authenticate Jira (OAuth in the browser, one time).
4. Atlassian extension: click the Atlassian icon in the sidebar > sign in to your Jira cloud site. Open MIC-1 from the Jira tree.
5. GitHub: sign in via the Accounts icon (bottom left). Commits and pushes work from the Source Control view.
6. Everything in steps 4-5 below (seed, dry run, publish) is the same - run the commands in the Claude Code panel.

Note: GitHub Copilot agent mode in VS Code can also connect to the Atlassian MCP server, but it uses its own agent and prompt
file formats. The kit is built for Claude Code; ask if you want a Copilot version.

## 4. Seed the demo data (10 min)
**4a. With the agent (recommended, also a good test):** in Claude Code run
```
/seed-jira MIC
```
Approve each write. It creates MIC-2..MIC-4, the epic, the attachment, the links and the 4 comments.

**4b. Manually (fallback):** create the items from `seed/linked-tickets.md`, then `seed/epic.md`;
attach `seed/attachments/GMI_Oncology_Chatbot_RFP_extract.pdf`; add the links; paste the 4 comments from `seed/comments.md`.
Set MIC-2 to In Progress.

Note the epic key. If it is not MIC-1, use your key everywhere below.

## 5. Dry run (15 min)
1. `/refine-epic MIC-1` - allow the attachment download when asked.
2. Compare `output/MIC-1-refinement.md` with `expected/MIC-1-refinement.md`. It must contain `output/features/*.feature` files with linter PASS, a spike, the
   "skip regression tests" conflict, the undefined delay, the Docuvera export gap, DoR fails with reasons.
3. `/publish-to-jira MIC-1` - review the table, type **APPROVE**, approve each write. Check Jira: 7 stories under the epic, label `ba-agent-draft`, summary comment.
4. Optional: `/traceability-pr MIC-1` and check the pull request on GitHub.
5. Reset for recording: delete the created stories and the summary comment **yourself in Jira** (the agent cannot delete),
   delete `output/MIC-1-refinement.md`. Keep the epic, comments, links and attachment.

## 6. Record (30 min including one rehearsal)
- Screen: Windows Snipping Tool (Win+Shift+S > record), Xbox Game Bar (Win+Alt+R), or a Teams meeting recording. Microphone on.
- Layout (VS Code): Explorer + Jira tree on the left, the refinement file / Jira work item in the editor, Claude Code panel on the right. Font size 16 is preset in `.vscode/settings.json`.
- Layout (no VS Code): Claude Code terminal on the left, Jira in a browser on the right; font size 16+.
- Close email/Teams notifications. Use a clean browser profile.
- Follow `docs/VIDEO_SCRIPT.md`. If the agent is slow, cut the waiting time in Clipchamp (built into Windows 11).
- Length 6-8 minutes (task allows 3-10). Export MP4 1080p.

## 7. Submit
Upload the MP4 to the EPAM Video portal, put the link in a `.txt` file and send it as the task instructions say.
