# Glossary (use these terms exactly)

| Term | Meaning |
|------|---------|
| HCP | Health care professional using the chatbot on GMI Oncology websites. Anonymous; no login in release 1. |
| GMI | Global Medical Information, the client business unit. |
| Topic | An approved, pre-written medical information answer stored in Docuvera, with trigger phrases. The chatbot never writes its own answers. |
| Trigger phrase | Example wording that should route an HCP question to a topic. |
| Routing | Selecting the topic that matches an HCP question (intent classification). |
| Fallback | The response when no topic is selected with enough confidence: contact options for Medical Information. |
| Docuvera | The client's structured content management system (the RFP calls it "medical CRM"). Source of truth for topics. |
| Transfer to chatbot | The button a content owner presses in Docuvera to publish a topic version to the chatbot. |
| Sync pipeline | The automated flow Docuvera -> validate -> index -> regression test -> publish. |
| Golden set | Client-owned, version-controlled set of labelled HCP questions used to measure routing accuracy. |
| Regression gate | Automated check that a release does not reduce routing accuracy on the golden set. |
| Blue/green publish | Switching the live topic index in one step, with one-step rollback. |
| AE | Adverse event. Any question describing a possible AE must trigger the agreed AE message. |
| MLR | Medical, Legal, Regulatory review that approves content before it is published in Docuvera. |
| PII/PHI | Personal / protected health information. Masked before any processing, logging or analytics. |
| WORM archive | Write-once storage keeping original records unchanged for 7 years or longer under legal hold. |
