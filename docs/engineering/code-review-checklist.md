Document: Code review checklist
Version: 0.1
Status: Draft
Owner: code-reviewer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Code review checklist

- [ ] Requirement ID and acceptance criteria met.
- [ ] Right module; only published APIs or events across modules; `ModularityTests` passes.
- [ ] Tenant: identity-derived tenant, `TenantTransactions`, RLS in the same migration, cross-tenant test.
- [ ] Authorisation on the server for every operation; frontend hiding is not authorisation.
- [ ] Money in `BigDecimal` and `numeric`; payroll deterministic, idempotent, reproducible.
- [ ] Effective dating preserved; no history overwritten.
- [ ] Flyway migration expand-and-contract, reviewed for locks, tested.
- [ ] Outbox for events; idempotent consumers.
- [ ] Audit events for HR, payroll and access changes.
- [ ] No personal data in logs, metrics labels or traces; no secrets.
- [ ] DTOs, validation, standard errors, pagination for lists.
- [ ] Tests added and run; security checklist ([secure-sdlc.md](../security/secure-sdlc.md)) for sensitive changes.
- [ ] Docs and ADRs updated.
