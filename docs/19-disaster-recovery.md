Document: 19 - Disaster Recovery & Business Continuity
Version: 0.2
Status: Draft (targets, not yet measured)
Owner: devops-sre, database-reliability-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0001; infra/terraform/envs/production

# Disaster Recovery & Business Continuity

Targets below are design targets. They become commitments only after a restore drill has measured them; record each drill in section 3. Do not put these numbers in contracts until then.

## 1. RPO/RTO by tier

| Tier | Data or service | Target RPO | Target RTO | Mechanism |
|---|---|---|---|---|
| 1 | Production database (HR history, payroll results) | 5 minutes | 4 hours | RDS Multi-AZ, automated backups with point-in-time recovery (35 days) |
| 1 | Region loss (ap-south-1) | 24 hours | 24 hours | Daily AWS Backup copy to ap-south-2; Terraform rebuild in ap-south-2 |
| 2 | Documents bucket (S3) | 0 for deletes (versioning) | 4 hours | Versioning, 90-day noncurrent retention; replication decision pending |
| 2 | API service | n/a (stateless) | 30 minutes | Redeploy last good image digest |
| 3 | CI/CD and repository | n/a | 1 day | GitHub; local clones; Terraform state versioned in S3 |

## 2. Backup strategy

- RDS automated backups and PITR: 35 days production, 7 days staging (`modules/database`).
- AWS Backup plan `hcm-production`: daily at 20:00 UTC, kept 35 days, copied to vault `hcm-production-dr` in ap-south-2 with its own KMS key.
- S3 versioning on documents and Terraform state buckets; state buckets protected by organisation SCP.
- Keys: customer-managed KMS keys with rotation; deletion blocked by SCP except for the apply role, with a 30-day window.
- Not yet covered: immutable (vault lock) backups; decide with `grc-compliance-manager` before the first enterprise contract.

## 3. Restore drills

Quarterly (`/quarterly-grc`), and before the first customer go-live. Procedure in [runbooks/restore-database.md](runbooks/restore-database.md).

| Date | Scenario | Measured RPO | Measured RTO | Result | Actions |
|---|---|---|---|---|---|
| (none yet) | | | | | |

## 4. Regional failover

Manual and rehearsed, not automatic. Declare a regional disaster only when AWS confirms a prolonged ap-south-1 outage. Steps: restore the latest copied snapshot in ap-south-2, apply Terraform with the region and AZ variables for ap-south-2, deploy the last release digest (replicate ECR first), update DNS. Indian tenant data stays in India.

## 5. Payroll period continuity

- No production deploys or infrastructure changes inside any customer's payroll window (`operations/payroll/calendar.md`).
- Heightened monitoring from attendance cut-off to payslip release.
- If the platform is down on pay day: customers receive the last approved bank file and payslips from the documents bucket; `payroll-operations-specialist` coordinates manual fallback.

## 6. Incident communication

Severity, roles and customer updates follow [runbooks/incident-response.md](runbooks/incident-response.md) and `/incident`. Personal-data incidents also follow the DPDP and CERT-In reporting timelines, confirmed from primary sources by `security-privacy-officer` at the time.

## Change log
- 0.2 (2026-12-31): targets, backup design, drill log, failover and payroll continuity.
