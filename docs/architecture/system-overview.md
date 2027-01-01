Document: System overview
Version: 0.1
Status: Draft
Owner: platform-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# System overview

## 1. Shape
Modular core, multi-tenant SaaS, cell-based deployment, selective microservices, AI intelligence layer (ADR-0003).

```
Browser (React)  ->  WAF  ->  ALB  ->  Core API (Java, Spring Boot, Spring Modulith)  ->  PostgreSQL 18 (RLS)
                                         |   outbox -> SQS -> workers (planned)
                                         +-> AI service (Python FastAPI, planned behind core authorisation)
Control plane (tenants, billing, placement) : planned, separate from the tenant data plane
```

## 2. Current state (what exists on 2026-12-31)
| Part | State |
|---|---|
| Core API `backend/` | Probes (`/livez`, `/readyz`), request ID and security headers, tenancy module (`TenantTransactions`), Flyway baseline creating `hcm_app` and schema `core`, migrate mode. No business modules, no authentication |
| AI service `intelligence/` | FastAPI skeleton with probes and JSON logs. No AI features |
| Frontend `frontend/` | React + TypeScript skeleton calling a health endpoint |
| Infrastructure | Terraform for one cell per environment (staging, production) plus shared ECR and org guardrails. Never applied |
| CI/CD | Lint, tests, Testcontainers isolation suites, architecture checks, container scan, IaC scan, CodeQL, deploy pipeline gated off |

## 3. Target (by phase)
1. Foundation: authentication (IdP ADR), control plane tenant registry, audit store, outbox.
2. Release 1 modules: Core HR, organisation, attendance, leave, payroll (India country pack).
3. Intelligence and analytics: semantic layer, analytical store by ADR, copilots.
4. Scale: more cells, enterprise dedicated cells, regional cells when contracts require them.

Related: [domain-map.md](domain-map.md), [multi-tenancy.md](multi-tenancy.md), [deployment-architecture.md](deployment-architecture.md), [repository-audit-2026-12-31.md](repository-audit-2026-12-31.md).
