# Restore the database

Restores never overwrite the running database. Restore to a new instance, check it, then switch.

## Point-in-time restore (same region)
1. Pick the target time (just before the incident) in UTC.
2. Restore: `aws rds restore-db-instance-to-point-in-time --source-db-instance-identifier hcm-production --target-db-instance-identifier hcm-production-restore-<date> --restore-time <UTC time> --db-subnet-group-name hcm-production --vpc-security-group-ids <db sg> --no-publicly-accessible` (check the flags against current AWS CLI documentation before running).
3. Verify: row counts for key tables, latest payroll run results, sample tenant checks through the application role.
4. Switch: point the ECS task configuration at the restored endpoint through Terraform (pull request, approval), or rename instances during a maintenance window.
5. Record the measured RPO and RTO in docs/19 section 3.

## From the DR copy (ap-south-2)
Use the latest recovery point in vault `hcm-production-dr`; restore into the DR VPC created by Terraform with region variables for ap-south-2.

## Drill
Quarterly, into an isolated account or VPC, with synthetic checks only; delete the restored instance afterwards.
