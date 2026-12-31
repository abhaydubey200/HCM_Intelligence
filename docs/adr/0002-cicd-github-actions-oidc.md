# ADR-0002: CI/CD on GitHub Actions with OIDC to AWS and build-once promotion

Status: Proposed (founder to accept)
Date: 2026-12-31
Deciders: Founder; devops-sre, infrastructure-engineer, security-privacy-officer
Traces to: ADR-0001; constitution sections 5 and 6

## Context
One developer, no second reviewer, payroll customers who cannot tolerate a bad release on pay day, and enterprise buyers who will ask how code reaches production. The pipeline must replace missing human checks with automated gates and leave an audit trail.

## Options considered
### Option A: GitHub Actions with OIDC to AWS
Pros: code, reviews, checks and deploy approvals in one place; no stored cloud keys; environments with required reviewers give an approval record. Cons: depends on GitHub availability.
### Option B: AWS CodePipeline and CodeBuild
Pros: stays inside AWS. Cons: second system to learn and maintain; weaker pull-request integration.

## Decision
Option A, with these rules:

1. Trunk-based: short-lived branches, pull requests into `main`, squash merge. `main` protected by a ruleset: pull request required, required status check `CI passed`, no force push, no deletion, linear history.
2. CI on every pull request and on `main`: governance checks (constitution guard, style), backend lint (ruff), types (mypy strict), unit tests with coverage threshold, integration tests against PostgreSQL including the tenant-isolation suite, container build, Terraform format, validate, tflint and checkov. One aggregator job, `CI passed`, is the required check.
3. Security on every pull request and weekly: secret scanning (gitleaks), dependency audit (pip-audit), dependency review, CodeQL (Python and Actions), Dependabot for Actions, Python and Docker.
4. Supply chain: every third-party Action pinned to a full commit SHA with the version in a comment; workflow `permissions` default to read; images built once, pushed to ECR by digest, with SBOM and SLSA build provenance attestation.
5. Delivery: merge to `main` builds and pushes the image, runs migrations as a one-off ECS task, deploys the same digest to staging and smoke-tests it. A release tag `vX.Y.Z` promotes that exact digest to production after manual approval in the `production` environment, then smoke-tests and creates the GitHub release. Failed ECS deployments roll back through the deployment circuit breaker.
6. Infrastructure: Terraform plan on pull requests (read-only role); apply from `main` only, through the environment of the target account, with approval for production.
7. AWS access: OIDC roles per account, trust limited to this repository and to a branch or environment; read-only role for plans, apply role for infrastructure, deploy role for ECR and ECS.
8. Deploy windows: production deploys are blocked by the founder during customer payroll windows (`operations/payroll/calendar.md`).
9. Until AWS accounts exist, deploy jobs skip cleanly unless the repository variable `AWS_DEPLOY_ENABLED` is `true`.

## Consequences
Positive: every change to production has a PR, passing checks, an approval and a provenance record, which is the evidence auditors and enterprise customers ask for. Negative: a PR for every change, even for a solo founder; slower hotfixes (mitigated by a fast pipeline). Follow-up: frontend jobs when `frontend/` starts; import-boundary contracts when the second bounded context lands; load tests before the first payroll customer.

## Reversal cost and revisit trigger
Workflows are plain YAML and scripts; moving CI elsewhere takes days. Revisit if GitHub Actions minutes cost exceed budget or a customer contract requires CI inside our AWS accounts.

## Sources
- GitHub OIDC with AWS: https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services
- Security hardening for GitHub Actions (pinning to SHAs): https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
- Artifact attestations: https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations
- Accessed 2026-12-31.
