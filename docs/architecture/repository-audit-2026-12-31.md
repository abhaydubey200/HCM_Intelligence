Document: Repository audit, 2026-12-31
Version: 0.1
Status: Draft
Owner: platform-architect, security-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Repository audit, 2026-12-31

Scope: whole repository after the move to the Java core (this change). Classes per the engineering governance prompt. Security findings keep their IDs from [findings.md](../security/findings.md).

## Critical
| ID | Where | Problem | Impact | Correction | Complexity | State |
|---|---|---|---|---|---|---|
| AU-C1 | `infra/terraform/modules/app/main.tf` (was lines 11-14) | API connected as the RDS master owner, which bypasses RLS (SEC-2026-001, TI-01) | Any query bug could read every tenant | API uses `hcm_app` from its own secret; owner only in migrate task | Medium | Fixed in this change; verify on first deploy |

## High
| ID | Where | Problem | Impact | Correction | Complexity | Priority |
|---|---|---|---|---|---|---|
| AU-H1 | `backend/` | No authentication, authorisation or tenant derivation from identity | Cannot hold real data (gate G3) | IdP ADR, OIDC resource server, membership model | High | 1 |
| AU-H2 | GitHub settings | `staging`, `staging-infra`, `shared-infra` environments missing (SEC-2026-007) | Admin role reachable without approval | Create environments with branch policies and reviewers | Low | 2 |
| AU-H3 | `modules/app` | Migrate task shares the API task role; deploy role broad (SEC-2026-002, 009) | Privilege beyond need | Separate migrate role; narrow task definition and PassRole | Medium | 3 |
| AU-H4 | `envs/production`, `application.properties` | HTTP allowed without certificate; database TLS not verifying the server (`sslmode=require`) (SEC-2026-003) | Interception risk | Require certificate in production; `verify-full` with the RDS CA bundle | Low | 4 |
| AU-H5 | `backend/` | No outbox, audit store or OpenAPI contract | Constitution rules 8 and audit DoD not yet met | Build with the first module | Medium | 5 |
| AU-H6 | `modules/app`, `envs/staging` | Log retention below 180 days in India (SEC-2026-006) | CERT-In non-compliance once live | Raise retention | Low | 6 |

## Medium
| ID | Where | Problem | Correction | Complexity |
|---|---|---|---|---|
| AU-M1 | `bootstrap/main.tf` | Plan role can write state (SEC-2026-008) | Read-only state access | Low |
| AU-M2 | `.github/workflows/deploy.yml` | Tags unprotected; provenance not verified (SEC-2026-011) | Tag ruleset; `gh attestation verify` before production | Low |
| AU-M3 | `backend/` | No OpenTelemetry, metrics or tracing | Add OTel with the first module | Medium |
| AU-M4 | `TenantTableCatalogIT` | Checks RLS only, not mandatory audit columns or tenant-scoped keys | Extend when the first tenant table lands | Low |
| AU-M5 | Repository | No Playwright, k6, API contract tests | Add per testing strategy | Medium |
| AU-M6 | `modules/app` | Task role S3 and SQS scope, egress (SEC-2026-014, 015) | Per-tenant prefixes, endpoint policies | Medium |
| AU-M7 | `docs/04` to `docs/20` | Many governing documents still skeletons | Fill per roadmap | Medium |

## Low
| ID | Where | Problem | Correction |
|---|---|---|---|
| AU-L1 | Dockerfiles | Base images pinned by tag, not digest | Digest pinning with Dependabot |
| AU-L2 | `backend/pom.xml` | Empty generated metadata (url, licence, scm) | Fill or remove |
| AU-L3 | checkov skips | No review dates (SEC-2026-016) | Add dates |
| AU-L4 | `frontend/` | Vite skeleton only; Next.js 16 target needs an ADR with benefit and cost | Decide when the first screens start |

## Roadmap (incremental, each step independently verifiable)
1. AU-H2, AU-M1, AU-H4 (small infrastructure and settings fixes).
2. Identity provider ADR and authentication foundation (AU-H1), with authorisation tests.
3. Control plane tenant registry, audit module, outbox (AU-H5), OpenTelemetry (AU-M3).
4. First business module (organisation, then Core HR) with OpenAPI, catalogue check extension (AU-M4).
5. AWS bootstrap after G2 items close; then staging deploy and the first restore drill.
