# Infrastructure (AWS, Terraform)

Design: [ADR-0001](../../docs/adr/0001-aws-deployment-platform.md). Pipeline: [ADR-0002](../../docs/adr/0002-cicd-github-actions-oidc.md). First-time setup: [docs/aws/setup-runbook.md](../../docs/aws/setup-runbook.md).

| Path | Applied by | Purpose |
|---|---|---|
| `bootstrap/` | A human, once per account | State bucket, GitHub OIDC provider, CI roles (plan, apply, deploy) |
| `org/` | The founder, from the management account | Service control policies: no leaving the org, no root use, audit and detection cannot be switched off, state and keys protected, no IAM users |
| `envs/shared/` | CI (`shared-infra` environment) | ECR repository and its KMS key |
| `envs/staging/` | CI (`staging-infra` environment) | Network, ECS, RDS, SQS, S3, WAF, alarms, budget |
| `envs/production/` | CI (`production-infra`, approval required) | Same as staging, Multi-AZ, NAT per AZ, cross-region backups |
| `modules/` | Used by the environments | kms, network, ecr, database, app |

Rules: no console changes; plans on pull requests; apply only from `main` through the GitHub environment; `backend.hcl` and `terraform.tfvars` are created from the `.example` files and are not committed when they contain account details you prefer to keep private.
