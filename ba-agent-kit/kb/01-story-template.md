# Story template (team standard)

```
### S<n>. <Short title, verb first>
**User story:** As a <role from glossary>, I want <capability> so that <business outcome>.
**Acceptance criteria**
- AC1: Given <context>, when <action>, then <measurable result>.
- AC2: ...
**NFRs:** <IDs from kb/04-nfr-standards.md, with target values>
**Compliance:** <IDs from kb/05-compliance-checklist.md>
**Dependencies:** <Jira keys or story IDs>
**Sources:** <ticket key / comment role / attachment section / KB file>
**Open questions:** <numbered references to the client question list, or "none">
```

Rules
- One user-visible outcome per story. If a story needs "and" twice, split it.
- 3-7 acceptance criteria. Each criterion must be testable by QA without asking the BA.
- Negative and error paths are mandatory (at least one AC).
- Roles allowed: HCP, Content owner, Medical Information specialist, Business user (analytics), Support engineer, Compliance officer, System.
- Spikes: title starts with "Spike:", time-box in days, output is a decision, not code.
