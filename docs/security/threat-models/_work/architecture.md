# Threat model (working part): tenant isolation and access control foundation, architecture view

Version: 0.1 | Owner: security-architect | Date: 2026-12-31 | Status: Draft, first pass, input to the merged threat model

Scope: the multi-tenant data plane as designed and partly built (WAF, ALB, ECS Fargate API, RDS PostgreSQL with RLS, SQS, S3 documents bucket, tenant context, the future authentication and authorisation layer at design level, CI/CD deploy path). Identity design, data protection, AWS exposure and supply chain are covered in detail by other parts; this part stays at architecture level and on tenancy.

Standards relied on (versions not re-checked in this session are marked):
- OWASP ASVS 4.0.3 (V1 architecture, V4 access control, V8 data protection). ASVS 5.0 section numbers UNVERIFIED.
- OWASP Top 10 2021, A01 Broken Access Control, A04 Insecure Design. Later edition UNVERIFIED.
- NIST SP 800-53 Rev. 5: AC-3, AC-4, AC-6, SC-4, AU-2, AU-9.
- PostgreSQL 17 documentation, "Row Security Policies" (https://www.postgresql.org/docs/17/ddl-rowsecurity.html) and `set_config` (functions-admin). Not re-fetched this session: behaviour statements below are from that documentation and should be re-confirmed by `database-reliability-engineer`.
- CIS AWS Foundations Benchmark: version UNVERIFIED.

Assets: salary, bank, identity and attendance data per tenant (Restricted); tenant boundary itself (a breach of one tenant into another is the worst outcome for this product); payroll integrity; availability shared by all tenants.

Current reality: no tenant-owned table, no authentication, no worker and no control plane exist yet. docs/06, docs/08 and docs/14 are skeletons (all sections TODO). Most threats below are therefore Designed only or Missing; they are rated for the system once real tenant data lands, which is when the controls must already exist.

## 1. Data flow and trust boundaries

```
 [E1 User / API client]                       [E17 Founder / support operator]
        | TB1 (internet)                                 | TB7
 [E2 WAF] -> [E3 ALB :443, :80]                          v
        | TB2 (VPC, HTTP :8000)              (today: only master creds, no tooling)
 [E4 API task: FastAPI] --(E15 authn, future)--(E16 control plane, future) TB9
   |  [E5 tenant_session]                          
   |  TB3 (TLS, sslmode=require)                   
   +--> [E6 RDS PostgreSQL: hcm_owner, hcm_app, schema core]  <-- [E11 migrate task]
   |  TB5 (AWS API, IAM task role)                                   ^
   +--> [E7 SQS jobs + DLQ] --> [E8 worker, future] --> E6           |
   +--> [E9 S3 documents]  <-- presigned URL --> E1                  |
   +--> [E10 CloudWatch Logs]  (api, worker, migrate, waf, rds)      |
   +..> [E18 cache / search / analytics / AI vectors, future] TB8    |
 [E13 GitHub Actions] -- TB6 OIDC --> [deploy role] -> [E14 ECR], ECS RunTask, UpdateService
 TB4 tenant-to-tenant is logical and runs through E4, E5, E6, E7, E8, E9, E10, E18.
```

| No. | Element | Type | Where defined | Notes |
|---|---|---|---|---|
| E1 | End user, API client | External actor | n/a | HR admin, manager, employee, integration client |
| E2 | AWS WAF web ACL | Process | infra/terraform/modules/app/main.tf:300-433 | Managed rule groups, 2000 req per IP rate rule |
| E3 | Application Load Balancer | Process | modules/app/main.tf:241-298 | :80 forwards in plain HTTP if no certificate (line 287) |
| E4 | API service, ECS Fargate | Process | modules/app/main.tf:444-505, backend/src/hcm/main.py | Private app subnets, no public IP |
| E5 | `tenant_session` DB access layer | Process | backend/src/hcm/core/db.py:24-29 | `set_config('app.tenant_id', :tid, true)` per transaction |
| E6 | RDS PostgreSQL 17 | Data store | modules/database/main.tf:59-90, backend/migrations/versions/0001_baseline.py | Master `hcm_owner`; `hcm_app` NOLOGIN NOBYPASSRLS |
| E7 | SQS jobs queue and DLQ | Data store | modules/app/main.tf:28-41 | One queue for all tenants, DLQ 14 days |
| E8 | Worker service | Process (future) | log group only, modules/app/main.tf:21 | ADR-0001 decision 3 |
| E9 | S3 documents bucket | Data store | modules/app/main.tf:44-114 | One bucket per environment, KMS, versioned, TLS-only |
| E10 | CloudWatch Logs | Data store | modules/app/main.tf:20-25, 409-428; database/main.tf:87 | All tenants in one log group per service |
| E11 | Migrate task (one-off ECS) | Process | modules/app/main.tf:530-554, .github/scripts/ecs-deploy.sh:175-185 | Same image, same task role, same secret as API |
| E12 | Secrets Manager master secret | Data store | modules/database/main.tf:71-72 | Passed to API and migrate (envs/*/main.tf) |
| E13 | GitHub Actions CI and deploy | External process | .github/workflows/ci.yml, deploy.yml | OIDC, digest-pinned images |
| E14 | ECR (shared account) | Data store | modules/ecr | Supply chain part covers it |
| E15 | Authentication and authorisation layer | Process (future) | secure-sdlc.md "API and backend" | Not built; docs/06 empty |
| E16 | Control plane (tenants, entitlements, region) | Process and store (future) | CLAUDE.md section 2; docs/08 empty | |
| E17 | Founder or support operator | Human actor | n/a | Cross-tenant by nature |
| E18 | Cache, search, analytics warehouse, AI vectors | Data stores (future) | CLAUDE.md section 2 (pgvector first) | Derived copies of tenant data |

| Boundary | Crosses | Main concern |
|---|---|---|
| TB1 | Internet to WAF and ALB | Spoofing, injection, volumetric abuse, plaintext on :80 |
| TB2 | ALB to API tasks | Only from ALB security group; HTTP inside VPC |
| TB3 | API, worker, migrate to RDS | Which DB role is used; TLS without certificate verification |
| TB4 | Tenant to tenant (logical) | Every element that holds or processes more than one tenant's data |
| TB5 | Tasks to SQS and S3 | IAM task role is shared and bucket-wide; no tenant boundary in IAM |
| TB6 | GitHub to AWS accounts | Who can obtain a deploy role and what it can run |
| TB7 | Operator to data plane | Cross-tenant support access, audit, consent |
| TB8 | Data plane to derived stores | Tenant scope lost in copies |
| TB9 | Control plane to data plane | Tenant identity, membership, entitlements, offboarding |

## 2. Threats (STRIDE, tenancy focus)

Rating: High if likelihood x impact is H-H, H-M or M-H; Medium if M-M, H-L or L-H; Low otherwise. State: Exists (control in code), Designed (in docs only), Missing.

| ID | Element | STRIDE | Threat | L | I | Rating | Current state and reference | Control | Owner | Test that proves the control |
|---|---|---|---|---|---|---|---|---|---|---|
| A-01 | E4, E6, E12 | E | API connects to PostgreSQL as the RDS master `hcm_owner`, which owns the tables. Table owners bypass RLS unless FORCE is set, and can `ALTER TABLE ... NO FORCE / DISABLE ROW LEVEL SECURITY` or `DROP POLICY`. Whether `rds_superuser` carries BYPASSRLS is UNVERIFIED. Any SQL injection or code execution in the API becomes cross-tenant read and write. | H | H | High | Missing. envs/staging/main.tf:40 and envs/production/main.tf:45 pass `master_secret_arn` as `db_secret_arn`; modules/app/main.tf:11-14 and 463 inject it into the API. `hcm_app` is NOLOGIN (0001_baseline.py:26) with no login path. Contradicts ADR-0001 decision 4. | Separate secret (or IAM DB auth token) for `hcm_app` with LOGIN; API and worker get only that; owner secret only to migrate task. | infrastructure-engineer, database-reliability-engineer | Post-deploy check in ecs-deploy.sh (and integration test in CI with the same role layout): connect with the API credentials and assert `current_user = 'hcm_app'`, `rolbypassrls = false`, `rolsuper = false`, and `SELECT count(*) FROM pg_class WHERE relowner = current_user::regrole` = 0. Terraform test or checkov custom policy: API task definition secrets never reference the RDS master secret. |
| A-02 | E5, E4 | I, E | Code queries tenant data outside `tenant_session` (raw `Session(engine)`, `engine.connect()`), relying on a WHERE clause or on nothing. With A-01 open this returns all tenants' rows. | M | H | High | Missing. db.py:20-21 exports `make_engine` freely; api/health.py:24 already builds its own engine. No import or lint rule. | One request-scoped FastAPI dependency that yields only a tenant session; `make_engine` private to `hcm.core.db`; import-linter contract and semgrep rule banning `Session(`, `.connect(` and `text(` with `tenant_id` literals outside `hcm/core/db.py`. Fail-closed as backstop (A-01 fixed plus FORCE RLS). | backend-engineer, appsec-engineer | CI semgrep rule with a positive and negative fixture; catalogue-driven integration test: for every tenant table, a plain `hcm_app` connection with no tenant set returns 0 rows and INSERT fails. |
| A-03 | E6 | T, I | A new tenant-owned table ships without ENABLE plus FORCE RLS, with a policy lacking WITH CHECK, with a policy that does not use the NULLIF fail-closed expression, with a COALESCE default tenant, or with nullable `tenant_id`. | M | H | High | Missing. Only the throwaway `iso_probe` table is tested (test_tenant_isolation.py:30-45); no catalogue check; no real tables yet. | RLS template in the migration helper; catalogue gate in CI. | database-reliability-engineer, backend-engineer | `test_rls_catalogue`: for every table in data schemas with a `tenant_id` column assert `relrowsecurity` and `relforcerowsecurity` true, a policy for ALL commands whose `qual` and `with_check` both contain `nullif(current_setting('app.tenant_id', true), '')`, and `tenant_id NOT NULL`; tables without `tenant_id` must be on a reviewed allow-list. |
| A-04 | E5 | I | Tenant setting survives on a pooled connection and the next request inherits it (session-level `SET` or `set_config(..., false)`), or an exception path leaves state behind. | L | H | Medium | Exists in part. db.py:28 uses `is_local = true` inside `session.begin()`. Not proven deterministically: test_tenant_isolation.py:75-77 does not force connection reuse. | Keep transaction-local setting only; semgrep ban on `SET app.tenant_id` and `set_config(..., false)`; no `session.commit()` inside `tenant_session` (a new transaction would run without tenant and fail closed, but partial work is committed). | backend-engineer | Integration test with `pool_size=1, max_overflow=0`: run tenant A session, then raise inside a tenant B session, then on the same physical connection (assert same `pg_backend_pid()`) check `current_setting('app.tenant_id', true)` is '' or NULL and the probe table returns 0 rows. |
| A-05 | E15, E4 | S | Tenant derived from client-controlled input (header, query, body field, subdomain alone) instead of the verified token. | M | H | High | Designed. secure-sdlc.md "API and backend" line 2. No authentication code exists. | Tenant only from verified token claim, checked against active membership in E16; request models never contain `tenant_id` and use `extra="forbid"`. | identity-access-engineer, backend-engineer | Contract test iterating the OpenAPI spec: with a valid tenant A token, send tenant B in `X-Tenant-ID`, query and body for every route; assert 400 or tenant A data only, never B. Schema test: no request model has a `tenant_id` field. |
| A-06 | E15, E16 | S, E | Users with access to several tenants (consultant, partner, accountant, support) keep access after removal, or reuse a token issued for tenant A at tenant B. | M | H | High | Missing (docs/06 section 4 TODO). | One tenant per access token (tenant in audience or claim), short TTL, membership re-checked at refresh and on tenant switch. | identity-access-engineer | Test: remove membership, assert refresh fails and access ends within token TTL; token for A presented for B returns 401 or 403. |
| A-07 | E4 | E, I | Within a tenant, IDOR on employee, payslip and document IDs across legal entity, department or reporting line. RLS protects only the tenant boundary. | H | H | High | Designed (secure-sdlc.md IDOR item); docs/06 role matrix empty. | Object-level scope check in a shared policy layer, deny by default; random UUIDs, never serials, for public IDs. | identity-access-engineer, appsec-engineer | Authorisation matrix tests generated from docs/06 once written: each role x action x scope combination, including out-of-scope employee IDs in the same tenant, returns 403 or 404. |
| A-08 | E6 | T, I | Child row of tenant A references a parent row of tenant B. PostgreSQL documents that referential integrity checks bypass row security, so an FK on `id` alone accepts a foreign tenant's UUID and its success or failure leaks existence. | M | H | High | Designed (CLAUDE.md rule 7 "tenant-aware foreign keys"); no tables yet. | `UNIQUE (tenant_id, id)` on parents; composite FKs `(tenant_id, parent_id)`. | domain-architect, database-reliability-engineer | Catalogue test: every FK between tenant tables includes `tenant_id` in both column lists. Integration test: insert child under tenant A pointing at tenant B parent fails. |
| A-09 | E6 | I | Unique constraints without `tenant_id` (employee code, email, PAN) leak existence across tenants through violation errors and block legitimate data. | M | M | Medium | Missing (no tables). | Every unique index on tenant tables leads with `tenant_id`; integrity errors mapped to generic messages. | database-reliability-engineer | Catalogue test on `pg_index` for tenant tables; API test: same employee code in two tenants succeeds. |
| A-10 | E6 | E | Views run with owner privileges by default, `SECURITY DEFINER` functions run as owner, and materialised views do not apply RLS, so any of these over tenant data bypass isolation. | L | H | Medium | Missing. | Views created `WITH (security_invoker = true)` (PostgreSQL 15 and later); `SECURITY DEFINER` only from a reviewed allow-list with explicit tenant predicate; no materialised views over tenant data in shared schemas. | database-reliability-engineer | Catalogue test: all views in data schemas have `security_invoker=true`; `pg_proc.prosecdef` false except allow-list; `pg_matviews` empty for data schemas. |
| A-11 | E11 | T, E | Migrations run as owner, bypass RLS and may backfill data across tenants; migrate task shares the API task role (S3, SQS, KMS) and secret; env.py falls back to app settings so migrations run with whichever credentials are present. | M | H | High | Partly exists: owner and app roles separated in SQL (0001_baseline.py). Gaps: modules/app/main.tf:537 same task role; :544 same secret as API; migrations/env.py:10 fallback. | Dedicated migrate task role with no S3 or SQS access and the only access to the owner secret; data backfills executed per tenant through `tenant_session` as `hcm_app`; migration review checklist item "touches tenant data". | infrastructure-engineer, database-reliability-engineer | Terraform test: migrate task role ARN differs from API task role and has no `s3:*` or `sqs:*`. Existing CI upgrade, downgrade, upgrade cycle (ci.yml:79-81) extended with `test_app_role_owns_nothing`. |
| A-12 | E7, E8 | S, T | Forged or altered SQS message carries another tenant's `tenant_id`; worker trusts the envelope. Any holder of the shared task role (API, migrate) can send. | M | H | High | Missing (worker not built). modules/app/main.tf:168-171 grants Send and Receive to the shared role. | Messages carry only IDs; worker opens `tenant_session(envelope.tenant_id)` and loads the outbox or job row by ID under RLS, rejecting if absent; idempotency key includes `tenant_id`; producer and consumer roles separated. | backend-engineer, integration-engineer | Worker test: message with tenant B and a job ID owned by tenant A is rejected, produces no side effect, and emits a security audit event. |
| A-13 | E7 | D, I | One shared queue: a tenant's bulk job starves others on payroll day; DLQ retains message bodies for 14 days (modules/app/main.tf:30). | M | M | Medium | Missing. | Separate queues per job class; per-tenant concurrency caps in the worker; message schema allows IDs only, no personal data. | devops-sre, backend-engineer | Unit test: message schema rejects any field outside the allow-list. Load test: one tenant enqueues 10,000 jobs, another tenant's job still completes within the SLO. |
| A-14 | E8 | I | Worker processes many tenants in one process; context from job N (contextvars, module caches, open session) leaks into job N+1. | M | H | High | Missing. | Every job wrapped in `tenant_session` plus contextvar reset in `finally`; no tenant data in module-level state. | backend-engineer | Test: run job for A then B in the same worker process; assert B's queries return only B rows and every log line of B carries B's `tenant_id`. |
| A-15 | E9 | I, T | S3 keys not tenant-prefixed or built from client input; the task role can read, write and list the whole bucket, so IAM gives no tenant boundary. | M | H | High | Missing at app level; modules/app/main.tf:160-167 is bucket-wide. | Keys generated server-side as `tenants/{tenant_id}/{uuid}`; document access only via a DB row looked up under RLS; per-tenant IAM scoping (session tags or access points) evaluated by cloud-security-engineer, feasibility UNVERIFIED. | backend-engineer, cloud-security-engineer | API test: tenant A requests tenant B's document ID, gets 404. Unit test: key builder rejects client path segments, `..`, and keys whose prefix tenant differs from the session tenant. |
| A-16 | E9, E1 | I | Presigned URLs are long-lived, forwarded, or written to logs, so access survives revocation or crosses tenants by sharing. | M | M | Medium | Missing. | Expiry 300 seconds or less, issued only after authorisation, never logged, `Content-Disposition: attachment`. | backend-engineer | Unit test: presign helper refuses expiry above 300 seconds. Log-capture test: `X-Amz-Signature` never appears in application logs. |
| A-17 | E18, E4 | I | Cache keys without tenant (no cache exists yet) or shared HTTP caching of API responses. | L | H | Medium | Exists in part: `Cache-Control: no-store` default (core/observability.py:25). Cache not provisioned. | Typed cache key builder with `tenant_id` as mandatory first component; no CDN caching of API routes. | backend-engineer | Unit test: same resource ID for two tenants yields different keys; builder without tenant raises. Header test asserts `no-store` on every API response. |
| A-18 | E10 | I | Logs mix all tenants and may carry personal data: request path logged (observability.py:77); exception text (observability.py:42-43) may include SQL bound parameters (SQLAlchemy `hide_parameters` not set in db.py:21); RDS slow-statement logging (database/main.tf:30-31) may log parameter values, UNVERIFIED. No `tenant_id` field yet (observability.py:32-41). | H | M | High | Partly exists (JSON logs, no bodies). | IDs only in paths; `create_engine(..., hide_parameters=True)`; review RDS parameter logging settings (UNVERIFIED parameter names on RDS 17); add `tenant_id` field from authenticated context; log access restricted by role. | backend-engineer, devops-sre | Log-capture test: trigger an IntegrityError with a sentinel value (fake PAN) and assert the sentinel is absent from all log output; test that each request log line carries `tenant_id` once authentication exists. |
| A-19 | E18 | I | Search, analytics or AI vector copies lose tenant scope; retrieval returns another tenant's chunks into a prompt. | M | H | High | Designed (CLAUDE.md section 2, permission-aware retrieval). | Every derived store keeps `tenant_id` and either the same RLS (pgvector tables in PostgreSQL) or per-tenant namespace; tenant filter applied before ranking. | ai-intelligence-architect, data-analytics-engineer | Retrieval test seeding near-identical documents in two tenants; query as A never returns B content; vector tables included in A-03 catalogue test. |
| A-20 | E17 | E, R | Cross-tenant support access has no mechanism, so the practical path is the master credential with ad hoc SQL, unaudited and invisible to the customer. ECS exec is disabled (modules/app/main.tf:483), which is good. | M | H | High | Missing. | Time-bound, tenant-scoped, ticket-linked support grant in E16, used through `tenant_session` as `hcm_app`, audit event visible to the tenant; break-glass owner access logged (pgaudit availability on RDS 17 UNVERIFIED) and reviewed. | identity-access-engineer, security-privacy-officer | Test: support identity without grant gets 403 for tenant X; with grant succeeds and writes an audit event; after expiry gets 403 again. |
| A-21 | E16 | S, T | Tenant identity lifecycle: client-chosen or reused tenant IDs; offboarding leaves data in DB, S3, queues, logs, derived stores. | L | H | Medium | Missing (docs/08 sections 2 and 3 TODO). | Server-generated tenant UUIDs, never reused; offboarding job deletes by tenant across every store in the catalogue. | platform-architect | Offboarding test: after the job, zero rows for the tenant in every catalogue table and the S3 prefix lists empty. |
| A-22 | E13, TB6 | E | Deploy role can `RegisterTaskDefinition` on `*` and `RunTask` with `iam:PassRole` on `hcm-*` (infra/terraform/bootstrap/main.tf:216-240), and task definitions can reference the master secret. Any workflow that can obtain the `environment:staging` or `environment:production` OIDC subject (bootstrap/main.tf:144-148) can run arbitrary code with owner DB rights across all tenants. Environment branch rules and required reviewers live in GitHub settings, not in the repository: UNVERIFIED. The session operating rules state the repository is public with no ruleset on `main`, contrary to ADR-0002 rule 1: UNVERIFIED from the repository. | M | H | High | Partly exists (OIDC, digest pinning, environment-scoped subjects). | Ruleset on `main`; environment deployment branch policy (main and `v*` tags only) and required reviewer on production; fix A-01 so the API task definition cannot reach the owner secret; consider restricting `RunTask` to the migrate family only. | cloud-security-engineer, devops-sre | Scheduled CI job using `gh api` asserting the ruleset on `main` and the environment branch policies exist; fails the pipeline on drift. Terraform test that `RunTask` resource is limited to the migrate task family. |
| A-23 | E3, TB1 | I, S | With no certificate the :80 listener forwards plain HTTP to the API (modules/app/main.tf:287), exposing future tokens and data in transit. | L | H | Medium | Exists as a staging-only option (variables.tf:31-35). | Terraform precondition: certificate required when environment is production or holds any non-synthetic data; staging uses synthetic data only. | infrastructure-engineer | Terraform validation test: plan for production with empty `certificate_arn` fails. |
| A-24 | E4, E6 | D | Unauthenticated `/health/ready` builds a new engine per call with owner credentials (api/health.py:24), so request floods exhaust DB connections for every tenant; WAF limits only per IP (modules/app/main.tf:388-398), no per-tenant limits. | M | M | Medium | Missing. | One module-level engine; readiness result cached for a few seconds or served only internally; per-tenant rate limits after authentication. | backend-engineer, devops-sre | Load test: 200 requests per second to `/health/ready` keeps `pg_stat_activity` count for the app user at or below pool size. |
| A-25 | TB3 | S | `sslmode=require` encrypts but does not verify the server certificate (libpq semantics), so an in-VPC interceptor could impersonate RDS. | L | H | Medium | Exists with gap: core/config.py:32. `rds.force_ssl=1` (database/main.tf:26-27). | `sslmode=verify-full` with the RDS CA bundle shipped in the image. | backend-engineer | Unit test: `effective_database_url` contains `sslmode=verify-full` and `sslrootcert`. |

High count: 15 (A-01, A-02, A-03, A-05, A-06, A-07, A-08, A-11, A-12, A-14, A-15, A-18, A-19, A-20, A-22). Medium: 10. Low: 0.

## 3. Design gate

Blocking the design gate for the first tenant-owned table (any migration that creates a table with `tenant_id`):
- A-01, High: application must not connect as the owner role. Exploitable today in the deployed layout the moment tenant data exists.
- A-03, High: RLS catalogue test must exist before the first real tenant table merges.
- A-02, High: single tenant-session dependency and the lint rule must exist before the first repository or route that reads tenant data.

Blocking the gate for handling real personal data in any environment: A-22, High (deploy path to owner credentials; GitHub settings to be verified and codified).

Blocking the design gate for authentication: A-05 and A-06, High (tenant derivation and multi-tenant membership must be designed in docs/06 and an ADR first).

## 4. Gaps in the existing code (honest list)

1. infra/terraform/envs/staging/main.tf:40 and envs/production/main.tf:45: API and migrate both receive the RDS master secret. `hcm_app` (0001_baseline.py:26) has no login anywhere, so the least-privilege role is defined but unused. ADR-0001 decision 4 is not implemented.
2. infra/terraform/modules/app/main.tf:537: migrate task uses the API task role (S3, SQS, KMS); :544 uses the same DB secret.
3. backend/tests/integration/test_tenant_isolation.py:29: isolation test runs as a fresh throwaway role, not `hcm_app`, so it proves the policy shape but not the deployed role. :46 grants only SELECT and INSERT; UPDATE (row moved to another tenant, WITH CHECK) and DELETE across tenants are untested. :75-77 does not force reuse of a pooled connection, so the empty-string NULLIF path described in db.py:7-9 is not deterministically tested. No exception-path test. The probe table lives in `public`, not a data schema.
4. backend/src/hcm/core/db.py:20-21: `make_engine` is public and nothing stops queries outside `tenant_session`; no `hide_parameters`. backend/src/hcm/api/health.py:24 creates an engine per request and never disposes it.
5. backend/src/hcm/core/config.py:32: `sslmode=require` rather than `verify-full`. config.py:10 reads `.env` in every environment including production (low).
6. backend/src/hcm/core/observability.py:32-41: no `tenant_id` field yet; :42-43 exception text logged verbatim; :77 full path logged (safe only while paths carry no personal data).
7. backend/migrations/env.py:10: falls back to application settings, so migrations run as whatever credential is present instead of failing when the owner credential is absent.
8. infra/terraform/modules/app/main.tf:160-167: S3 permissions are bucket-wide; :233-238 egress `0.0.0.0/0` (detail for cloud-security-engineer).
9. infra/terraform/bootstrap/main.tf:216-220: `RegisterTaskDefinition` on `*` (the code comment says the action has no resource-level permissions; UNVERIFIED here) combined with `RunTask` and `PassRole`.
10. .github/workflows/ci.yml:64: integration tests connect as the `postgres` superuser; only the isolation test drops to a non-superuser role.
11. docs/06, docs/08 and docs/14 are skeletons; the tenancy, role and support-access design this model assumes is not yet written. This model is ahead of the design and must be re-reviewed when those land.

## 5. Residual risk

None accepted. All 25 threats are open. Acceptance of any residual risk goes to `security-privacy-officer` and the founder, recorded here with date.

## 6. Hand-offs

- appsec-engineer: semgrep and import-linter rules (A-02, A-04), log-capture test (A-18), presign and key-builder tests (A-15, A-16).
- identity-access-engineer: A-05, A-06, A-07, A-20 design in docs/06 and an ADR.
- cloud-security-engineer and infrastructure-engineer: A-01, A-11, A-15, A-22, A-23.
- database-reliability-engineer: A-01, A-03, A-08, A-09, A-10 catalogue tests and confirmation of the PostgreSQL behaviour statements.
- security-privacy-officer: residual risk acceptance once controls are in place.

## 7. Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-12-31 | First pass, architecture and tenancy view |
