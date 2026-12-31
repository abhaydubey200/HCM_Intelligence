Document: 18 - DevOps & Deployment Architecture
Version: 0.2
Status: Draft
Owner: devops-sre
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0001, ADR-0002

# DevOps & Deployment Architecture

## 1. Environments

| Environment | AWS account | Purpose | Deploys | Data |
|---|---|---|---|---|
| local | none | Developer machine (`compose.yaml`) | manual | synthetic only |
| CI | GitHub runners | Tests with PostgreSQL service container | every PR | synthetic only |
| staging | `staging` | Pre-production, demos, pen tests | every merge to `main` | synthetic only |
| production | `production` | Customers | release tag + approval | customer data, ap-south-1 |
| shared | `shared` | ECR images, built once | every merge to `main` | none |

## 2. CI/CD

Workflows in `.github/workflows/`:

| Workflow | Trigger | What it does |
|---|---|---|
| `ci.yml` | PR, main, merge queue | Constitution guard; ruff and mypy; unit and integration tests with PostgreSQL; tenant-isolation suite must run and pass; coverage at least 80%; container build, smoke test, non-root check; Terraform fmt, validate, tflint; aggregator `CI passed` |
| `security.yml` | PR, main, weekly | gitleaks (checksum-verified binary), pip-audit, checkov on Terraform, dependency review |
| `codeql.yml` | PR, main, weekly | CodeQL for Python and GitHub Actions (public repo, or GHAS) |
| `infra.yml` | PR and main on `infra/terraform/**` | Plan per account on PRs; apply shared, staging, then production with approval |
| `deploy.yml` | main, tags `v*.*.*` | Build once to ECR with SBOM and provenance attestation; migrate; deploy by digest; smoke test; production on tags with approval; GitHub release |

Supply chain: all Actions pinned to commit SHAs (Dependabot keeps them current), default `contents: read`, OIDC to AWS, immutable ECR tags, scan on push.

Branch protection: ruleset on `main` requires a pull request and the `CI passed` check, blocks force pushes and deletion, and requires linear history.

## 3. Infrastructure as code

Terraform in `infra/terraform/` (see its README): `bootstrap/` per account, `modules/` (kms, network, ecr, database, app), `envs/` (shared, staging, production). State in S3 per account with native lock files. Only CI applies.

## 4. Observability and SLOs

- Logs: CloudWatch Logs per service, KMS-encrypted, 90 days staging and 365 days production; no personal data in logs.
- Metrics and alarms: ALB 5xx, unhealthy targets, SQS dead-letter queue, budget forecast; to SNS and email.
- To add before first payroll customer: SLOs per journey (login, attendance punch, payroll run completion, payslip availability) with burn-rate alarms; tracing with OpenTelemetry.

## 5. Release process

1. Merge to `main`; staging updates automatically.
2. Check staging; confirm no customer payroll window is open (`operations/payroll/calendar.md`).
3. Tag `vX.Y.Z`; approve `production`; watch the smoke test.
4. Rollback: redeploy the previous release tag (same flow), or rely on the ECS circuit breaker for failed rollouts. Database migrations are expand and contract, so the previous image keeps working.

## 6. Open items
- ALB access logs and S3 server access logs (checkov CKV_AWS_91, CKV_AWS_18): log bucket with the verified regional log-delivery principal.
- Documents bucket cross-region replication decision (CKV_AWS_144), with the DR runbook.
- Temporal hosting ADR; frontend hosting ADR (S3 and CloudFront).
- Import-boundary contracts between bounded contexts.
- Load test of a 5,000-employee payroll run.
