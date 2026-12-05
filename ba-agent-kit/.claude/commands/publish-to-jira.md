---
description: Publish an approved refinement draft to Jira (asks before every write)
argument-hint: <EPIC-KEY, e.g. MIC-1>
---
Read `output/$ARGUMENTS-refinement.md`, section "Proposed Jira changes".

1. Show the list of changes as a numbered table and ask: "Type APPROVE to publish, or tell me what to change."
2. Wait. Only after the user types APPROVE:
   - Create each story as type Story with parent $ARGUMENTS. Description = user story, acceptance criteria,
     NFRs, dependencies and open questions from the draft. Add label `ba-agent-draft`. Put the Gherkin scenarios from `output/features/` in the description as a code block.
   - Create the issue links listed in the draft.
   - Add one comment on $ARGUMENTS starting with `[BA agent - reviewed by human]` that summarises
     the stories created, the conflicts and the client questions.
3. Never delete or transition anything. Report the keys created at the end.
