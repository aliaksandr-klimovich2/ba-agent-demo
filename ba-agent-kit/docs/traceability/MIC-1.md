# Traceability and Definition of Ready: MIC-1

- Date: 2026-12-05
- Jira keys created by the seed command: MIC-1 (Epic, Docuvera topic sync to chatbot), MIC-2 (Story, Mask PII/PHI in HCP questions), MIC-3 (Story, Golden set and 95% regression gate), MIC-4 (Story, Analytics events for Power BI)
- Status: DRAFT. Copied from output/MIC-1-refinement.md sections 5 and 6. Not approved. The seven proposed stories (S1-S7) are not created in Jira.

## 5. Traceability

| Source requirement | Source | Story IDs |
|---|---|---|
| Topics approved in Docuvera appear in the chatbot; minimum delay | MIC-1 description; RFP req. 3 | S1, S2 |
| Updates of existing topics handled | MIC-1 description | S3 |
| Topics stored in Docuvera; Docuvera is the source | RFP req. 2 | S1, S2 |
| Button press transfers topic; new topic appears in chatbot with minimum delay | RFP req. 3 | S1, S2, S3 |
| Routing accuracy 95%; Fallback when no topic is confident | RFP req. 1 | S2 (AC3, AC4), S3 (AC5) |
| Routing by trigger phrase; no invented content | RFP req. 4 | S2 (AC4, AC5) |
| Fallback metrics and topic counts in Power BI | RFP req. 5 | Out of this epic; MIC-4; dependency for S2-S4 |
| GDPR, HIPAA; PII/PHI masking | RFP req. 6 | S5, S7; MIC-2 (dependency for MIC-4) |
| Retrain, test and deploy on a schedule | RFP req. 8 | S2 (AC3), S6 |
| Original data kept, unchanged, 7 years or legal hold | RFP req. 10 | S5 (AC4), S4 (AC1 retention, Q10) |
| Response time <= 3 s ideal, 6 s max | RFP req. 9 | Not in this epic (chat path); NFR-P1 |
| Desktop, tablet, mobile rendering | RFP req. 7 | Not in this epic (chat widget) |
| Medical Information: same day, minutes for urgent updates | seed/comments.md item 1 (not in Jira) | S2 (AC1), S3 (AC1); Q2, Q3 |
| Medical Information: retired topic disappears immediately | seed/comments.md item 1 (not in Jira) | S4 (AC1); Q4 |
| Docuvera: no outbound call today, nightly export only | seed/comments.md item 2 (not in Jira) | S1 |
| Product owner: skip regression for small changes | seed/comments.md item 3 (not in Jira) | NOT ADOPTED (C3); S2 AC3, S3 AC5 keep the gate |
| IT security: EU only; read-only service account | seed/comments.md item 4 (not in Jira) | S7 |
| Golden set and 95% gate | MIC-3 description | S2 (AC3), S3 (AC5); dependency |
| Lifecycle events (published, updated, retired) | MIC-4 description | S2, S3, S4 (events); S5 |
| Masking before logging and analytics | MIC-2 description | S5, S6 (logs); dependency for MIC-4 |
| NFR-P2, P3, A1, R2, O1, S1 | kb/04-nfr-standards.md | S1-S7 as listed per story |
| Compliance C1-C8 | kb/05-compliance-checklist.md | S2-S7 as listed per story |
| Glossary terms and roles | kb/03-glossary.md; kb/01-story-template.md | All stories |
| Fallback trigger option | kb/06-product-context.md | S1 |

## 6. Definition of Ready check

Key: P = Pass, F = Fail, TBC = to be confirmed. DoR7 (sizing) is TBC for every story by rule: the agent does not size.

| Story | DoR1 | DoR2 | DoR3 | DoR4 | DoR5 | DoR6 | DoR7 | DoR8 |
|---|---|---|---|---|---|---|---|---|
| S1 Spike | P | P | P | TBC | P | P | TBC | P |
| S2 Publish new topic | P | TBC | P | TBC | F | F | TBC | P |
| S3 Publish updated topic | P | TBC | P | TBC | F | F | TBC | P |
| S4 Retire topic | P | TBC | TBC | TBC | TBC | F | TBC | P |
| S5 Audit trail | P | P | P | TBC | TBC | F | TBC | P |
| S6 Sync logging and retry | P | TBC | P | TBC | TBC | F | TBC | P |
| S7 EU and read-only account | P | TBC | P | TBC | TBC | F | TBC | P |

Reasons for every Fail or TBC:
- S1 DoR4 TBC: data classification of Docuvera topic metadata is not stated in any source.
- S1 DoR7 TBC: sizing is the team's job; the spike time-box is also TBC.
- S2 DoR2 TBC: AC1 and AC3 use proposed numbers (5 min, 95%) not yet agreed (Q2, Q8).
- S2 DoR4 TBC: data classification of topic content is not stated; C5 check needs Medical Information input.
- S2 DoR5 F: MIC-3 is To Do and "Not started" in Jira with no plan (C6); S1 decision not yet taken.
- S2 DoR6 F: Q2, Q3, Q5, Q7, Q8, Q9 change AC scope or values.
- S2 DoR7 TBC: sizing is the team's job.
- S3 DoR2 TBC: rollback delay in AC3 is TBC (Q2); in-flight behaviour not defined (Q6).
- S3 DoR4 TBC: data classification not stated.
- S3 DoR5 F: same MIC-3 block as S2; S1 not yet done.
- S3 DoR6 F: Q6 and Q2 are open and change AC.
- S3 DoR7 TBC: sizing is the team's job.
- S4 DoR2 TBC: "immediately" is not measurable (Q4); trigger for retirement TBC (Q5).
- S4 DoR3 TBC: NFR-P3 is proposed only (5 min, TBC).
- S4 DoR4 TBC: data classification not stated; retention of retired version TBC (Q10).
- S4 DoR5 TBC: depends on S1 and on the retirement trigger; no plan yet.
- S4 DoR6 F: Q4, Q5, Q10 open.
- S4 DoR7 TBC: sizing is the team's job.
- S5 DoR4 TBC: approver identity may be personal data; classification not stated.
- S5 DoR5 TBC: depends on S2-S4 events and MIC-4 schema (C14); not planned.
- S5 DoR6 F: Q10 (retention, erasure, field list) and Q11 open.
- S5 DoR7 TBC: sizing is the team's job.
- S6 DoR2 TBC: retry count N and reconciliation time are TBC (Q13).
- S6 DoR4 TBC: classification and C1 confirmation of log content pending.
- S6 DoR5 TBC: depends on S1 trigger design.
- S6 DoR6 F: Q13 open (values needed for AC2 and AC4).
- S6 DoR7 TBC: sizing is the team's job.
- S7 DoR2 TBC: residency and HIPAA applicability open (Q11, Q12).
- S7 DoR4 TBC: C6 applicability TBC (Q11).
- S7 DoR5 TBC: account provisioning owner and date not known (Q14).
- S7 DoR6 F: Q11, Q12, Q14 open.
- S7 DoR7 TBC: sizing is the team's job.

Summary: no story passes all eight items. Pass items: DoR1 and DoR8 for all stories, and DoR3 for S1, S2, S3, S5, S6, S7. Fail items: DoR6 for S2-S7 and DoR5 for S2 and S3.
