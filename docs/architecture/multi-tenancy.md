Document: Multi-tenancy
Version: 0.1
Status: Draft
Owner: platform-architect, security-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Multi-tenancy

## Model
Hybrid. Standard tenants share the application and a PostgreSQL cluster per cell with RLS. Enterprise tenants may get a dedicated database, cluster or cell when the contract requires it. Not schema-per-tenant; not database-per-small-tenant.

## Controls
| Control | State |
|---|---|
| `TenantTransactions` applies `app.tenant_id` with `set_config(..., true)` per transaction | Implemented |
| Fail-closed policy with `NULLIF(current_setting('app.tenant_id', true), '')::uuid` | Implemented (reference table in tests) |
| API connects as `hcm_app`: no BYPASSRLS, owns nothing, cannot create objects | Implemented in code and Terraform; verified by `TenantIsolationIT`; not yet deployed |
| Catalogue check: every `tenant_id` table has RLS enabled and forced with the fail-closed policy | Implemented (`TenantTableCatalogIT`) |
| Tenant from verified identity only | Not built (authentication, gate G3) |
| Mandatory audit columns, tenant-scoped unique and foreign keys | Rule in CLAUDE.md; catalogue check to be extended when the first table lands |
| Tenant-scoped cache, storage keys, search, jobs, AI retrieval | Not built |

## Tests (Testcontainers, PostgreSQL 18)
Reads, inserts, updates, deletes and tenant moves across tenants; no tenant context sees nothing; context does not leak on a pooled connection; app role cannot disable RLS; role attributes; password stored only as a SCRAM hash. Still to add with features: exports, attachments, reports, background jobs, cache.

Threat model: [tenant-isolation-access-foundation](../security/threat-models/tenant-isolation-access-foundation.md).
