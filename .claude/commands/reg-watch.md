---
description: Check for regulatory changes and write impact notes
argument-hint: [India | country | topic]
---

Use the `regulatory-monitor` agent to check for changes in: $ARGUMENTS (default: India, all payroll and labour topics).

Check primary sources in `docs/regulatory/watchlist.md`. For each change found, write `docs/regulatory/changes/<date>-<topic>.md` with source, notification number, effective date, applicability, product impact and urgency. Then pass each note to `/compliance-check` for verification.

Finish with a summary: new changes, pending verifications, and effective dates in the next 90 days.
