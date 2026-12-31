---
description: Quarterly governance, risk and compliance review
argument-hint: <YYYY-Qn>
---

Quarterly GRC review for $ARGUMENTS.

1. `grc-compliance-manager`: access review (AWS Identity Center, GitHub, SaaS tools), risk register update, vendor and subprocessor review, policy review dates, evidence collected into `grc/evidence/$ARGUMENTS/`.
2. `database-reliability-engineer`: restore drill from production backup into an isolated account, with measured RPO and RTO.
3. `security-privacy-officer`: open security findings, dependency and image scan trends, pen test status.
4. `finance-controller`: AWS cost by account versus budget.

Output a summary with gaps and owners in `grc/reviews/$ARGUMENTS.md`.
