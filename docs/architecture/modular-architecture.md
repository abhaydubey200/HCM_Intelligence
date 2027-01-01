Document: Modular architecture
Version: 0.1
Status: Draft
Owner: platform-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Modular architecture

## Rules (enforced where marked)
1. Each direct sub-package of `com.hcmintelligence` is an application module (Spring Modulith). Enforced: `ModularityTests`.
2. No cycles between modules. Enforced: `ModularityTests`.
3. Other modules use only a module's published API (top-level package types) or its events; internal sub-packages are private. Enforced: `ModularityTests`.
4. Each module owns its tables and schema; no direct access to another module's repositories.
5. Controllers are thin; business rules live in application and domain services; persistence behind repositories.
6. Tenant-owned data only through `TenantTransactions`. Enforced in part: ArchUnit forbids `TransactionTemplate` outside the tenancy module.
7. No floating point in production code. Enforced: ArchUnit and the constitution check.
8. No giant shared utility package with business logic.

## Microservice extraction
Only with an ADR showing independent scaling, release cadence, ownership, resource, reliability or security isolation. Size alone is not a reason.

## Layout (adapted to this repository)
`backend/src/main/java/com/hcmintelligence/<module>/` with `package-info.java` declaring `@ApplicationModule`. Planned platform modules: identity, tenant, subscription, authorisation, audit. Business modules as in [domain-map.md](domain-map.md).
