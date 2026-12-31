---
description: Run a production incident: triage, communicate, resolve, review
argument-hint: <what is happening>
---

Production incident: $ARGUMENTS

1. `devops-sre` leads: severity (SEV1 customer payroll or data at risk, SEV2 major feature down, SEV3 degraded), timeline started, current hypothesis, mitigation (roll back to the previous image digest first if a deploy is suspected).
2. If it may be a security incident (attack, leaked credential, unexpected access) or personal data may be exposed: `detection-response-engineer` contains and preserves evidence using `docs/security/detection/` playbooks, and `security-privacy-officer` is involved immediately, with DPDP and CERT-In reporting timelines checked from primary sources.
3. `customer-support-specialist`: customer update drafts at start, every update interval, and resolution. The founder sends them.
4. After resolution: post-incident review in `docs/incidents/<date>-<slug>.md` with timeline, root cause, what went well, action items with owners. No blame.
