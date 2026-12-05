# Compliance checklist (apply to every story that touches data or content)

| ID | Check |
|----|-------|
| C1 | No PII/PHI leaves the masking service unmasked (logs, analytics, models, tickets) |
| C2 | Original records go only to the WORM archive; retention 7 years default, legal hold overrides deletion (RFP req. 10) |
| C3 | Only MLR-approved topic versions can be published; version and approver are recorded |
| C4 | Every publish, unpublish and rollback is audit-logged and tamper-evident |
| C5 | AE cues route to the agreed AE message; never suppressed by a fallback |
| C6 | Data residency and processor terms confirmed (GDPR); BAA in place where HIPAA applies |
| C7 | Erasure requests vs immutable retention: handling agreed with client counsel (TBC) |
| C8 | Test data is synthetic; no production HCP questions in non-production environments |
