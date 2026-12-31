## What and why

Requirement ID: REQ-

## Type
- [ ] Core  - [ ] Configuration  - [ ] Country pack  - [ ] Industry pack  - [ ] Integration  - [ ] Premium module  - [ ] Docs or CI only

## Constitution checklist
- [ ] Tenant-owned tables have `tenant_id`, forced RLS and a tenant-isolation test
- [ ] HR history is effective-dated; nothing overwritten
- [ ] Completed payroll results untouched; corrections are retro or off-cycle
- [ ] Money uses `Decimal` / `numeric` only
- [ ] State changes emit audit events and go through the outbox
- [ ] No statutory value hard-coded or marked `UNVERIFIED`; compliance sign-off linked if statutory
- [ ] Migration reversible or forward-fix documented
- [ ] Docs, FRS section or ADR updated
- [ ] `/review-code` run and findings addressed

## How it was tested
