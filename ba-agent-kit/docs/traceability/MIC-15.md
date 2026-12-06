# Traceability and Definition of Ready: MIC-15 Docuvera topic sync to chatbot

Date: 2026-12-06
Epic: MIC-15
Jira keys created (parent MIC-15, label `ba-agent-draft`):

| Draft ID | Jira key |
|----------|----------|
| S0 | MIC-19 |
| S1 | MIC-20 |
| S2 | MIC-21 |
| S3 | MIC-22 |
| S4 | MIC-23 |
| S5 | MIC-24 |
| S6 | MIC-25 |
| S7 | MIC-26 |

Linked tickets: MIC-16 (PII/PHI masking), MIC-17 (Golden set, blocks the epic), MIC-18 (analytics events).
Source: `output/MIC-15-refinement.md`, sections 5 and 6.

## Traceability

| Source requirement | Stories |
|--------------------|---------|
| RFP req. 2: Topics stored in Docuvera | S1, S2 |
| RFP req. 3: automatic transfer on "Transfer to chatbot" | S0, S1, S6 |
| RFP req. 3 / MIC-15: update existing Topics | S3 |
| Comment [Medical Information lead]: retire disappears | S4 |
| Comment [Medical Information lead]: same day / minutes | S0, S1, S3, S4 |
| Comment [Docuvera administrator]: nightly export only | S0 |
| Comment [Product owner]: skip regression tests (rejected) | S5 |
| Comment [IT security]: EU region, read-only service account | S7 |
| RFP req. 1 / MIC-17: 95% accuracy, Regression gate | S5 |
| RFP req. 4: no invented content | S1, S2 |
| RFP req. 6 / MIC-16: masking | S6, S7 (logs carry no PII/PHI; masking itself in MIC-16) |
| RFP req. 5 / MIC-18: analytics events | none in this epic (see X7, Q13) |
| RFP req. 8: retrain, test, deploy | S5 |
| RFP req. 9: response time | S3 (NFR-P1 during switch) |
| RFP req. 10 / C2: WORM archive | not in scope of this epic |
| KB C3, C4 | S1, S2, S3, S4, S5 |
| KB NFR-R2, NFR-O1 | S1, S4, S6 |

## Definition of Ready check

Linter summary: `Summary: 8 file(s), 0 error(s)`. Important caveat: Python is not installed in this environment (only the Microsoft Store stub), so `lint_gherkin.py` could not be run. A line-for-line Perl port of its checks (scenario count 3-7, one When, Then present, @negative present, vague words without number/proposed/TBC) was run instead. Please re-run `python .claude/skills/gherkin-ac/scripts/lint_gherkin.py output/features` on a machine with Python to confirm. DoR2 below is therefore Pass on the port result, pending that confirmation.

| Story | DoR1 Value | DoR2 AC | DoR3 NFRs | DoR4 Compliance | DoR5 Deps | DoR6 No blocking Qs | DoR7 Sized | DoR8 Demo |
|-------|-----------|---------|-----------|-----------------|-----------|---------------------|-----------|-----------|
| S0 | Pass | Pass | Pass | Pass | Pass | Fail | TBC | Pass |
| S1 | Pass | Pass | Pass | Pass | Fail | Fail | TBC | Pass |
| S2 | Pass | Pass | Pass | Pass | Fail | Fail | TBC | Pass |
| S3 | Pass | Pass | Pass | Pass | Fail | Fail | TBC | Pass |
| S4 | Pass | Pass | Pass | Pass | Fail | Fail | TBC | Pass |
| S5 | Pass | Pass | Pass | Pass | Fail | Fail | TBC | Pass |
| S6 | Pass | Pass | Pass | Pass | Pass | Fail | TBC | Pass |
| S7 | Pass | Pass | Pass | TBC | Pass | Fail | TBC | Pass |

Reasons
- DoR3: NFR-P2/P3 values are `proposed` (5 min), accepted as stated targets but TBC until Q3 and S0 are answered.
- DoR5 Fail (S1-S5): depend on S0 outcome (not planned in an earlier sprint yet) and MIC-17 (To Do, no date, blocks the epic).
- DoR6 Fail (all): blocking questions open: S0 Q1, Q2; S1 Q1, Q3, Q4; S2 Q5; S3 Q3, Q6; S4 Q3, Q7; S5 Q8, Q9; S6 Q10; S7 Q11, Q12.
- DoR4 TBC (S7): data residency and processor terms (C6) unconfirmed.
- DoR7 TBC (all): the team sizes in refinement; the agent does not.
- Only S0 (spike) is closest to ready; it should be scheduled first.
