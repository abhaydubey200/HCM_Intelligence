Document: Enterprise readiness checklist
Version: 0.1
Status: Living document
Owner: devops-sre, grc-compliance-manager
Approvers: Founder
Last updated: 2026-12-31

# Enterprise readiness checklist

Status: **Done** (built and passing in CI), **Partial**, **Founder** (needs the founder's account, money or decision), **External** (needs an outside professional), **Later** (planned, not started).

## Repository and delivery
| Item | Status | Notes |
|---|---|---|
| CI: lint, types, tests, coverage gate, PostgreSQL integration, tenant isolation | Done | `ci.yml` |
| Migration and tenant table checks | Done | Flyway baseline; Testcontainers suites prove RLS isolation as `hcm_app` and that every tenant table has forced, fail-closed RLS |
| Module boundary and architecture rules | Done | Spring Modulith verification and ArchUnit in `./mvnw verify` |
| Container build, non-root, smoke test, vulnerability scan | Done | grype fails on fixable high and critical |
| Frontend lint, types, tests, build, npm audit | Done | React and TypeScript skeleton |
| Secret scan, dependency audit, IaC policy scan | Done | gitleaks, pip-audit, checkov |
| CodeQL and dependency review | Done | Repository made public on 2026-12-31 |
| Branch protection on `main` | Done | Ruleset `protect-main`: pull request, squash, linear history, `CI passed` and PR title checks required, no force push or deletion |
| Environments with required reviewers | Done | `production` and `production-infra` need founder approval |
| Secret scanning, push protection, private vulnerability reporting | Done | |
| Conventional PR titles, pre-commit hooks, Dependabot | Done | |
| Signed commits | Later | Enable with branch protection |

## AWS platform
| Item | Status | Notes |
|---|---|---|
| Terraform for network, ECS, RDS, SQS, S3, WAF, alarms, budgets, backups | Done | Validated and scanned in CI; never applied yet |
| Organisation guardrail SCPs | Done | `infra/terraform/org`, applied by the founder |
| AWS accounts, Control Tower, Identity Center | Founder | `docs/aws/setup-runbook.md` steps 1 to 3 |
| First apply and first deploy | Founder | Runbook steps 4 to 6 |
| Domain and TLS certificates | Founder | Runbook step 5 |
| ALB and S3 access logs | Later | docs/18 section 6 |
| Region deny control | Founder | Control Tower console |
| Temporal hosting, frontend hosting ADRs | Later | |

## Security and compliance
| Item | Status | Notes |
|---|---|---|
| Security headers, request IDs, JSON logs without personal data | Done | `hcm.core.observability` |
| Threat model | Later | `security-privacy-officer` |
| Penetration test | External | Before real personal data |
| ISO 27001 / SOC 2 | External | `grc-compliance-manager` programme first |
| DPDP compliance review | External | Lawyer, before customer data |
| Privacy policy, terms, DPA | External | Drafts by `legal-contracts-advisor`, lawyer approves |

## Operations
| Item | Status | Notes |
|---|---|---|
| DR targets, backup design, failover plan | Partial | Targets not yet measured; first restore drill pending |
| Runbooks: deploy, restore, incident, secrets, access | Done | `docs/runbooks/` |
| SLOs and burn-rate alerts | Later | Before first payroll customer |
| On-call and status page | Later | |
| Load test (5,000-employee payroll run) | Later | When the payroll engine exists |

## Product
| Item | Status | Notes |
|---|---|---|
| Walking skeleton (API, web app, database) | Done | |
| Release 1 features (core HR, attendance, leave, payroll) | Later | Start with `/weekly-plan` and the Master PRD |
