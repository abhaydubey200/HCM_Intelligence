# HCM Intelligence: Architecture Validation (Python/FastAPI, PostgreSQL, Celery, Temporal, AI service), as of 31 Dec 2026

Scope note: Research budget was about 16 tool calls. Items marked "not fetched this session" are from the researcher's background knowledge of primary docs. Verify them before an ADR cites them as fact. Vendor-authored comparisons are flagged.

## 1. Multi-tenancy: PostgreSQL RLS at scale, pooling, leakage, pool/bridge/silo tiering, sharding

### Takeaway
RLS works as a defence-in-depth backstop in a pooled model. Do not make it the only isolation control. The real risks are operational: owner/superuser bypass, missing `SET LOCAL`, policy functions evaluated per row, and policies drifting outside migrations. AWS guidance explicitly endorses hybrid tiering: pool by default, silo for large or regulated tenants. That maps well to an HCM range from 5 to 100,000+ employees.

### Cited Findings
- AWS SaaS Lens defines three isolation patterns. Silo gives the strongest isolation at the highest cost and complexity. Pool gives the least isolation at the lowest cost. Bridge is a mixed mode, because "SaaS businesses aren't always exclusively silo or pool" — [AWS SaaS Lens: Bridge model](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/bridge-model.html); [Silo isolation](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-isolation.html); [Pool isolation](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/pool-isolation.html)
- AWS Solutions guidance describes a hybrid: siloed infrastructure for high-traffic customers, with quieter customers co-located in bridge or pool — [Guidance for Multi-Tenant Architectures on AWS](https://docs.aws.amazon.com/solutions/multi-tenant-architectures-on-aws/?trk=sl_card)
- The AWS storage whitepaper maps "bridge" to a schema per tenant, but it is marked historical reference only — [AWS SaaS Storage Strategies: partitioning models](https://docs.aws.amazon.com/whitepapers/latest/multi-tenant-saas-storage-strategies/saas-partitioning-models.html)
- Cross-tenant access prevention is its own SaaS Lens best-practice area — [SaaS Lens: Preventing cross-tenant access](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/preventing-cross-tenant-access.html)
- PlanetScale's RLS pitfalls ([source](https://planetscale.com/blog/rls-sounds-great-until-it-isnt)):
  - Policies are evaluated per row, so a function in a policy runs for every scanned row.
  - Wrapping a STABLE function call such as `current_setting()` in a subquery turns it into a cached InitPlan. In their EXPLAIN example the estimated cost fell from 34828.68 to 10095.69, more than 3x, and the measured latency gap was larger.
  - Table owners bypass RLS unless `ALTER TABLE ... FORCE ROW LEVEL SECURITY` is set. SUPERUSER always bypasses it, and SECURITY DEFINER functions run as their owner and skip RLS.
  - PgBouncer loses role identity, so tenant context has to be set per transaction. `SET LOCAL` does not work in `statement` pool mode, only in `session` or `transaction` mode.
  - If `SET LOCAL app.tenant_id` is omitted, `current_setting()` returns an empty string or throws an error, depending on how the policy is written.
  - Tests can pass under a non-owner role while production runs as the owner.
  - Policies live in `pg_policies`, and migration tools often fail to track them, so they drift.
  - RLS does not stop noisy-neighbour CPU abuse.
  - PlanetScale "typically recommend[s] against relying on Postgres RLS" and prefers authorization in the application layer. This is a vendor opinion, and PlanetScale's own products bias it.
- Practitioner sources:
  - Use `SET LOCAL` rather than `SET` under transaction pooling, because a plain `SET` can carry tenant context over to the next request on a pooled connection — [dev.to: RLS for multi-tenant SaaS](https://dev.to/software_mvp-factory/row-level-security-in-postgresql-multi-tenant-data-isolation-for-your-saas-without-a-query-change-57bb)
  - Django needs `ATOMIC_REQUESTS` for `SET LOCAL` to apply — [django-rls-tenants: connection pooling](https://dvoraj75.github.io/django-rls-tenants/guides/connection-pooling)
  - Experience reports conflict. One team abandoned RLS after growth ([dev.to](https://dev.to/canu/why-we-stopped-using-row-level-security-after-1m-rows-4dpb)); another found schema-per-tenant cost 170% more than RLS ([kubaik](https://kubaik.github.io/schema-per-tenant-cost-us-170-more-than-rls/)). Neither publishes reproducible benchmarks.
- An AWS Prescriptive Guidance page on RLS for multi-tenant managed PostgreSQL appeared in search results, but the fetch returned 404, so its content is unverified — [AWS Prescriptive Guidance (404 at fetch)](https://docs.aws.amazon.com/prescriptive-guidance/latest/saas-multitenant-managed-postgresql/rls.html)
- PostgreSQL 19, released 2026-11-19, lists no RLS changes in its release notes — [PostgreSQL 19 release notes](https://www.postgresql.org/docs/current/release-19.html)

### Inferences
- ADR recommendation: make `tenant_id` the leading column of every tenant-scoped PK and index.
  - Enforce tenancy in three layers: a scoped repository/ORM layer, RLS with `FORCE ROW LEVEL SECURITY`, and policies written as `tenant_id = (SELECT current_setting('app.tenant_id', true))::uuid`. The subquery gives the InitPlan caching benefit.
  - The app runtime role must not own the tables and must not have BYPASSRLS. Use a separate migration/owner role, and a separate audited BYPASSRLS role only for platform operations.
  - Set the tenant with `SET LOCAL` (or `set_config(..., true)`) inside every transaction, from one SQLAlchemy session event hook.
  - Fail closed: if the tenant setting is missing, the policy should match zero rows or raise an error. It must never match all rows.
- Add CI tests that:
  - run the suite as the real runtime role;
  - assert every tenant table has RLS enabled and forced, by querying `pg_class.relrowsecurity` and `relforcerowsecurity`;
  - check `pg_policies` against a declared manifest so policy drift is caught;
  - fuzz cross-tenant reads.
- Tiering for HCM:
  - Pool (shared DB with RLS) for SMB.
  - Silo (a dedicated database or cluster per tenant on the same code and migrations) for enterprise, data-residency or regulated tenants. This is the "hybrid" pattern AWS describes.
  - Avoid schema-per-tenant at scale (thousands of tenants), because migration fan-out and catalog bloat grow with tenant count. This is background knowledge, not verified this session.
- Background jobs (Celery/Temporal workers) are the most likely leakage path. Every task payload must carry `tenant_id`, and the worker must open a tenant-scoped transaction. Reject any task without one.
- Citus or tenant sharding: designing `tenant_id` into every PK and FK now keeps the option open of distributing by `tenant_id` later (Citus distributed tables with co-location). Not fetched this session; verify against current Citus docs and the Azure Cosmos DB for PostgreSQL status.

### Gaps
- No reproducible, independent benchmark of RLS overhead at 100M+ rows was found.
- The PostgreSQL RLS doc page (ddl-rowsecurity) and the PgBouncer docs were not fetched.
- The AWS Prescriptive Guidance RLS page returned 404.
- No Citus 2026 status or production tenant-sharding case study (Notion, Figma) was retrieved this session.

## 2. Effective-dated and bitemporal HR data; PostgreSQL temporal features; Workday effective dating

### Takeaway
PostgreSQL 18+ natively supports application-time ("valid time") keys: `WITHOUT OVERLAPS` primary/unique keys and `PERIOD` foreign keys. It has no system or transaction time, so bitemporality still needs app or trigger logic. `UPDATE/DELETE ... FOR PORTION OF` is not in the PostgreSQL 19 release notes, and one source says it was reverted during beta. HCM must implement period-splitting in application code. Workday's model pairs an effective date with an "entry moment" (transaction time) on every business-process event. That is effectively bitemporal, and the blueprint should copy it.

### Cited Findings
- Temporal keys in the official docs ([PostgreSQL docs: temporal tables, v19 "current"](https://www.postgresql.org/docs/current/ddl-temporal-tables.html)):
  - Primary/unique keys: `PRIMARY KEY (product_no, valid_at WITHOUT OVERLAPS)`, backed by GiST, which requires `btree_gist`. Empty ranges are forbidden.
  - Foreign keys: `FOREIGN KEY (id, PERIOD valid_at) REFERENCES t (id, PERIOD valid_at)`. The referenced history must cover the child's period, and several referenced rows together can satisfy that.
  - Only `NO ACTION` is supported for temporal FKs, not CASCADE, RESTRICT, SET NULL or SET DEFAULT.
  - The docs state: "PostgreSQL does not currently support system time, but it could be emulated using triggers."
- The feature shipped in PostgreSQL 18, which introduced temporal constraints — [Neon: PG18 temporal constraints](https://neon.com/postgresql/18/temporal-constraints); [Aiven blog, Oct 2025](https://aiven.io/blog/exploring-how-postgresql-18-conquered-time-with-temporal-constraints)
- The range column with `WITHOUT OVERLAPS` must be the last column in the key — [Npgsql docs](https://www.npgsql.org/efcore/misc/temporal-constraints.html)
- PostgreSQL 19 was released 2026-11-19 ([release notes](https://www.postgresql.org/docs/current/release-19.html)):
  - The temporal items are only a new temporal-tables documentation section and `range_minus_multi()` / `multirange_minus_multi()`.
  - No `FOR PORTION OF` is listed.
- `FOR PORTION OF` status:
  - It was committed on 1 April 2026 — [pgsql-committers](https://www.postgresql.org/message-id/E1w7z1F-002UHl-1i@gemulon.postgresql.org); [depesz](https://www.depesz.com/?p=4446)
  - A secondary source reports it was reverted on 15 September 2026, during beta — [tapoueh.org](https://tapoueh.org/blog/2026/09/getting-ready-for-postgresql-19/)
  - Neon's PG19 page still describes the feature, which conflicts with the final release notes — [Neon PG19](https://neon.com/postgresql/postgresql-19/temporal-data-operations)
- Workday ([Workday admin guide: custom objects](https://doc.workday.com/admin-guide/en-us/manage-workday/tenant-configuration/custom-objects-and-labels/dan1370796495420.html)):
  - Business-process events write "event lites" to a transaction log, each with an effective date and an "entry moment".
  - Correcting an event's effective date creates an additional transaction-log entry that holds the previous effective date and the entry moment.
  - Custom-object data is stored on snapshots per business object.
- Workday integrations use change detection over the transaction log — [Workday: change detection](https://doc.workday.com/workday-education/en-us/course-manuals/creating-integrations-using-global-payroll-connect/change-detection.html)
- Oracle HCM's equivalent concept is "date effectivity" — [Oracle: Date effectivity](https://docs.oracle.com/en/cloud/saas/human-resources/faich/date-effectivity.html)
- Engine and ORM support:
  - CockroachDB and YugabyteDB do not support temporal keys, and converting a temporal key to a plain key in a single migration is rejected — [Atlas changelog](https://atlasgo.io/changelog/postgres-temporal-constraints)
  - Django support for PG18 temporal constraints is still an open ticket — [Django #36627](https://code.djangoproject.com/ticket/36627?format=tab)

### Inferences
- ADR: model employee assignments, compensation, position and org membership as valid-time tables with a `daterange` and a `WITHOUT OVERLAPS` PK that includes `tenant_id`.
  - Add transaction time as `recorded_at` / `superseded_at` columns, populated by an append-only, trigger-maintained history, or via immutable event rows (the Workday "entry moment" pattern).
  - The two together support "as known at payroll run time" queries, which retro pay and audits need.
- A "change job effective 1 March, entered 20 March" action must split periods in application code. Do not rely on `FOR PORTION OF`.
  - Build one tested `apply_effective_change()` domain service.
  - `range_minus_multi()` (PG19) helps with the arithmetic.
- Temporal FKs support `NO ACTION` only, so cascading end-dating (for example, terminating a worker) must be orchestrated in the domain layer.
- GiST-backed keys cost more to write than B-tree keys. Benchmark them on the high-churn tables (attendance, time).
- Keep high-volume event data (punches) out of temporal-PK tables; use plain partitioned tables.
- SQLAlchemy and Alembic support for `WITHOUT OVERLAPS` / `PERIOD` likely needs raw DDL in migrations. Not verified.

### Gaps
- `FOR PORTION OF`: the final PG19 status conflicts between sources. Its absence from the release notes suggests it is not in 19.0. Confirm in the `docs/19/sql-update.html` reference.
- No public engineering description of Workday's internal storage engine was found beyond admin docs.
- No benchmark of GiST temporal-key write overhead was found.

## 3. Transactional outbox, CDC (Debezium), idempotency, and Kafka vs Postgres queues

### Takeaway
Use a transactional outbox from day one. Start with a Postgres-polled relay (SKIP LOCKED or pgmq) and adopt Debezium/Kafka only when several independent consumers, replay or high throughput justify it. Debezium on Postgres carries real failure modes: replication slots that retain WAL, quiet databases, and failover gaps. Plan for at-least-once delivery with idempotent consumers. "Exactly once" end-to-end is not a property to rely on.

### Cited Findings
- WAL retention:
  - A Postgres replication slot retains WAL until Debezium confirms the LSN. In a quiet database Debezium cannot confirm, so WAL grows — [Red Hat Debezium PostgreSQL connector docs](https://access.redhat.com/documentation/en-us/red_hat_integration/2020-q2/html/debezium_user_guide/debezium-connector-for-postgresql)
  - Mitigations are heartbeats, monitoring, and `max_slot_wal_keep_size` (PG13+). If that cap is exceeded the slot is invalidated and older WAL is dropped — [Gunnar Morling: Mastering Postgres replication slots](https://morling.dev/blog/mastering-postgres-replication-slots)
  - Zalando fixed slot non-advancement upstream in the PgJDBC driver by answering keepalives when no relevant changes are pending (Dec 2025) — [Zalando Engineering](https://engineering.zalando.com/posts/2025/12/contributing-to-debezium.html)
  - An open issue reports WAL not released with the outbox EventRouter even though events are processed — [Debezium DBZ-8887](https://issues.redhat.com/browse/DBZ-8887)
- After failover, a new slot created on a promoted standby can start past Debezium's last offset and create an event gap. Treat the slot and the connector offset as one checkpoint — [ShiftMag](https://shiftmag.dev/?p=11676)
- PostgreSQL 19 adds slot-sync observability (`slotsync_skip_count`, `slotsync_skip_reason`), an improved `pg_sync_replication_slots()`, and automatic logical-replication enablement when `wal_level=replica` — [PG19 release notes](https://www.postgresql.org/docs/current/release-19.html)
- Postgres as a queue vs Kafka:
  - pgmq wraps the SKIP LOCKED mechanics in an SQS-like SQL API — [botmonster](https://botmonster.com/coding/postgres-message-queue-skip-kafka-listen-notify-skip-locked/)
  - Postgres is a good fit at thousands of jobs; Kafka is the choice when many services must read the same events with retention and replay — [Conduktor: Kafka vs Postgres](https://www.conduktor.io/glossary/kafka-vs-postgres)
  - One self-run benchmark on a single PG16 instance with 8 workers reported about 12k jobs/s for SKIP LOCKED, about 25k for RabbitMQ and 100k+ for Kafka. This is indicative only — [dev.to](https://dev.to/software_mvp-factory/replacing-your-message-queue-with-postgresql-listennotify-skip-locked-queues-and-when-kafka-is-khb)
- Postgres-queue caveats:
  - Reads are updates, so autovacuum is a permanent operational concern — [Microsoft Tech Community: Potential consequences of using Postgres as a job queue](https://techcommunity.microsoft.com/blog/adforpostgresql/potential-consequences-of-using-postgres-as-a-job-queue/4514332)
  - LISTEN/NOTIFY messages are lost when no listener is connected, so never use it as a durable queue — [dev.to](https://dev.to/software_mvp-factory/replacing-your-message-queue-with-postgresql-10dn)

### Inferences
- An HCM's event volume is modest outside attendance and punches. Most domain events (hire, transfer, payroll finalised) number thousands per tenant per month.
  - ADR: a `outbox` table written in the same transaction as the state change, with a relay worker that uses SKIP LOCKED and publishes to the internal bus.
  - Every event carries `event_id` (UUID), `tenant_id`, `aggregate_id`, `aggregate_version` and `occurred_at`.
  - Consumers dedupe on `event_id` through an `inbox` / `processed_events` table.
- Idempotency keys on all mutating public APIs. Store them per tenant with a request hash and the response, and use them especially for payroll finalisation, payments and bank-file generation.
- Add Kafka/Redpanda plus Debezium only when external integrations, a data lake or analytics need replayable streams. If adopted, alert on slot lag and use heartbeats and `max_slot_wal_keep_size`.
- The blueprint does not name the analytics pipeline. CDC into a warehouse/lakehouse is the usual justification for Debezium.

### Gaps
- No primary Debezium outbox-router docs page was fetched.
- No authoritative pgmq throughput benchmark was found.
- No Redpanda vs Kafka 2026 comparison was retrieved.

## 4. Durable workflows: Temporal vs Celery vs Restate, DBOS, Hatchet, Inngest

### Takeaway
Keep Celery for fire-and-forget tasks (emails, exports, notifications). Use a durable-execution engine for payroll runs and multi-step approvals. Temporal is the most mature choice and has a Python SDK, but self-hosting is a heavy cluster. DBOS (a library on Postgres) is the leanest fit for a Postgres-centric stack, though its comparison data is vendor-authored. Running Celery plus Temporal plus outbox workers means three async systems, so simplification deserves an ADR.

### Cited Findings
- Temporal Cloud pricing:
  - $50 per million Actions on pay-as-you-go, with volume tiers down to $25 per million.
  - Active storage $0.042/GB-hour; retained storage $0.00105/GB-hour.
  - $150 in credits for 90 days, plus $5 of usage per month.
  - [Temporal Cloud pricing docs](https://docs.temporal.io/cloud/pricing); [Temporal blog: monthly usage credit](https://temporal.io/blog/temporal-cloud-monthly-usage-credit)
  - A third party says the $25 tier applies only to Business, Enterprise and Mission Critical plans, and that Business support costs the greater of $500/month or 10% of usage — [usagepricing.com](https://www.usagepricing.com/blueprint/temporal); [Orb pricing atlas](https://www.withorb.com/pricing-atlas/temporal)
- DBOS vs Temporal (vendor-authored by DBOS, [DBOS docs: comparing Temporal](https://docs.dbos.dev/explanations/comparing-temporal)):
  - DBOS is a library that checkpoints to your own Postgres, adding one Postgres write (1 to 2 ms) per step.
  - Temporal is a central server. Self-hosting typically means Cassandra and Elasticsearch datastores and an HA cluster on the critical path. DBOS puts Temporal step dispatch at tens to hundreds of ms.
- The Temporal Python SDK is about 170k LOC and the DBOS Python SDK about 40k LOC, a rough complexity proxy — [Absurd comparison](https://earendil-works.github.io/absurd/comparison)
- Temporal's OpenAI Agents SDK integration reached GA on 23 March 2026, and Restate claims up to 25k durable actions/s per cell. Both are vendor claims, relayed via a comparison article — [Diagrid: Temporal alternatives 2026](https://www.diagrid.io/infrastructure/10-best-temporal-alternatives-2026); [Restate vs Temporal](https://www.restate.dev/vs/temporal)
- One review ranks Temporal 88.5, DBOS 83.5 and Restate 80.0, but says it did not run the platforms — [ZenML: Temporal alternatives](https://www.zenml.io/blog/temporal-alternatives.md)
- Vodafone kept excess capacity while self-hosting Temporal, which wasted cloud spend. This is anecdotal — [Temporal blog: estimating the cost of Temporal Cloud](https://temporal.io/blog/estimating-the-cost-of-temporal-cloud)

### Inferences
- Cost check, using the ~$50/M list price:
  - A monthly payroll for 100k employees is very roughly 0.5M to 2M Actions, if it fans out one child workflow or a few activities per employee. That is about $25 to $100 in Action cost per run, which is negligible next to engineering time.
  - Approval workflows are low volume.
  - Temporal Cloud is cheaper than self-hosting for an early-stage team. Model the support-plan minimum, not only usage. The Action estimates are the researcher's own rough arithmetic.
- Determinism: Temporal workflow code must be deterministic. Put all payroll calculation in activities, keep the workflow as orchestration only, and version workflows with the SDK's patching or versioning API.
- Alternative ADR option: DBOS (Postgres-backed) for approvals and payroll orchestration removes one stateful system. However, its durability then shares fate with the primary database, and its maturity evidence is vendor-sourced.
- If Temporal is adopted, consider retiring Celery entirely in favour of Temporal activities, or a Postgres queue for simple jobs. Running both doubles the async operational surface, and the blueprint should justify keeping Celery.
- Hatchet and Inngest were not researched in depth.

### Gaps
- No independent head-to-head benchmark was found.
- No self-hosted Temporal operating-cost figures were found.
- Temporal Python SDK release and version status as of Dec 2026 was not fetched.
- No Hatchet or Inngest primary docs were fetched.

## 5. FastAPI at enterprise scale: async SQLAlchemy 2.x, Pydantic v2, modular monolith

### Takeaway
This session produced no fresh primary evidence. The defensible position from background knowledge: FastAPI + Pydantic v2 + SQLAlchemy 2.x async is a viable stack. The bigger risk is structure, not speed, so build a modular monolith with enforced boundaries (import-linter contracts) and one package per bounded context.

### Cited Findings
- None retrieved this session. No search was run on FastAPI, SQLAlchemy or import-linter, because of the tool budget.

### Inferences
- These come from background knowledge and were not fetched this session, so verify them:
  - Pydantic v2's core is written in Rust (pydantic-core).
  - SQLAlchemy 2.x provides `AsyncSession` via `sqlalchemy.ext.asyncio`, which needs an async driver such as asyncpg or psycopg 3.
  - import-linter supports "layers", "independence" and "forbidden" contracts that are enforceable in CI.
- Recommended ADRs:
  - One deployable; packages `hcm/<context>/{domain,application,infrastructure,api}`.
  - An import-linter independence contract between contexts, with cross-context calls only through published application services or events.
  - One SQLAlchemy session per request, with a tenant `SET LOCAL` hook (see section 1).
  - CPU-heavy payroll calculation kept out of the async API process, in workers.
- Pitfall: asyncpg prepared statements combined with PgBouncer transaction mode historically need configuration, such as disabling the statement cache or using PgBouncer 1.21+ prepared-statement support. Verify this.

### Gaps
- No benchmarks comparing FastAPI with Go, Java or Node were gathered.
- No production case studies of large FastAPI modular monoliths were gathered.
- No current versions of FastAPI, SQLAlchemy or Pydantic as of Dec 2026 were verified.
- This section needs a follow-up research pass.

## 6. Payroll calculation engine: rules, decimals, reproducibility, versioned rule sets, retro pay

### Takeaway
Treat payroll as "rules as code, parameters as dated data". OpenFisca's split of variables (code) from time-indexed parameters (YAML) is the best open reference. Frappe HRMS shows the India-practical pattern: formula-based salary components, an Additional Salary record for one-offs, and arrears computed by diffing submitted slips against a new assignment. Its free-text formula approach is a weaker reference for multi-country determinism.

### Cited Findings
- OpenFisca:
  - A tax-benefit system combines simulation variables (source code) and legislation parameters (data). Parameters change over time while the variables using them stay the same — [OpenFisca docs: legislation evolutions](https://openfisca.readthedocs.io/en/latest/coding-the-legislation/40_legislation_evolutions.html)
  - Parameters are loaded from a directory of YAML files and read per period with `parameters(period)` — [OpenFisca: legislation parameters](https://openfisca.readthedocs.io/en/latest/coding-the-legislation/legislation_parameters.html)
  - Periods and instants have day granularity — [OpenFisca periods tutorial](https://nbviewer.jupyter.org/github/openfisca/tutorial/blob/master/notebooks/how_to_handle_periods.ipynb)
  - Reforms apply over a period by modifying parameter values, for example `threshold.update(period=..., value=...)` — [OpenFisca: reforms](https://openfisca.readthedocs.io/en/latest/coding-the-legislation/reforms.html)
- Canada's public service used OpenFisca to power expert systems — [Lessons learned](https://gauntlet173.github.io/post/2022-03-02_openfisca_expert_systems)
- Frappe HRMS:
  - Salary components can be "Amount based on formula", referencing component abbreviations and `gross_pay` (for example `BS * 0.12`) — [Frappe HR: Salary Component](https://docs.frappe.io/hr/salary-component)
  - "Additional Salary" covers one-time earnings or deductions such as bonus, arrears or recovery, without changing the structure — [Frappe HR: Additional Salary](https://docs.frappe.io/hr/additional-salary)
  - Arrears compare submitted salary slips against a new assignment from the arrear start date, compute a per-component difference, and pay it as Additional Salary, with tax computed on the paying slip — [Frappe HR: Arrears](https://docs.frappe.io/hr/arrears)
  - India specifics include LTA and Professional Tax treatment — [Frappe: payroll guide for India](https://frappe.io/blog/erpnext-features/payroll-guide-for-india)

### Inferences
- Pay rules (statutory PF/ESI/PT/TDS slabs and caps, later other countries) should be versioned, effective-dated parameter sets: YAML or JSON in a git-backed "country pack", loaded into the database with a semantic version and validity range. They should not be per-tenant free text.
  - Tenant formulas are limited to employer-defined components and go through the sandboxed expression engine (section 8).
- Reproducibility contract: each payroll run stores:
  - the input snapshot hash, including the as-of transaction-time cut-off (section 2);
  - the rule-pack version;
  - the engine code version;
  - the result per component.
  - Re-running with the same triple must reproduce results bit-for-bit.
- Arithmetic: Python `decimal.Decimal` with explicit context and quantize/rounding rules per component, declared in the rule pack. Postgres `numeric` for storage. Never use floats.
- Retro pay: recalculate past periods with current-knowledge inputs, diff them against finalised results, and post the deltas into the current period. This generalises Frappe's arrears approach.
- Parallel runs: calculation must be pure, a function of (snapshot, rules), so runs can fan out per employee and a legacy system can run in parallel during migration.
- Consider OpenFisca-core itself as an engine candidate. Its performance is aimed at microsimulation, so payroll throughput needs a spike before committing.

### Gaps
- No public technical description of the Workday or SAP payroll calculation engines was found.
- OpenFisca's suitability or performance for per-employee payroll at 100k scale is unverified.
- The frappe/hrms GitHub source was not inspected.

## 7. AI layer: permission-aware RAG, MCP tools, agent approval, evaluation, pgvector limits

### Takeaway
pgvector is adequate for tenant-scoped HR knowledge retrieval when you design for filtered search. Use iterative scans (0.8+), exact search for small tenants, and partial or partitioned indexes for large ones. Recall silently degrades under selective filters. Retrieval must apply the same tenant and row/field security as the transactional API. MCP 2025-11-25 standardises OAuth-based authorization for HTTP tool servers, but treats tool annotations as untrusted, so approval gates must live server-side.

### Cited Findings
- pgvector filtered search:
  - Without iterative scan, filtering happens after one HNSW pass. With `ef_search=40` and a filter matching about 10% of rows, expect about 4 results for LIMIT 10.
  - pgvector 0.8 added `hnsw.iterative_scan` (strict_order / relaxed_order), capped by `hnsw.max_scan_tuples`, default 20,000, so it can still return fewer rows than requested.
  - [AWS Database Blog: pgvector 0.8.0 on Aurora](https://aws.amazon.com/blogs/database/supercharging-vector-search-performance-and-relevance-with-pgvector-0-8-0-on-amazon-aurora-postgresql); [Crunchy Data: hybrid search](https://crunchydata.com/blog/hybrid-vector-search)
- Multi-tenant risk:
  - Small tenants in a large shared HNSW index are the most fragile, and exact filtered scans are faster and complete for sparse tenants — [hashnode: filtered vector search can silently lose recall](https://hashnode.com/posts/filtered-vector-search-in-pgvector-can-silently-lose-recall/6a5ea5bf7934007949197ec0)
  - Mitigations include per-tenant partial indexes for large tenants — [ClickHouse: scaling vector search in Postgres](https://clickhouse.com/resources/engineering/scale-vector-search-postgres); [Render: multi-tenant RAG with pgvector](https://render.com/articles/multi-tenant-rag-postgresql-pgvector)
- A benchmark preprint reports IVFFlat outperforming HNSW for low-selectivity queries — [arXiv 2603.23710](https://arxiv.org/html/2603.23710v1)
- MCP 2025-11-25 ([MCP authorization spec 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization); [changelog](https://modelcontextprotocol.io/specification/2025-11-25/changelog)):
  - Authorization is OPTIONAL and applies to HTTP transports.
  - Servers MUST implement OAuth 2.0 Protected Resource Metadata (RFC 9728).
  - Clients SHOULD support Client ID Metadata Documents, while Dynamic Client Registration is MAY.
  - It adds incremental scope consent via WWW-Authenticate (SEP-835).
  - Tool annotations "should be considered untrusted" unless obtained from a trusted server.
  - Input validation errors are returned as tool execution errors (SEP-1303).
- A later 2026 spec revision (2026-07-28) is referenced by a third-party crate but was not verified — [WorkOS summary of 2025-11-25](https://workos.com/blog/mcp-2025-11-25-spec-update); [tower-mcp OAuth guide](https://docs.rs/crate/tower-mcp/0.20.1/source/src/guides/oauth.rs)

### Inferences
- Permission-aware RAG ADR:
  - Store chunks with `tenant_id`, `source_object_type/id`, `sensitivity_class` and `acl_principals`, or a reference to the source record's security domain.
  - Retrieve through the same RLS-enforced connection and tenant context as the API, plus a post-filter re-check against the authorization service before any chunk reaches the LLM.
  - Never embed compensation or medical fields into shared indexes. Keep them in field-level-secured structured queries (tools) rather than vectors.
- AI service boundary: the separate AI service should hold no standing database superuser credentials.
  - It calls domain APIs or MCP tools with the end user's delegated token (OAuth on-behalf-of), so authorization is enforced in one place.
  - Write tools (initiate transfer, approve leave) return a "proposed action" that a human approves through the normal workflow engine. They do not mutate state directly.
- pgvector vs a dedicated vector DB: HR policy documents and case notes per tenant are small corpora, so pgvector is sufficient. Revisit at tens of millions of vectors per shard or for heavy hybrid-search needs.
- Evaluation: a per-country golden Q&A set, leakage tests (user A must not retrieve B's data), and red-team prompts as a CI gate. No sources were gathered for eval tooling.

### Gaps
- No primary pgvector README was fetched, and the current pgvector version as of Dec 2026 is unverified.
- No production case study of permission-aware RAG in HR SaaS (for example Workday or Rippling AI) was found.
- No source on agent-action approval patterns was found.
- Whether MCP 2025-11-25 is still the latest spec is unverified.

## 8. Configurability: custom fields (JSONB vs EAV), sandboxed tenant formulas (CEL), workflow builders

### Takeaway
Use JSONB custom-field columns governed by a per-tenant metadata registry, with typed validation, GIN or expression indexes for searchable fields, and effective-dating where needed, rather than EAV. For tenant formulas and eligibility rules, use CEL: non-Turing-complete and side-effect-free, with Google's official `cel-expr-python` (March 2026) wrapping the C++ implementation. Tenant isolation, function allow-lists and cost limits are left for the platform team to design.

### Cited Findings
- Google open-sourced `cel-expr-python` in March 2026, wrapping the official C++ CEL implementation and emphasising safety, speed and portability — [Google Open Source Blog](https://opensource.googleblog.com/2026/03/announcing-cel-expr-python-the-common-expression-language-in-python-now-open-source.html); [InfoQ](https://infoq.com/news/2026/03/google-cel-expr-python); [PyPI cel-expr-python](https://pypi.org/project/cel-expr-python)
- CEL is described as non-Turing complete, side-effect free and guaranteed to terminate — [Google Open Source Blog](https://opensource.googleblog.com/2026/03/announcing-cel-expr-python-the-common-expression-language-in-python-now-open-source.html); [dev.to](https://dev.to/romdevin/google-open-sources-cel-python-wrapper-addressing-safe-typed-expression-evaluation-in-python-360n)
- Alternatives:
  - The pure-Python `cel-python` (Cloud Custodian origin), latest 0.5.0, released 31 Jan 2026 — [PyPI cel-python](https://pypi.org/project/cel-python/)
  - Rust-backed `common-expression-language` bindings — [PyPI](https://pypi.org/project/common-expression-language/)
- Workday's metadata model: the platform describes its application object model as metadata definitions, and supports effective-dated custom objects whose changes are logged as event lites — [Workday platform technology ebook](https://knowledge.workday.com/en-au-ebook/workday-platform-technology/chapter-2); [Workday custom objects](https://doc.workday.com/admin-guide/en-us/manage-workday/tenant-configuration/custom-objects-and-labels/dan1370796495420.html)

### Inferences
- Custom-field ADR:
  - A `custom_field_definition` table per tenant, holding key, type, validation, PII class, effective-dated flag and searchable flag.
  - Values live in a `custom_fields JSONB` column on the owning row (or on its effective-dated child row), with JSON Schema validation in the application.
  - Create an expression index only for fields marked searchable.
  - Avoid EAV, because of join explosion and poor typing. This is background knowledge; no benchmark was fetched this session.
- Formula engine ADR:
  - Use CEL for eligibility, validation and tenant salary-component formulas.
  - Compile and type-check at save time against a declared variable environment.
  - Use decimal-safe numeric handling, and verify CEL's double vs decimal semantics. This is critical for payroll: CEL's native numeric types are int, uint and double, so money formulas may need integer paise or a custom decimal extension. Verify before adopting.
  - Set evaluation timeouts or cost limits, and store each compiled expression with a version.
- Workflow builder: tenant-configurable approval chains should be data (a JSON definition of steps, CEL conditions and assignee resolvers) interpreted by one generic durable workflow in Temporal or DBOS. Avoid generating code per tenant.

### Gaps
- No JSONB vs EAV benchmark was fetched.
- CEL decimal support in `cel-expr-python` was not verified.
- No sources were gathered for open-source workflow-builder designs, such as BPMN engines vs a JSON DSL.
