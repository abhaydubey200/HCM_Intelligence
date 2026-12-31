---
description: Monthly security posture review across code, pipeline, AWS and access
argument-hint: [yyyy-mm]
---

Security posture review for: $ARGUMENTS (default: last month)

1. `cloud-security-engineer`: Security Hub score and new failed controls, GuardDuty findings, IAM Access Analyzer external access, public resources, checkov skips due for review.
2. `vulnerability-manager`: open findings by severity, overdue items, mean time to remediate, exceptions expiring.
3. `supply-chain-security-engineer`: unpinned Actions, Dependabot backlog, base image age, attestation verification status.
4. `identity-access-engineer`: MFA coverage, stale accounts, admin role holders, leaver removals.
5. `detection-response-engineer`: alerts and incidents, noisy or missing detections, tabletop exercise due.
6. `security-privacy-officer` writes `docs/security/posture/<yyyy-mm>.md` with a red, amber, green status per area and the top five actions for next month, then `delivery-manager` schedules them.
