Document: Cell architecture
Version: 0.1
Status: Draft
Owner: platform-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Cell architecture

A cell is one independent copy of the data plane: API service, workers, PostgreSQL, queues, storage and monitoring.

## Current state
One cell per environment, defined by `infra/terraform/envs/staging` and `envs/production`. No tenant router and no placement metadata yet (no tenants exist).

## Rules
- Start with one production cell.
- The control plane records tenant-to-cell placement; routing is separate from business logic.
- Cells deploy and are monitored independently; a heavy tenant must not degrade others (per-tenant limits, then dedicated cell).
- Tenant migration between cells is a controlled, tested procedure.
- No multi-region active-active until a contract requires it; interfaces allow regional cells later.
