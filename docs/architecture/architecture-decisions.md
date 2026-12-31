Document: Architecture decisions
Version: 0.1
Status: Draft
Owner: platform-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Architecture decisions

ADRs live in one place, [docs/adr/](../adr/README.md). This page summarises them.

| ADR | Decision | Status |
|---|---|---|
| 0001 | AWS multi-account landing zone, ECS Fargate, RDS PostgreSQL, ap-south-1 first | Proposed (application stack superseded by 0003) |
| 0002 | GitHub Actions with OIDC, build once, promote by digest | Proposed |
| 0003 | Java 25 and Spring Boot 4.2 modular monolith core, Python AI service, PostgreSQL 18, change control | Accepted |

Decisions still needed (from the threat model): identity provider and token model (D1 to D5), application database credential model (D11, interim: dedicated secret, implemented), audit store design, outbox implementation, analytical store.
