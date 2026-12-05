# MIC-1 refinement draft: Docuvera topic sync to chatbot
_Draft by BA agent. Not published. Requires human review and APPROVE before any Jira change._
_Sample from a dry run; your live run will differ in wording, not in substance._

## 1. Context summary
- Approved Docuvera topics must reach the chatbot automatically after "Transfer to chatbot" [MIC-1 description; attachment req. 3].
- "Minimum delay" is not quantified; stakeholders expect same day, minutes for urgent safety updates [attachment req. 3; comment Medical Information lead].
- Docuvera may not support an outbound call; today only a nightly export exists [comment Docuvera administrator].
- Releases are blocked until the golden set and 95% regression gate exist [MIC-3, link "is blocked by"; kb/04 NFR-A1].
- Sync must emit lifecycle events for analytics and keep data in the EU with a read-only service account [MIC-4; comment IT security].

## 2. Proposed user stories

### S1. Spike: confirm Docuvera integration options
**User story:** As a Content owner, I want the team to confirm how Docuvera can notify or export approved topics so that we choose a feasible sync design.
**Acceptance criteria**
- AC1: Given access to the Docuvera sandbox and vendor documentation, when the spike ends (time-box 5 days), then a decision record lists the available options (API, webhook, export) with limits.
- AC2: Given the options, when compared, then the record states the achievable publish delay per option, measured on the sandbox.
- AC3: Given no outbound call is possible, then the record describes the fallback: scheduled export plus a button-triggered job, and its delay.
**NFRs:** NFR-P2 (input to the target)
**Compliance:** C6 (read-only service account, EU region)
**Dependencies:** Docuvera sandbox access (TBC)
**Sources:** comment Docuvera administrator; kb/06 open feasibility item
**Open questions:** Q2, Q3

### S2. Trigger sync when a content owner presses "Transfer to chatbot"
**User story:** As a Content owner, I want an approved topic version to start publishing when I press "Transfer to chatbot" so that HCPs see new content without IT involvement.
**Acceptance criteria**
- AC1: Given an MLR-approved topic version, when the Content owner presses "Transfer to chatbot", then a sync run starts and is logged with topic ID and version.
- AC2: Given a topic version that is not MLR-approved, when the button is pressed, then no sync run starts and the reason is logged.
- AC3: Given the same version is transferred twice, then only one version is published (idempotent).
- AC4: Given the sync service is unavailable, when the button is pressed, then the request is retried and moved to the dead-letter queue after the retry limit, and an alert is raised.
**NFRs:** NFR-R2, NFR-O1, NFR-S1
**Compliance:** C3, C4, C6
**Dependencies:** S1 decision
**Sources:** attachment req. 3; comment IT security
**Open questions:** Q2

### S3. Validate topic content before indexing
**User story:** As a Medical Information specialist, I want every transferred topic checked for required fields and trigger phrases so that incomplete topics never go live.
**Acceptance criteria**
- AC1: Given a transferred topic, when validation runs, then title, approved answer, version, approver and at least one trigger phrase are present.
- AC2: Given a trigger phrase already used by another topic, then the run fails with a duplicate warning naming both topics.
- AC3: Given validation fails, then the topic is not indexed and the Content owner sees the reason in the sync log.
**NFRs:** NFR-O1
**Compliance:** C3
**Dependencies:** S2
**Sources:** attachment req. 2 and 4; kb/03 Topic, Trigger phrase
**Open questions:** Q5

### S4. Regression gate before publish
**User story:** As a Medical Information specialist, I want every topic change tested against the golden set so that routing accuracy never drops below target.
**Acceptance criteria**
- AC1: Given a validated topic change in the staging index, when the regression gate runs, then routing accuracy on the golden set is >= 95% and wrong-topic rate <= 2% (proposed).
- AC2: Given accuracy falls below threshold, then publishing stops and the result is reported to the Content owner.
- AC3: Given a wording-only change, then the gate still runs (no bypass) [kb/04 rule].
- AC4: Given the gate run, then the result, golden-set version and duration are logged.
**NFRs:** NFR-A1, NFR-A2, NFR-P2
**Compliance:** C4, C8
**Dependencies:** MIC-3 (blocking)
**Sources:** MIC-3; attachment req. 1 and 8; kb/04
**Open questions:** Q4

### S5. Blue/green publish with one-step rollback
**User story:** As a Content owner, I want a passed topic change to go live in one switch and be reversible in one step so that HCPs never see a half-updated chatbot.
**Acceptance criteria**
- AC1: Given the gate passed, when publish runs, then the live index switches to the new version in one step and the publish delay is measured from button press.
- AC2: Given publish delay, then p95 meets NFR-P2 (proposed <= 5 min; TBC after S1).
- AC3: Given a rollback request, when executed, then the previous version is live again and the rollback is audit-logged.
- AC4: Given the switch fails, then the previous version stays live.
**NFRs:** NFR-P2, NFR-R1, NFR-O1
**Compliance:** C3, C4
**Dependencies:** S4
**Sources:** attachment req. 3; kb/03 Blue/green publish
**Open questions:** Q1

### S6. Retire a topic
**User story:** As a Content owner, I want a retired topic removed from the chatbot so that HCPs never receive withdrawn content.
**Acceptance criteria**
- AC1: Given a topic retired in Docuvera, when the retirement is transferred, then the topic is no longer selectable and the delay meets NFR-P3 (proposed <= 5 min; "immediately" requested, TBC).
- AC2: Given an HCP question that matched the retired topic, then the chatbot routes to another topic or returns the fallback.
- AC3: Given retirement, then the original record stays in the WORM archive and the action is audit-logged.
**NFRs:** NFR-P3, NFR-O1
**Compliance:** C2, C4
**Dependencies:** S2, S5
**Sources:** comment Medical Information lead
**Open questions:** Q1

### S7. Emit topic lifecycle events for analytics
**User story:** As a Business user (analytics), I want publish, update and retire events so that Power BI reports show topic changes alongside usage.
**Acceptance criteria**
- AC1: Given any publish, update, retire or rollback, then a masked event with topic ID, version, action, timestamp and result is emitted.
- AC2: Given events, then they contain no free-text HCP questions or PII/PHI.
- AC3: Given an event emission failure, then the sync still completes and the event is retried.
**NFRs:** NFR-O1, NFR-R2
**Compliance:** C1
**Dependencies:** MIC-4, MIC-2 (masking rules)
**Sources:** MIC-4; attachment req. 5
**Open questions:** none

## 3. Conflicts and gaps
| # | Conflict or gap | Side A | Side B | Risk | Resolution owner |
|---|---|---|---|---|---|
| G1 | Publish delay undefined | RFP: "minimum delay" | Medical Information lead: same day; minutes for urgent updates | AC cannot be tested; expectation gap | Product owner with Medical Information |
| G2 | Integration may not exist | Epic assumes button triggers sync | Docuvera admin: only nightly export today | Delay target not achievable | Solution Architect (S1 spike) |
| G3 | Skip regression tests for small changes | Product owner request | kb/04: gate is never skipped; MIC-3 blocks MIC-1 | Wrong-topic answers to HCPs | Product owner + Medical Information; recommend keeping the gate |
| G4 | "Retire immediately" | Medical Information lead | NFR-P3 proposed 5 min | Expectation gap | Product owner |
| G5 | Golden set not started | MIC-3 To Do, waiting for SMEs | S4 depends on it | Sync cannot go live | Delivery Manager |
| G6 | Masking threshold not agreed | MIC-2 recall 99% "proposed" | Events in S7 rely on masking | Compliance acceptance unclear | Compliance officer |

## 4. Questions for the client
1. Q1 - What publish and retire delay do you need, in minutes, for normal and for urgent safety updates? (S5, S6)
2. Q2 - Does Docuvera offer an API, webhook or custom action for "Transfer to chatbot", and can we get sandbox access? (S1, S2)
3. Q3 - Who approves a read-only service account for Docuvera, and what is the lead time? (S1)
4. Q4 - Do you accept that every change, including wording fixes, passes the regression gate? (S4)
5. Q5 - Can one trigger phrase belong to two topics, or must phrases be unique? (S3)

## 5. Traceability
| Source | Stories |
|---|---|
| Attachment req. 3 (automatic transfer, minimum delay) | S1, S2, S5 |
| Attachment req. 2, 4 (topics in Docuvera, no invented content) | S3 |
| Attachment req. 1, 8 (95% accuracy, retrain and test) | S4 |
| Attachment req. 5 (metrics for Power BI) | S7 |
| Attachment req. 10 (original data retained) | S6 |
| Comment Medical Information lead (retire immediately) | S6 |
| Comment IT security (EU, read-only account) | S1, S2 |
| MIC-3 (blocking) | S4 |

## 6. Definition of Ready check
| Story | DoR1 | DoR2 | DoR3 | DoR4 | DoR5 | DoR6 | DoR7 | DoR8 |
|---|---|---|---|---|---|---|---|---|
| S1 | Pass | Pass | Pass | Pass | TBC (sandbox access) | Pass | TBC | Pass |
| S2 | Pass | Pass | Pass | Pass | Fail (needs S1) | Fail (Q2) | TBC | Pass |
| S3 | Pass | Pass | Pass | Pass | Pass | TBC (Q5) | TBC | Pass |
| S4 | Pass | Pass | Pass | Pass | Fail (MIC-3 not started) | TBC (Q4) | TBC | Pass |
| S5 | Pass | Pass | TBC (delay target) | Pass | Fail (needs S4) | Fail (Q1) | TBC | Pass |
| S6 | Pass | Pass | TBC (delay target) | Pass | Fail (needs S5) | Fail (Q1) | TBC | Pass |
| S7 | Pass | Pass | Pass | TBC (masking threshold) | TBC (MIC-4) | Pass | TBC | Pass |

DoR7 is TBC for all stories by design: the team sizes stories, not the agent. Ready to start now: S1 (after sandbox access).

## 7. Proposed Jira changes (not executed)
| # | Action | Summary | Parent | Links |
|---|---|---|---|---|
| 1 | Create Story | Spike: confirm Docuvera integration options | MIC-1 | - |
| 2 | Create Story | Trigger sync when a content owner presses "Transfer to chatbot" | MIC-1 | is blocked by #1 |
| 3 | Create Story | Validate topic content before indexing | MIC-1 | - |
| 4 | Create Story | Regression gate before publish | MIC-1 | is blocked by MIC-3 |
| 5 | Create Story | Blue/green publish with one-step rollback | MIC-1 | is blocked by #4 |
| 6 | Create Story | Retire a topic | MIC-1 | - |
| 7 | Create Story | Emit topic lifecycle events for analytics | MIC-1 | relates to MIC-4 |
| 8 | Comment on MIC-1 | Summary: 7 stories, 6 conflicts/gaps, 5 client questions; S1 ready | - | - |

---
**Chat summary**
- 7 stories drafted (1 spike), all with Given/When/Then AC and NFR/compliance references.
- 6 conflicts or gaps, incl. a request to skip regression tests (declined per KB, flagged for decision).
- 5 client questions; the delay target (Q1) and Docuvera API (Q2) unblock most stories.
- DoR: S1 nearly ready; others blocked by S1, MIC-3 or Q1; sizing left to the team.
- Next step: review this draft, then run `/publish-to-jira MIC-1` and type APPROVE.
