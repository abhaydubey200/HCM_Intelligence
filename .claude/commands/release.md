---
description: Prepare and check a release before it reaches customers
argument-hint: <version or release name>
---

Prepare release $ARGUMENTS. Run in this order and stop at the first failed gate:

1. `code-reviewer`: every change in the release approved.
2. `qa-engineer`: full test suite, tenant-isolation suite and payroll golden-dataset parity green (real output, not assumed).
3. `security-privacy-officer`: any change touching personal data, auth or tenancy reviewed.
4. `india-compliance-specialist`: any statutory change signed off with sources; no `UNVERIFIED` values in shipped code.
5. `devops-sre`: migration plan, rollback plan, backup taken, deploy window outside customer payroll cut-offs (check `operations/payroll/calendar.md`).
6. `help-content-writer`: customer release notes and help updates.
7. `docs-governor`: governing docs and traceability updated.

Output a release checklist with each gate's result in `docs/releases/$ARGUMENTS.md`. The founder approves the deploy; never deploy automatically.
