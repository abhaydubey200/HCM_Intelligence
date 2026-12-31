Document: Testing strategy
Version: 0.1
Status: Draft
Owner: qa-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Testing strategy

| Category | Tool | State |
|---|---|---|
| Unit | JUnit 5, pytest, Vitest | In place |
| Architecture | Spring Modulith verify, ArchUnit | In place |
| Integration with real dependencies | Testcontainers (PostgreSQL 18) | In place |
| Migration | Flyway on Testcontainers, catalogue check | In place |
| Tenant isolation | `TenantIsolationIT` | In place (reference table) |
| API contract | OpenAPI diff | Not started |
| Authentication and authorisation | JUnit | Not started (no auth yet) |
| Payroll golden datasets | JUnit | Not started |
| Workflow failure and retry | JUnit, Testcontainers | Not started |
| End-to-end browser | Playwright | Not started |
| Load | k6 | Not started |
| Security regression | JUnit attack tests | Backlog T-01 to T-34 in the threat model |

Rules: CI fails if the tenant isolation, catalogue and modularity suites do not run; never skip or suppress a failing test; never report a test that was not executed.
