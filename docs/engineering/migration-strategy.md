Document: Migration strategy
Version: 0.1
Status: Draft
Owner: platform-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Migration strategy

## 2026-12-31: Python core to Java core (ADR-0003)
Done as a single change because no business functionality existed. Inventory before the move: health probes, tenant session helper, one Alembic migration (role and schema), observability middleware, unit and RLS tests. Each was carried over: probes became Actuator `/livez` and `/readyz`; the tenant helper became `TenantTransactions`; the Alembic baseline became `V1__baseline.sql` with the same statements; the middleware became `RequestCorrelationFilter`; the RLS tests were rewritten with Testcontainers and extended. The Python service now lives in `intelligence/` for AI only.

## Future migrations
Strangler approach; one authoritative source of truth per domain; no dual writes without a consistency design; backward-compatible APIs; tested data migration with rollback.
