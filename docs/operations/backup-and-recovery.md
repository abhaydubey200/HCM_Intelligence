Document: Backup and recovery
Version: 0.1
Status: Draft
Owner: database-reliability-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Backup and recovery

Full plan: [docs/19-disaster-recovery.md](../19-disaster-recovery.md). Procedure: [runbooks/restore-database.md](../runbooks/restore-database.md).

Summary: RDS automated backups with PITR (35 days production), AWS Backup daily copy to ap-south-2, S3 versioning. Targets are unmeasured until the first restore drill. Restores are tested, not only backups.
