---
description: Review the current change against the project constitution before merge
argument-hint: [files, folder or 'current diff']
---

Use the `code-reviewer` agent to review: $ARGUMENTS (default: the uncommitted diff).

Apply the full checklist in the agent definition (tenancy and RLS, effective dating, immutable payroll, Decimal money, outbox, audit events, import boundaries, statutory values, migrations, tests, security, AI limits). Run the existing tests and linters and report their real output.

Return: verdict (Approve / Request changes / Block), findings by severity with file:line, and the exact fix for each. If security findings exist, also run the `security-privacy-officer` agent on them.
