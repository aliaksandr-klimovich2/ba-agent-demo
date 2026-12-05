# Linked tickets (create as type Story, before the epic)

## MIC-2 - Mask PII/PHI in HCP questions
Status to set: In Progress
Description:
Mask names, emails, phone numbers, patient identifiers and dates of birth in every HCP question before it is
processed, logged or sent to analytics. Original question is stored only in the WORM archive.
Acceptance: recall >= 99% on the seeded synthetic PII/PHI test set (proposed, not agreed yet).

## MIC-3 - Golden set and 95% regression gate
Status to set: To Do
Description:
Build the client-owned golden set (at least 30 labelled questions per topic plus out-of-scope questions)
and an automated regression gate that blocks any release reducing routing accuracy below 95%.
Golden set owner: GMI Medical Information. Not started; waiting for SME availability.

## MIC-4 - Analytics events for Power BI
Status to set: To Do
Description:
Emit masked events for every chat turn (topic selected, confidence, fallback) and for every topic lifecycle change
(published, updated, retired) so business users can report on topic usage and fallbacks in Power BI.
