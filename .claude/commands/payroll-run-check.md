---
description: Pre-run and post-run checklist for a customer's monthly payroll
argument-hint: <customer> <YYYY-MM> [pre | post]
---

Use the `payroll-operations-specialist` agent for $ARGUMENTS.

Pre-run: confirm cut-offs from `operations/payroll/calendar.md`, then check joiners, leavers, attendance completeness, arrears and retro, statutory master data, bank changes, and rule-pack version for the period. List blockers.

Post-run: variance report against last month with every variance above threshold explained, bank file reconciliation, statutory payments and returns due with dates (dates from `india-compliance-specialist`, with sources), and issues to log.

The customer approves the run. Save to `operations/payroll/runs/<customer>/<YYYY-MM>.md`.
