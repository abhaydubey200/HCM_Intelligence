Document: Deployment architecture
Version: 0.1
Status: Draft
Owner: aws-cloud-architect, devops-sre
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Deployment architecture

## Current state
AWS accounts: management, security, shared (ECR), staging, production (ADR-0001), not yet created. Per environment: VPC (3 AZ), ALB with WAF, ECS Fargate `api` service and `migrate` task, RDS PostgreSQL 18, SQS with DLQ, S3 documents, KMS, alarms, budgets; production adds AWS Backup copy to ap-south-2.

## Release flow
Merge to `main`: build the image once, push to ECR, attest; run the migrate task (Flyway as owner, then `hcm_app` login from its own secret); roll the API service; smoke-test `/readyz`. Tag `v*`: same digest to production after founder approval. Deploys are switched off until `AWS_DEPLOY_ENABLED=true`.

## Not yet in Terraform
AI service, workers, control plane, tenant router, observability stack.
