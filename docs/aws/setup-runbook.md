Document: AWS setup runbook (first time)
Version: 0.1
Status: Draft
Owner: aws-cloud-architect, infrastructure-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0001, ADR-0002

# AWS setup runbook

Do these steps once, in order. Steps marked **Founder** need a human with the AWS root or management account; nothing here is done by CI until step 7. Check every console step against current AWS documentation, because consoles change.

## 1. Organisation and accounts (Founder, console)
1. Create the management AWS account with a company email alias. Turn on MFA for the root user, then stop using root.
2. In the management account, set up **AWS Control Tower** in region **ap-south-1**. It creates AWS Organizations, the Log Archive and Audit accounts (use these as the `security` account pair), an organisation CloudTrail and AWS Config.
3. With Control Tower Account Factory, create three more accounts: `shared`, `staging`, `production`. Use separate email aliases.
4. In **IAM Identity Center**, create your user with MFA and give yourself `AdministratorAccess` in each account. Sign in through the access portal from now on.
5. From the Audit account, enable organisation-wide **GuardDuty**, **Security Hub** (AWS Foundational Security Best Practices standard) and **IAM Access Analyzer**.
6. In each workload account, check that **S3 Block Public Access** (account level) and **EBS encryption by default** are on.
7. In Billing, turn on cost allocation tags `project`, `environment`, `owner`, `data-class`.

## 2. Bootstrap each account (Founder, terminal, once)
Install Terraform 1.17.x and the AWS CLI, sign in with `aws sso login`, then for each account:

```
cd infra/terraform/bootstrap
terraform init
terraform apply -var account_kind=shared   -var environment=shared      # in the shared account
terraform apply -var account_kind=workload -var environment=staging     # in the staging account
terraform apply -var account_kind=workload -var environment=production  # in the production account
```

Use a separate working copy or `terraform workspace` per account so the local bootstrap states do not mix. Each run creates the state bucket `hcm-tfstate-<account-id>-ap-south-1`, the GitHub OIDC provider, and roles `hcm-github-plan`, `hcm-github-apply`, `hcm-github-deploy`. Keep the bootstrap state files safe (they are small; store them encrypted outside the repo or migrate them into the state bucket).

## 3. GitHub repository settings (Founder, or the session with admin rights)
Repository variables (Settings, Secrets and variables, Actions, Variables):

| Variable | Value |
|---|---|
| `AWS_REGION` | `ap-south-1` |
| `AWS_SHARED_ACCOUNT_ID` | shared account ID |
| `AWS_STAGING_ACCOUNT_ID` | staging account ID |
| `AWS_PRODUCTION_ACCOUNT_ID` | production account ID |
| `ALARM_EMAIL` | where alarms and budget alerts go |
| `STAGING_CERTIFICATE_ARN`, `PRODUCTION_CERTIFICATE_ARN` | ACM certificates (step 5), empty at first |
| `TF_INITIAL_IMAGE` | set in step 6 |
| `AWS_DEPLOY_ENABLED` | `true` only when steps 1 to 6 are done |

No AWS secrets are stored in GitHub; OIDC replaces them.

Environments (Settings, Environments): `shared-infra`, `staging-infra`, `production-infra`, `staging`, `production`. Add yourself as required reviewer on `production-infra` and `production`, and limit both to the `main` branch and `v*` tags respectively.

## 4. Shared infrastructure
Merge a pull request touching `infra/terraform/` (or run the Infrastructure workflow manually). The `shared-infra` apply creates the ECR repository `hcm-api`.

## 5. Domain and certificates (Founder)
Register or move the domain to Route 53 (or keep your registrar and delegate a subdomain). Request ACM certificates in ap-south-1 for `api.staging.<domain>` and `api.<domain>` in the staging and production accounts, validate by DNS, and put the ARNs in the variables from step 3.

## 6. First image, then the environments
1. Set `AWS_DEPLOY_ENABLED=true` and run the Deploy workflow on `main`: the `image` job pushes the first image. The staging deploy job fails at this point because staging does not exist yet; that is expected.
2. Copy the pushed image reference (`<shared-id>.dkr.ecr.ap-south-1.amazonaws.com/hcm-api:<sha>`) into `TF_INITIAL_IMAGE`.
3. Run the Infrastructure workflow: it applies `staging-infra`, then waits for your approval on `production-infra`.
4. Point DNS records at the load balancers (`alb_dns_name` output).
5. Re-run the Deploy workflow; staging deploys and smoke-tests.

## 7. Normal operation
- Every merge to `main`: CI, image build, staging deploy.
- Production: create tag `vX.Y.Z` on a commit already running in staging; approve the `production` environment; the same digest goes live and a GitHub release is published.
- Infrastructure: pull request shows the plan; merge applies to shared and staging; production waits for approval.

## 8. Before the first real customer data
- Penetration test of staging (external tester).
- Restore drill from a production backup into an isolated account; record RPO and RTO in `docs/19-disaster-recovery.md`.
- Create the application database role without table ownership or BYPASSRLS (first migration), and switch the app secret to it.
- Review AWS Budgets thresholds with `finance-controller`.
