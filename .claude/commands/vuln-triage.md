---
description: Triage new security findings and check remediation SLAs
argument-hint: [source or finding, or 'all']
---

Vulnerability triage: $ARGUMENTS

1. `vulnerability-manager`: collect open findings from the named source, or from all sources (CodeQL and Dependabot alerts, dependency review, pip-audit, npm audit, grype, checkov, Security Hub, private vulnerability reports, pentest reports).
2. De-duplicate, confirm exploitability with `appsec-engineer` or `cloud-security-engineer`, and rate severity using the policy in `docs/security/vulnerability-management.md`.
3. Assign owner and due date from the SLA table; update `docs/security/findings.md` with IDs only (detail stays in private advisories).
4. List overdue items and expiring exceptions for the founder, then the top three fixes for this week.
