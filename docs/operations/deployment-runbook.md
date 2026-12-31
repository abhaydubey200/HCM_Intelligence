Document: Deployment runbook
Version: 0.1
Status: Draft
Owner: devops-sre
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Deployment runbook

Procedure: [runbooks/deploy-and-rollback.md](../runbooks/deploy-and-rollback.md). First-time AWS setup: [aws/setup-runbook.md](../aws/setup-runbook.md).

Java-specific notes: the migrate task runs the same image with `SPRING_PROFILES_ACTIVE=migrate` and exits; it needs `HCM_DB_OWNER_*` (RDS master secret) and `HCM_APP_DB_PASSWORD` (secret `hcm-<env>/db/hcm_app`). To rotate the app password, increase `app_db_password_version` in Terraform, apply, then deploy (the migrate task sets the new password before the API rolls).
