# MIC-1 Traceability and Definition of Ready

Date: 2026-12-05
Epic: MIC-1 (Docuvera topic sync to chatbot)
Linked tickets: MIC-5 (PII/PHI masking), MIC-6 (golden set and 95% gate), MIC-7 (analytics events)
Stories created in Jira (parent MIC-1, label `ba-agent-draft`):

| Draft ID | Jira key |
|----------|----------|
| S1 | MIC-8 |
| S2 | MIC-9 |
| S3 | MIC-10 |
| S4 | MIC-11 |
| S5 | MIC-12 |
| S6 | MIC-13 |
| S7 | MIC-14 |

Source: `output/MIC-1-refinement.md`, sections 5 and 6. Story IDs below (S1..S7) are the draft IDs; use the table above for Jira keys.

## Traceability

| Source requirement | Story IDs |
|--------------------|-----------|
| MIC-1 description: topic appears after Transfer to chatbot | S1, S2 |
| MIC-1 description: handle updates of existing topics | S3 |
| RFP req. 2: topics stored in Docuvera (source of truth) | S2, S6 |
| RFP req. 3: automatic transfer, "minimum delay" | S1, S2, S3 |
| RFP req. 4: topic by trigger phrase, no invented content | S2 (AC2) |
| RFP req. 1: 95% accuracy and Fallback | S4 (AC2), S5 |
| RFP req. 8: retrain, test, deploy against metrics | S5 |
| RFP req. 5 / MIC-7: lifecycle events for Power BI | S4 (AC4); S2, S3 emit events TBC (C11) |
| RFP req. 6: GDPR/HIPAA, masking (MIC-5) | S4 (AC4), S7 |
| RFP req. 10: WORM archive, 7-year retention | Not in scope of sync stories (chat records; MIC-5); audit-log retention open (C13) |
| RFP req. 7, 9: devices, response time | S3 AC2 (response time held during switch); device matrix out of scope |
| Comment [Medical Information lead]: same day / minutes / retire | S2, S3, S4 |
| Comment [Docuvera administrator]: nightly export only | S1 |
| Comment [Product owner]: skip regression | Not accepted; S5 AC3 (C6) |
| Comment [IT security]: EU region, read-only service account | S7 |
| MIC-6: golden set and 95% gate | S5 |
| MIC-5: masking | S4 (payload), S7 |
| MIC-7: analytics events | S4 (AC4), S2, S3 |
| KB NFR-R2, NFR-O1 | S2, S4, S6 |

## Definition of Ready check

Linter: the official command (`python .claude/skills/gherkin-ac/scripts/lint_gherkin.py output/features`) could not run because Python is not installed on this machine (only the Microsoft Store stub). A line-by-line Node port of the same rules was run instead: `Summary: 7 file(s), 0 error(s)` (7 PASS, 0 warnings). Because the official linter was not run, DoR2 is TBC for every story until a human runs it.

| Story | DoR1 Value | DoR2 Testable AC | DoR3 NFRs | DoR4 Compliance | DoR5 Dependencies | DoR6 No blocking questions | DoR7 Sized | DoR8 Demo-able |
|-------|-----------|------------------|-----------|-----------------|-------------------|----------------------------|------------|----------------|
| S1 | Pass | TBC | Pass | Pass | Pass | TBC | TBC | Pass |
| S2 | Pass | TBC | Pass | TBC | Fail | Fail | TBC | Pass |
| S3 | Pass | TBC | Pass | TBC | Fail | Fail | TBC | Pass |
| S4 | Pass | TBC | Pass | TBC | TBC | Fail | TBC | Pass |
| S5 | Pass | TBC | Pass | TBC | Fail | Fail | TBC | Pass |
| S6 | Pass | TBC | TBC | TBC | TBC | Fail | TBC | Pass |
| S7 | Pass | TBC | Pass | TBC | Pass | TBC | TBC | Pass |

Reasons
- DoR2 (all): AC written and the Node port reports 0 errors, but the official linter has not run (Python missing).
- DoR3: Pass means IDs and target values are listed, but P2/P3/A2 targets are "proposed". S6 is TBC because retry count and wait are not set (Q11).
- DoR4: S1 Pass (synthetic data, C8). Others TBC: C6 data residency, processor terms and BAA unconfirmed (Q13); C13 audit-log retention open. S5 also TBC on golden set provenance (C8).
- DoR5: S2, S3, S5 Fail because MIC-6 blocks MIC-1 and is To Do, not started (C7). S4 and S6 TBC because they depend on S2 and on the MIC-7 event contract. S1 and S7 Pass (S7 depends only on S1, planned earlier).
- DoR6: S1 TBC because the time-box is not set. S2 Q1, Q3, Q4, Q6; S3 Q3, Q7; S4 Q5, Q8; S5 Q9, Q10; S6 Q11, Q12 change scope or AC, so Fail. S7 TBC on Q13, Q14.
- DoR7: TBC for all; sizing is the team's job.
- DoR8: Pass; demo is clear (decision record for S1; topic visible in chat for S2 to S4; gate result in sync log for S5; dead-letter queue replay and reconciliation report for S6; denied write and region check for S7).

Totals (excluding DoR2 and DoR7 which are TBC everywhere): no story is fully Ready; 0 of 7 stories Ready.
