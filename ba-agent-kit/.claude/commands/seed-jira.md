---
description: One-time setup - create the demo epic, linked tickets, comments and attachment in Jira from seed/
argument-hint: <Jira space key, e.g. MIC>
---
Set up the demo data in Jira space $ARGUMENTS using only the files in `seed/`. Ask before each write.

1. Read `seed/linked-tickets.md`. Create those tickets first (type Story) with the given summary, description and status note.
2. Read `seed/epic.md`. Create the epic (type Epic) with that summary and description.
3. Attach `seed/attachments/GMI_Oncology_Chatbot_RFP_extract.pdf` to the epic.
4. Create the links between the epic and the linked tickets exactly as listed in `seed/epic.md`.
5. Read `seed/comments.md`. Add each comment to the epic, in order, with its role tag text unchanged.
6. Print the created keys. If the keys differ from MIC-1..MIC-4, tell me which key is the epic.
Do not refine anything. This command only prepares the demo.
