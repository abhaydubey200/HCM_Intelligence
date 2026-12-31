---
description: Triage a support ticket or the support queue
argument-hint: <ticket text or 'queue'>
---

Use the `customer-support-specialist` agent to triage: $ARGUMENTS.

Return: priority (P1 to P4) with the reason, affected customer and module, whether a payroll or statutory deadline is at risk, a suggested reply, and the next owner (build agent for bugs, `payroll-operations-specialist`, `implementation-lead`, or `/feature-intake`). Any suspected data exposure goes to `security-privacy-officer` and the founder immediately.

Never copy customer personal data into the repo or prompts; refer to records by ID.
