# ADR-0001: Deploy on AWS with a multi-account landing zone and managed services

Status: (application stack superseded by ADR-0003; AWS decisions stand) Proposed (founder to accept)
Date: 2026-12-31
Deciders: Founder; aws-cloud-architect, platform-architect, security-privacy-officer
Traces to: Strategy baseline 2026-12-31 (deployment models, data residency), report amendment on async consolidation

## Context
HCM Intelligence stores salary, bank, identity and attendance data for Indian employers, with DPDP duties from 13 May 2027 and enterprise buyers who ask for data residency, audit evidence and DR. The founder is the only operator, so the platform must be secure by default and need little hands-on operation. The constitution requires PostgreSQL with RLS, a modular monolith, S3-compatible storage and a control plane separate from the data plane.

## Options considered
### Option A: AWS, ECS Fargate, RDS PostgreSQL, SQS (managed first)
Pros: no servers or cluster to patch; strong Indian region presence (ap-south-1 Mumbai, ap-south-2 Hyderabad); mature IAM, KMS, audit and compliance tooling; AWS Marketplace route to enterprise buyers. Cons: some lock-in to ECS and SQS; NAT gateways and Multi-AZ databases are fixed monthly costs.
### Option B: AWS with EKS (Kubernetes)
Pros: portable, rich ecosystem. Cons: cluster upgrades, add-ons and node security are a part-time job on their own; too much for one operator now.
### Option C: A single VPS or PaaS outside AWS
Pros: cheapest start. Cons: weak answers to enterprise security questionnaires, residency and DR; migration later is costly.

## Decision
Option A.

1. Accounts (AWS Organizations, set up with AWS Control Tower): `management` (billing and organisation only), `security` (log archive and audit, delegated admin for GuardDuty, Security Hub, Config), `shared` (ECR images, CI artefacts), `staging`, `production`. Further accounts (sandbox, dedicated enterprise tenants, other regions) are added from the same Terraform.
2. Region: ap-south-1 for all Indian tenant data. Backups copied to ap-south-2. Residency is a tenant attribute in the control plane; non-India regions arrive with their country packs.
3. Compute: ECS on Fargate. Services: `api` (FastAPI behind an Application Load Balancer), `worker` (background jobs from SQS). Database migrations run as a one-off ECS task with the same image. Temporal for durable payroll workflows is decided in a later ADR (Temporal Cloud versus self-hosted) when the payroll run is built.
4. Data: RDS for PostgreSQL, Multi-AZ in production, encrypted with a customer-managed KMS key, master password managed in Secrets Manager, automated backups with point-in-time recovery, deletion protection. Application connects as a non-owner role without BYPASSRLS. Aurora is revisited when read scaling or faster failover justify it.
5. Storage: S3 bucket per environment for documents and exports, KMS-encrypted, versioned, public access blocked, TLS-only.
6. Messaging: SQS with dead-letter queues. Domain events leave the transactional outbox through the worker. Kafka only by a future ADR.
7. Edge and network: VPC across three Availability Zones with public, private-app and private-data subnets; ALB in public subnets behind AWS WAF managed rule groups; tasks and database in private subnets; gateway endpoint for S3; NAT gateway per AZ in production, single NAT in staging.
8. Identity: IAM Identity Center for humans with MFA; GitHub Actions reaches AWS only through OIDC roles (ADR-0002). No IAM users with access keys.
9. Observability: CloudWatch Logs (KMS-encrypted, retention set), Container Insights, alarms to SNS. Logs carry tenant IDs, never personal data.
10. Security baseline in every account: CloudTrail organisation trail to the security account, GuardDuty, Security Hub with AWS Foundational Security Best Practices, AWS Config, IAM Access Analyzer, S3 Block Public Access at account level, EBS encryption by default.
11. Cost control: AWS Budgets with alerts per account; tags `project`, `environment`, `owner`, `data-class` on every resource. Monthly estimate prepared with the AWS Pricing Calculator by `finance-controller`; NAT gateways, Multi-AZ RDS and WAF are the main fixed lines to watch.

## Consequences
Positive: secure baseline from day one, evidence for ISO 27001 and SOC 2 comes from CloudTrail, Config and Terraform; one operator can run it. Negative: fixed monthly cost before the first customer; ECS and SQS specifics in deployment code. Follow-up: ADR for Temporal hosting; ADR for frontend hosting (S3 and CloudFront); DR runbook with measured RPO and RTO (docs/19).

## Reversal cost and revisit trigger
Containers and PostgreSQL keep application code portable; moving to EKS or another cloud means rewriting Terraform and pipelines, roughly weeks not months. Revisit if: more than about 30 services, a need for Kubernetes-only tooling, or AWS cost exceeds the budget set by `finance-controller` for two consecutive quarters.

## Sources
- AWS Control Tower and multi-account guidance: https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html
- Amazon ECS on Fargate: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html
- RDS managed master passwords in Secrets Manager: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html
- AWS Regions (ap-south-1, ap-south-2): https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
- Accessed 2026-12-31. Service availability and prices to be confirmed before acceptance.
