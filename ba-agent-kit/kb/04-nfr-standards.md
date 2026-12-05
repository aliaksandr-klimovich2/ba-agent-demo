# NFR standards (project defaults; "proposed" until the client confirms)

| ID | Area | Default target | Source |
|----|------|----------------|--------|
| NFR-P1 | Chat response time | p95 <= 3 s, hard limit 6 s then fallback | RFP req. 9 |
| NFR-P2 | Topic publish delay | Proposed <= 5 min from "Transfer to chatbot" to live; TBC until Docuvera integration spike | RFP req. 3 (says "minimum delay") |
| NFR-P3 | Topic unpublish delay | Proposed <= 5 min; TBC | Team default |
| NFR-A1 | Routing accuracy | >= 95% correct topic on the golden set | RFP req. 1 |
| NFR-A2 | Wrong-topic rate | <= 2% on the golden set (proposed) | Team default |
| NFR-R1 | Availability | 99.5% monthly for the chat service (proposed) | Team default |
| NFR-R2 | Sync resilience | Idempotent, retried, dead-letter queue, daily reconciliation | Team default |
| NFR-S1 | Security | TLS 1.2+, encryption at rest, least-privilege service accounts | Team default |
| NFR-O1 | Observability | Every sync run logged with topic ID, version, result, duration | Team default |
| NFR-D1 | Devices | Desktop, tablet, mobile; browser/OS matrix TBC | RFP req. 7 |

Rule: a quality gate (NFR-A1/A2 regression check) is never skipped, including for small wording changes.
