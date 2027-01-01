Document: Database architecture
Version: 0.1
Status: Draft
Owner: domain-architect, database-reliability-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Database architecture

## Baseline
PostgreSQL 18 (RDS, Multi-AZ in production, PITR, KMS). Flyway migrations in `backend/src/main/resources/db/migration`, applied by the one-off migrate task as the schema owner (`hcm_owner`). The API uses `hcm_app`.

## Current schema
`V1__baseline.sql`: role `hcm_app` (NOLOGIN until the migrate task sets its login), schema `core`, default privileges (DML only), `CREATE` revoked on `public`.

## Standards
Relational modelling with primary, foreign and unique keys; tenant-aware composite keys; `numeric` money; `timestamptz` in UTC; effective dating with valid-time and transaction-time where history matters; keyset pagination for large traversals; reviewed query plans for heavy paths; expand-and-contract migrations; no irreversible production migration without a recovery plan; transactional and analytical workloads separated.

## Connection management
HikariCP, default pool 10 per task (`HCM_DB_POOL_SIZE`). Pool size times task count must stay within the RDS connection limit; RDS Proxy only by ADR.
