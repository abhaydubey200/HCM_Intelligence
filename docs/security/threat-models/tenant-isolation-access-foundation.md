# Threat model: tenant isolation and access control foundation

Version: 0.3 | Owner: security-architect | Reviewer: security-privacy-officer | Date: 2026-12-31 | Status: Reviewed by security-privacy-officer; residual risk awaiting founder acceptance

## Gate decision (security-privacy-officer, 2026-12-31)

Design gate for tenant isolation and access: BLOCKED. Release block severity: High. No gate opens until every listed threat has its control in place and its proving test passing in CI, and the founder has decided the section 5 residual risks.

| Gate | Status | Blocked by |
|---|---|---|
| G1 first tenant-owned table | BLOCKED | TI-01, TI-02, TI-03, TI-05, TI-09; TI-04, TI-06, TI-07 and the TI-08 backfill rule ship with the same catalogue tests |
| G2 AWS bootstrap, `AWS_DEPLOY_ENABLED`, any real environment | BLOCKED | TI-01, TI-08, TI-39, TI-45, TI-46, TI-48, TI-49, TI-50, TI-51, TI-52, TI-53, TI-54, TI-55, TI-56. Running the bootstrap or org apply needs TI-49, TI-52, TI-53 and TI-56 closed first |
| G3 auth build | BLOCKED | Auth design gate: TI-10, TI-11, TI-15, TI-20, TI-21 (decisions D1 to D5 reviewed). Every other G3 threat blocks merge of the feature it covers. TI-40 blocks the first Restricted column |
| G4 first real personal data | BLOCKED | TI-28, TI-29, TI-33, TI-37, TI-38, TI-41, TI-42, TI-43, TI-44; all of G1 to G3; external penetration test; privacy preconditions in section 4.1 |

Allowed now: documents, ADRs and design decisions D1 to D17; code with no tenant-owned table (health, config, tooling); CI checks and the G1 test harness (T-01 to T-08, semgrep and import-linter rules); every quick win in section 8 and the Terraform and GitHub fixes for G2 as code and pull requests; frontend or prototype work on synthetic data only. Never allowed in this public repository: real personal data.

Open defects in existing code and configuration are registered in `docs/security/findings.md` as SEC-2026-001 to SEC-2026-016.

Inputs merged (kept unchanged in `_work/`): `_work/architecture.md` (A-), `_work/identity.md` (I-), `_work/data-protection.md` (D-), `_work/cloud.md` (C-). 116 source threats de-duplicated into 58.

Standards relied on:
- OWASP ASVS 4.0.3 (V1 architecture, V2 authentication, V3 session, V4 access control, V7 logging, V8 data protection). Version not re-checked in this session; whether ASVS 5.0 supersedes it and its section numbers: UNVERIFIED.
- OWASP Top 10 2021 (A01 Broken Access Control, A02 Cryptographic Failures, A04 Insecure Design, A05 Security Misconfiguration, A07 Identification and Authentication Failures, A08 Software and Data Integrity Failures, A09 Security Logging and Monitoring Failures). Later edition: UNVERIFIED.
- NIST SP 800-53 Rev. 5: AC-3, AC-4, AC-5, AC-6, AU-2, AU-9, IA-2, IA-5, SC-4, SC-8, SC-12, SC-28, CM-7. Not re-checked this session: UNVERIFIED.
- CIS AWS Foundations Benchmark: version UNVERIFIED.
- RFC 9700 OAuth 2.0 Security BCP (checked by the identity pass, 2026-12-31). OIDC Core 1.0, RFC 8725, RFC 9207, RFC 8693, RFC 7643/7644, SAML 2.0, W3C WebAuthn: cited from knowledge, section numbers UNVERIFIED.
- PostgreSQL 17 "Row Security Policies" and `set_config` documentation: behaviour statements not re-fetched this session, to be confirmed by `database-reliability-engineer`.
- GitHub Actions OIDC and environments documentation (checked by the cloud pass, 2026-12-31).

## 1. Scope and assets

In scope: the multi-tenant data plane as designed and partly built (WAF, ALB, ECS Fargate API, migrate task, RDS PostgreSQL with RLS, SQS, S3 documents bucket, CloudWatch Logs, KMS, AWS Backup and DR copy), the `tenant_session` tenant context, the future authentication, authorisation, support access and control plane at design level, the CI/CD deploy path (GitHub Actions, OIDC roles, ECR, Terraform state), and our own operator estate (AWS Identity Center, GitHub).

Out of scope for this version: payroll calculation logic, statutory reports, the intelligence service internals, mobile offline sync, individual connectors. Each gets its own model.

Current reality (verified 2026-12-31):
- No tenant-owned table, no authentication, no worker, no control plane. The backend exposes only health probes.
- AWS is not bootstrapped; nothing runs in AWS. Every AWS threat is latent and becomes live the day the runbook is executed and `AWS_DEPLOY_ENABLED` is set.
- Confirmed in code: API and migrate ECS tasks use the RDS master secret (`hcm_owner`) (`infra/terraform/modules/app/main.tf:11-14`, `modules/database/main.tf:70`, `envs/staging/main.tf:40`, `envs/production/main.tf:45`). `hcm_app` is NOLOGIN (`backend/migrations/versions/0001_baseline.py:26`).
- GitHub: ruleset `protect-main` (id 30975011) is active on the default branch (PR required, squash only, linear history, required checks "CI passed" and "Conventional Commit title", strict up to date, no deletion, no force push, admin bypass only via pull request). A direct push to `main` was tested and rejected (GH013). Required approving reviews: 0 (cloud pass, live read). Environments: only `production` and `production-infra` exist, each with the founder as required reviewer and no deployment branch policy. `staging`, `staging-infra`, `shared-infra` do not exist. The repository is public; only the owner has write access. Secret scanning, push protection, CodeQL and dependency review are on. Notes elsewhere claiming `main` is unprotected are outdated.
- `docs/06`, `docs/08`, `docs/09` sections 4 and 6, `docs/10` section 7 and `docs/14` are skeletons. This model is ahead of the design and must be re-reviewed when they land.

Assets:

| Asset | Class | Why it matters |
|---|---|---|
| Tenant boundary | n/a | A breach of one tenant into another is the worst outcome for this product |
| Government IDs, bank account and IFSC, salary and payslip lines, health and disability, biometric templates, background checks and criminal records, disciplinary records, and GDPR special category data (religion, caste or community category where collected, sexual orientation, trade union membership; GDPR Art. 9 and 10, cited from knowledge, not re-verified) | Restricted (confirmed by `security-privacy-officer`, 2026-12-31) | Identity theft, salary redirection, legal liability. Default minimisation: no full Aadhaar number stored until `india-compliance-specialist` and counsel confirm a statutory need and the Aadhaar (Data Security) Regulations 2016 position for employers (UNVERIFIED) |
| Name, contact, DOB, job, manager, attendance, leave, performance, documents | Confidential | Privacy harm, DPDP obligations |
| Payroll money flow (bank details, run approval) | Integrity critical | Direct financial loss |
| Role grants, tenant configuration, audit trail | Integrity critical | Escalation and repudiation |
| Our AWS accounts, GitHub repository, Terraform state, ECR images | Control | Whoever controls these controls every tenant |
| Availability shared by all tenants | Availability | Payroll day is time-critical |

## 2. Data flow and trust boundaries

```
 [E1 User / API client / tenant IdP]                     [E17 Founder / support operator]
        | TB1 (internet)          ^ TB10 (federation, SCIM)        | TB7
 [E2 WAF] -> [E3 ALB :443, :80]   |                                v
        | TB2 (VPC, HTTP :8000)   |                      (today: only master creds, no tooling)
 [E4 API task: FastAPI] --(E15 authn/authz, future)--(E16 control plane, future) TB9
   |  [E5 tenant_session]
   |  TB3 (TLS, sslmode=require)
   +--> [E6 RDS PostgreSQL: hcm_owner, hcm_app, schema core]  <-- [E11 migrate task]
   |        |  TB11 backups, PITR, DR copy ap-south-2 [E19]          ^
   |  TB5 (AWS API, IAM task role)                                   |
   +--> [E7 SQS jobs + DLQ] --> [E8 worker, future] --> E6           |
   +--> [E9 S3 documents]  <-- presigned URL --> E1                  |
   +--> [E10 CloudWatch Logs] (api, worker, migrate, waf, rds)       |
   +..> [E18 cache / search / analytics / AI vectors, future] TB8    |
 [E13 GitHub Actions] -- TB6 OIDC --> [plan, apply, deploy roles] -> [E14 ECR], [E20 TF state], ECS RunTask, UpdateService
 TB4 tenant-to-tenant is logical and runs through E4, E5, E6, E7, E8, E9, E10, E18, E19.
 TB12 production to non-production and developer machines (snapshots, dumps, exports).
```

| No. | Element | Type | Where defined | Notes |
|---|---|---|---|---|
| E1 | End user, API client, tenant IdP | External actor | n/a | HR admin, manager, employee, integration client; tenant OIDC/SAML IdP and SCIM client |
| E2 | AWS WAF web ACL | Process | `infra/terraform/modules/app/main.tf:300-433` | Managed rule groups, 2000 requests per IP rate rule |
| E3 | Application Load Balancer | Process | `modules/app/main.tf:241-298` | :80 forwards plain HTTP when no certificate (`:282-298`) |
| E4 | API service, ECS Fargate | Process | `modules/app/main.tf:444-505`, `backend/src/hcm/main.py` | Private subnets, no public IP, ECS Exec off, read-only root FS |
| E5 | `tenant_session` | Process | `backend/src/hcm/core/db.py:24-29` | `set_config('app.tenant_id', :tid, true)` per transaction; accepts any UUID |
| E6 | RDS PostgreSQL 17 | Data store | `modules/database/main.tf:59-90`, `0001_baseline.py` | Master `hcm_owner`; `hcm_app` NOLOGIN NOBYPASSRLS |
| E7 | SQS jobs queue and DLQ | Data store | `modules/app/main.tf:28-41` | One queue for all tenants, DLQ 14 days, SSE-KMS |
| E8 | Worker | Process (future) | log group only | ADR-0001 decision 3 |
| E9 | S3 documents bucket | Data store | `modules/app/main.tf:44-114` | One bucket per environment, KMS, versioned, TLS-only, BPA |
| E10 | CloudWatch Logs | Data store | `modules/app/main.tf:20-25`, `database/main.tf:87` | All tenants in one log group per service |
| E11 | Migrate task | Process | `modules/app/main.tf:530-554`, `.github/scripts/ecs-deploy.sh` | Same task role and secret as API |
| E12 | Secrets Manager master secret | Data store | `modules/database/main.tf:71-72` | Passed to API and migrate |
| E13 | GitHub Actions | External process | `.github/workflows/*` | OIDC, SHA-pinned actions, digest-pinned images |
| E14 | ECR (shared account) | Data store | `modules/ecr` | IMMUTABLE tags |
| E15 | Authentication and authorisation layer | Process (future) | not built; `docs/06` empty | |
| E16 | Control plane | Process and store (future) | CLAUDE.md section 2; `docs/08` empty | Tenants, membership, entitlements, region |
| E17 | Founder or support operator | Human actor | n/a | Cross-tenant by nature |
| E18 | Cache, search, analytics, AI vectors | Data stores (future) | CLAUDE.md section 2 | Derived copies of tenant data |
| E19 | AWS Backup vaults, RDS PITR, DR copy | Data store | `envs/production/main.tf` | Both vaults in the production account, no vault lock |
| E20 | Terraform state bucket and key | Data store | `infra/terraform/bootstrap/main.tf` | Plan role has write and delete |

| Boundary | Crosses | Main concern |
|---|---|---|
| TB1 | Internet to WAF and ALB | Spoofing, injection, credential stuffing, volumetric abuse, plaintext on :80 |
| TB2 | ALB to API tasks | HTTP inside VPC, only from ALB security group |
| TB3 | API, worker, migrate to RDS | Which DB role is used; TLS without certificate verification |
| TB4 | Tenant to tenant (logical) | Every element that holds or processes more than one tenant's data |
| TB5 | Tasks to SQS and S3 | Shared, bucket-wide IAM task role; no tenant boundary in IAM |
| TB6 | GitHub to AWS accounts | Which workflow, branch or environment can obtain which role |
| TB7 | Operator to data plane | Cross-tenant support access, audit, consent |
| TB8 | Data plane to derived stores and processors | Tenant scope and minimisation lost in copies or prompts |
| TB9 | Control plane to data plane | Tenant identity, membership, entitlements, offboarding |
| TB10 | Tenant IdP and SCIM client to API | Forged or replayed assertions, cross-tenant account linking, provisioning abuse |
| TB11 | Primary region to backups and DR region | Unauthorised restore, deletion, residency |
| TB12 | Production to non-production and laptops | Real personal data copied out of the production account |

## 3. Threats (STRIDE)

Rating: High if likelihood x impact is H-H, H-M or M-H; Medium if M-M, H-L or L-H; Low otherwise. Ratings are inherent (before the listed control). State: Exists (control in code and tested), Partial, Missing, Designed only (in docs only). Gate codes: G1 before first tenant-owned table; G2 before `AWS_DEPLOY_ENABLED` or any real environment; G3 before auth build (design decisions); G4 before first real personal data; L Later (trigger named in section 4).

Likelihood calibration: threats that need repository write access (owner only) or a compromised founder credential are rated L unless the exploit also works for an outsider. Threats that turn any single application bug into cross-tenant access are rated M or H because application bugs are expected.

### 3.1 Database and tenant context

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-01 | A-01, C-17, C-18 (part), I-12 (part) | E4, E6, E11, E12 | E, I | API connects as RDS master `hcm_owner`, which owns the tables, bypasses RLS unless FORCE is set and can disable RLS or drop policies. Any SQL injection or code execution in the API becomes cross-tenant read and write. Whether `rds_superuser` carries BYPASSRLS is UNVERIFIED. Contradicts ADR-0001 decision 4. | M | H | High | Missing (confirmed: `modules/app/main.tf:11-14`, `envs/staging/main.tf:40`, `envs/production/main.tf:45`; `hcm_app` NOLOGIN at `0001_baseline.py:26`) | `hcm_app` gets LOGIN via its own Secrets Manager secret or IAM DB auth (`rds_iam`, `rds-db:connect` on the API task role); API and worker receive only that; master secret only to the migrate task; FORCE RLS on every tenant table | infrastructure-engineer, database-reliability-engineer | Post-deploy smoke in `ecs-deploy.sh` and CI integration test with the same role layout: API credentials give `current_user = 'hcm_app'`, `rolbypassrls = false`, `rolsuper = false`, and zero rows in `pg_class` owned by `current_user`. conftest or checkov custom policy: API task definition secrets never reference the RDS master secret | G1, G2 |
| TI-02 | A-02, I-10 (part) | E4, E5 | I, E | Code queries tenant data outside `tenant_session` (raw `Session(engine)`, `engine.connect()`), or calls `tenant_session` with a UUID not derived from the verified identity. With TI-01 open this returns every tenant's rows. | M | H | High | Missing (`db.py:20-21` exports `make_engine`; `api/health.py:24` builds its own engine; `tenant_session` takes a bare `UUID`) | One request-scoped FastAPI dependency yielding a tenant session from an immutable `TenantContext`; `make_engine` private to `hcm.core.db`; import-linter contract and semgrep rules banning `Session(`, `.connect(` and `set_config` outside `hcm/core/db.py`; fail-closed backstop from TI-01 and TI-03 | backend-engineer, appsec-engineer | Semgrep rule with positive and negative fixtures in CI; architecture test failing on any `tenant_session` call outside the dependency; catalogue-driven test: plain `hcm_app` connection with no tenant set returns 0 rows and INSERT fails on every tenant table | G1 |
| TI-03 | A-03, C-17 (part) | E6 | T, I | New tenant table ships without ENABLE and FORCE RLS, with a policy lacking WITH CHECK, without the `NULLIF(current_setting('app.tenant_id', true), '')::uuid` fail-closed expression, with a COALESCE default tenant, or with nullable `tenant_id`. | M | H | High | Missing (only `iso_probe` tested, `test_tenant_isolation.py:30-45`; that test runs as a throwaway role, not `hcm_app`, tests only SELECT and INSERT, lives in `public`; CI integration tests run as `postgres` superuser, `ci.yml:64`) | RLS template in the migration helper; catalogue gate in CI; isolation test runs as `hcm_app` in a data schema | database-reliability-engineer, backend-engineer | `test_rls_catalogue`: every table in data schemas with `tenant_id` has `relrowsecurity` and `relforcerowsecurity`, an ALL-command policy whose `qual` and `with_check` contain the NULLIF expression, and `tenant_id NOT NULL`; tables without `tenant_id` on a reviewed allow-list. Isolation test extended to UPDATE moving a row to another tenant (rejected by WITH CHECK) and cross-tenant DELETE (0 rows) | G1 |
| TI-04 | A-04 | E5 | I | Tenant setting survives on a pooled connection (session-level `SET`, `set_config(..., false)`) or an exception path leaves state behind; `session.commit()` inside `tenant_session` commits partial work. | L | H | Medium | Partial (`db.py:28` uses `is_local = true` inside `session.begin()`; reuse not forced in `test_tenant_isolation.py:75-77`) | Transaction-local setting only; semgrep ban on `SET app.tenant_id` and `set_config(..., false)`; no commit inside `tenant_session` | backend-engineer | Integration test with `pool_size=1, max_overflow=0`: tenant A session, then exception inside tenant B session, then on the same `pg_backend_pid()` the setting is '' or NULL and the probe returns 0 rows | G1 |
| TI-05 | A-08, I-13 | E6 | T, I | Child row of tenant A references a parent of tenant B. Referential integrity checks bypass row security (PostgreSQL docs, to be re-confirmed), so an FK on `id` alone accepts a foreign UUID and leaks existence. | M | H | High | Designed only (CLAUDE.md rule 7) | `UNIQUE (tenant_id, id)` on parents; composite FKs `(tenant_id, parent_id)` | domain-architect, database-reliability-engineer | Catalogue test: every FK between tenant tables includes `tenant_id` on both sides. Integration test: child under A pointing at B's parent fails | G1 |
| TI-06 | A-09 | E6 | I | Unique constraints without `tenant_id` (employee code, email, PAN) leak existence across tenants via violation errors and block legitimate data. | M | M | Medium | Missing | Every unique index on tenant tables leads with `tenant_id`; integrity errors mapped to generic messages | database-reliability-engineer | Catalogue test on `pg_index`; API test: same employee code in two tenants succeeds | G1 |
| TI-07 | A-10 | E6 | E | Views run with owner privileges by default, `SECURITY DEFINER` functions run as owner, materialised views do not apply RLS. | L | H | Medium | Missing | Views `WITH (security_invoker = true)`; `SECURITY DEFINER` only on a reviewed allow-list with explicit tenant predicate; no materialised views over tenant data in shared schemas | database-reliability-engineer | Catalogue test: all views in data schemas have `security_invoker=true`; `pg_proc.prosecdef` false except allow-list; `pg_matviews` empty for data schemas | G1 |
| TI-08 | A-11, C-29 | E11 | T, E | Migrations run as owner and may backfill across tenants; migrate task shares the API task role (S3, SQS, KMS) and secret; `migrations/env.py:10` falls back to app settings so migrations run as whatever credential is present; migrate container lacks read-only root FS. | M | H | High | Partial (roles separated in SQL; gaps at `modules/app/main.tf:537`, `:544`, `:538-553`; `env.py:10`) | Dedicated migrate task role with no S3 or SQS access and sole access to the owner secret; `env.py` requires an explicit owner URL; data backfills run per tenant through `tenant_session` as `hcm_app`; migration checklist item "touches tenant data"; `readonlyRootFilesystem` on migrate | infrastructure-engineer, database-reliability-engineer | Terraform test: migrate task role ARN differs from API task role and has no `s3:*` or `sqs:*`; `env.py` raises without owner URL; CI upgrade, downgrade, upgrade cycle (`ci.yml:79-81`) extended with `test_app_role_owns_nothing` | G2 (backfill rule G1) |
| TI-09 | D-01 | E6 | I | No column-level classification, so Restricted fields are added without encryption, masking or retention decisions. | H | H | High | Missing (`docs/14` section 1 TODO) | Classification catalogue in code (column `info` with class and category), registry in `backend/src/hcm/core/` | data-protection-engineer, domain-architect | CI step parsing Alembic migrations fails on any new column without class and category | G1 |

### 3.2 Identity and session

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-10 | A-05, I-10 | E15, E4 | S, T | Tenant derived from client input (header, path, query, body, subdomain alone) instead of the verified token, so a user asks RLS for another tenant. | M | H | High | Designed only (`secure-sdlc.md` "API and backend") | Tenant only from verified token claim checked against active membership in E16; resolved once into `TenantContext`; request models never contain `tenant_id`, `extra="forbid"` | identity-access-engineer, backend-engineer | Contract test over the OpenAPI spec: tenant A token plus tenant B in `X-Tenant-ID`, path, query and body returns 400, 404 or A data only; schema test: no request model has `tenant_id` | G3 |
| TI-11 | A-06, I-07, I-11 | E15, E16 | S, E | Multi-tenant user (consultant, accountant, partner) reuses a tenant A session at tenant B, switches to B without meeting B's stricter policy, keeps access after removal, or a sibling subdomain tosses cookies or presents a mismatched host. | M | H | High | Missing | Exactly one `tenant_id` per token and session, tenant in audience; tenant switch mints a new session after the target's auth policy; membership re-checked at refresh; subdomain is a routing and home realm hint only; host-only `__Host-` cookies | identity-access-engineer, frontend-engineer | A token on any B resource returns 401 or 404 with audit event; switch to SSO-enforced B with a password session refused; after membership removal refresh fails and access ends within TTL; cookie attributes asserted | G3 |
| TI-12 | I-01, C-23 | E2, E3, E15 | S, D | Credential stuffing, password spray and L7 floods against login and the public ALB. | H | H | High | Partial (WAF managed rules and 2000 per IP rate rule exist, `modules/app/main.tf:300-406`; no login-path rule, no app limits) | Managed IdP (D1), no hand-written hashing; per-account and per-IP throttling; breached-password check; uniform errors; MFA mandatory for admin, HR and payroll roles; WAF login-path rate rule; per-tenant API limits | identity-access-engineer, cloud-security-engineer | N failed logins throttle or lock; privileged login without MFA returns step-up, never a session; WAF rule present in Terraform test | G3 |
| TI-13 | I-02 | E15 | S | MFA bypass: attacker with a password enrols own factor, abuses recovery codes or SMS fallback, or a single tenant admin resets a victim's MFA. | M | H | High | Missing | Enrolment needs recent full authentication; recovery codes hashed and single use; WebAuthn preferred for privileged roles; admin MFA reset needs a second admin, audit and user notification | identity-access-engineer | Enrolment rejects session older than re-auth window; single-admin MFA reset refused; audit event asserted | G3 |
| TI-14 | I-03, I-04, I-05, I-15 | E15, TB10 | S | Forged or replayed identity assertions and tokens: OIDC ID token not fully validated or IdP mix-up; SAML signature wrapping, unsigned or replayed assertions, unchecked Audience or Recipient; IdP-initiated SAML login CSRF; JWT `alg=none`, algorithm confusion, unknown `kid`. | M | H | High | Missing | Certified OIDC library, code flow with PKCE S256, exact redirect matching, `iss` response parameter (RFC 9700 sections 2.1, 2.1.1); maintained SAML library (choice UNVERIFIED until ADR) with signed assertions, pinned per-tenant certificate, replay cache; IdP-initiated off by default and restarted as SP-initiated; JWT algorithm allow-list (RFC 8725), keys in KMS or IdP, JWKS rotation | identity-access-engineer, appsec-engineer | Negative fixture suite: wrong aud or iss, expired, missing nonce, `alg=none`, HS256 with public key, unknown kid, token from tenant B IdP at A callback, wrapped signature, unsigned, replayed ID, unsolicited response; all rejected | G3 |
| TI-15 | I-06, I-09 | E15, TB10 | S, E | Cross-tenant account takeover: tenant B's IdP asserts the email of a tenant A admin, or a tenant claims an email domain it does not own to capture home realm discovery. | H | H | High | Missing | External identity key is (tenant_id, idp_id, subject), never email; no automatic linking across IdPs or tenants; DNS TXT domain verification with periodic re-check, one owner per domain | identity-access-engineer | IdP of tenant B asserting A user email creates nothing in A and grants no A session; unverified domain not used for discovery | G3 |
| TI-16 | I-08 | E15 | S | SSO-enforced tenant bypass: users keep local passwords and retain access after IdP disablement. | M | H | High | Missing | Tenant policy `sso_required` disables password and magic-link login except named break-glass accounts with MFA, alerting and quarterly review | identity-access-engineer | Password login for SSO-enforced tenant user fails; break-glass login emits alert event | G3 |
| TI-17 | I-14, I-18 | E1, E15 | S, T | Session or token theft through XSS, logs, local storage or long lifetimes; CSRF against cookie sessions. | M | H | High | Missing | Backend-for-frontend with HttpOnly, Secure, SameSite cookies, no tokens in JavaScript; access token 5 to 10 minutes (D3); refresh rotation with reuse detection (RFC 9700 section 2.2.2); idle and absolute timeouts; tokens never logged; synchroniser or double-submit CSRF token | identity-access-engineer, frontend-engineer | Reused refresh token revokes the family; log scrub test for `Authorization` and cookies; state-changing POST without CSRF token rejected | G3 |
| TI-18 | I-17, I-34 | E15, TB10 | S, E | Sessions survive logout, password reset, role removal or deprovisioning; SCIM lag keeps leavers active; stolen SCIM token creates admins or maps groups to privileged roles. | M | H | High | Missing (`docs/10` section 7 TODO) | Server-side session store with revocation; permissions resolved server-side per request; SCIM 2.0 `active=false` revokes sessions, refresh tokens and user-owned API keys at once; SCIM group mapping only to allow-listed non-privileged roles; per-tenant SCIM token hashed, rotatable, IP-restrictable | identity-access-engineer, integration-engineer | After disable, next request fails within TTL and refresh fails immediately; SCIM deactivate then refresh fails; SCIM group mapped to admin rejected | G3 |
| TI-19 | I-16 | E15, E4 | E, R | No step-up: a stale or hijacked session approves payroll, changes bank details, bulk exports or grants roles. | M | H | High | Missing | Sensitive actions need authentication within a short window (`auth_time`/`max_age` or local re-auth) and MFA; window configurable per tenant within a floor | identity-access-engineer, backend-engineer | Each sensitive endpoint rejects a session older than the window | G3 |

### 3.3 Authorisation, segregation of duties and support access

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-20 | I-22 | E4 | E | Endpoint shipped without an authorisation check (default allow). | H | H | High | Missing | One server-side policy layer, deny by default; every route declares a permission dependency; health probes are the only allow-listed public routes | backend-engineer, identity-access-engineer | Route inventory test at startup fails if any route lacks a permission declaration | G3 |
| TI-21 | A-07, I-23 | E4 | I | IDOR on employee, payslip and document IDs within a tenant across legal entity, location, department or reporting line. RLS protects only the tenant boundary. | H | H | High | Designed only (`secure-sdlc.md` IDOR item; `docs/06` role matrix empty) | Scoped repositories add the caller's ABAC filter to the SQL; out-of-scope returns 404; random UUIDs for public IDs (defence in depth) | identity-access-engineer, backend-engineer | Authorisation matrix tests generated from `docs/06`: each role x action x scope, including out-of-scope IDs in the same tenant, returns 403 or 404 | G3 |
| TI-22 | I-24 | E4 | E, I | ABAC scope wrong over time: transferred manager keeps access, future-dated moves, matrix and acting managers. | M | H | High | Missing | Scope evaluated at request time against the effective assignment (valid time); explicit rules for historical and future-dated access; delegation time-boxed | domain-architect, identity-access-engineer | After transfer effective date the old manager loses access; before it the new manager has none | G3 |
| TI-23 | I-25, D-18 (masking) | E4, E18 | I | Restricted fields leak through search, exports, reports, events, AI retrieval, error messages or audit payloads. | H | H | High | Missing | Field classification (TI-09) drives masking by default in serialisation, exports, search index, projections and AI retrieval; reveal needs permission, reason and audit event | identity-access-engineer, data-analytics-engineer, ai-intelligence-architect | Contract test over every response schema, export and AI tool: Restricted fields masked without reveal permission; reveal emits audit event | G3 |
| TI-24 | I-26 | E4 | T, E | Mass assignment: user edits own salary, manager, role or `tenant_id` through a profile update. | M | H | High | Missing | Per-action Pydantic input models with `extra="forbid"`; protected fields never on self-service models | backend-engineer | Extra protected fields rejected with 422 on every write route | G3 |
| TI-25 | I-27 | E4 | T, E | Maker-checker failure: the person who changed pay inputs approves the same run, or self-approves. | M | H | High | Missing | SoD rule in the policy layer computed from the audit trail at approval time; small tenants get a documented, alerted exception, never silent disablement | payroll-engine-engineer, identity-access-engineer | User who edited a component in the run gets 403 on approve; exception path emits alert | G3 |
| TI-26 | I-28 | E4 | T | Bank detail change fraud after account takeover redirects salary. | H | H | High | Missing | Step-up MFA; notification to existing verified channels; verification step (provider UNVERIFIED); per-tenant cooling period before payroll uses new details; HR-initiated changes need a checker | identity-access-engineer, payroll-engine-engineer | Payroll run within cooling period uses previous account; change without step-up refused; notification event asserted | G3 |
| TI-27 | I-29, I-30 | E4, E16 | E | Tenant admin or HR role escalates: self-grants roles, edits own pay or bank, approves own changes, hides it; delegation gives more than the delegator or chains. | M | H | High | Missing | No self-grant of privileged roles; privileged grants need a second admin (configurable floor); HR roles cannot edit own compensation or bank record; admin manages configuration, data access needs explicit roles; delegated rights are a time-boxed, non-transferable subset; all grants audited and notified to all tenant admins | identity-access-engineer, security-privacy-officer | Self-grant 403; own-record pay edit 403; delegation exceeding delegator rights rejected; notification event asserted | G3 |
| TI-28 | I-31 | E6, E10 | R | Access decisions and reveals not audited, or audit editable by tenant admins or the app role. | M | H | High | Missing | Append-only audit store; allow and deny decisions logged for Restricted data; no UPDATE or DELETE grant to `hcm_app` on audit tables | backend-engineer, security-privacy-officer | Migration test: `hcm_app` lacks UPDATE and DELETE on audit tables; reveal produces event | G4 |
| TI-29 | A-20, I-32, I-33 | E17, E16 | E, R | Cross-tenant support access has no mechanism, so the practical path is master credentials with ad hoc SQL, or silent impersonation with standing access; control plane console reaches data-plane data. | M | H | High | Missing (ECS Exec off, `modules/app/main.tf:483`) | No standing access; customer-granted, ticket-linked, time-boxed, read-only-by-default grant used through `tenant_session` as `hcm_app`; Restricted fields stay masked; customer-visible audit and banner; distinct token with `act` claim (RFC 8693); control plane holds no data-plane DB credentials; break-glass owner access logged (pgaudit availability on RDS 17 UNVERIFIED) | identity-access-engineer, platform-architect, customer-support-specialist | Support identity without grant 403; with grant succeeds and writes audit showing real actor; after expiry 403; infra test: control plane task role cannot read data-plane secrets | G4 |
| TI-30 | I-19, I-20, I-21 | E1, E4 | S, E | Public API key leaked, over-scoped or never expiring; API key bypasses ABAC because it is not a user; outbound webhook spoofed or replayed. | M | H | High | Missing | Prefixed high-entropy keys (secret-scanning friendly), stored hashed, shown once, scoped to tenant and scopes, expiry and rotation, creation with MFA and audit; keys belong to service principals evaluated by the same policy layer; HMAC over timestamp and body with tolerance window and dual-signing rotation | integration-engineer, identity-access-engineer | Key stored only as hash; expired or revoked key 401; out-of-scope 403; policy matrix runs for service principals; reference verifier rejects stale timestamp | L |

### 3.4 Async, documents, derived stores and exports

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-31 | A-12, A-14, I-12 | E7, E8 | S, T, I | Forged or altered SQS message carries another tenant's `tenant_id` and the worker trusts it; worker context (contextvars, caches, open session) from job N leaks into job N+1. Any holder of the shared task role can send. | M | H | High | Missing (worker not built; `modules/app/main.tf:168-171` grants Send and Receive to the shared role) | Messages carry IDs only; worker opens `tenant_session(envelope.tenant_id)` and loads the job or outbox row under RLS, rejecting if absent; idempotency key includes `tenant_id`; contextvar reset in `finally`; producer and consumer roles separated | backend-engineer, integration-engineer | Message with tenant B and job ID owned by A rejected with no side effect and a security audit event; A then B jobs in one process, B sees only B rows and B logs carry B's `tenant_id` | L |
| TI-32 | A-13, D-08 | E7 | D, I | One shared queue: a tenant's bulk job starves others on payroll day; personal data in message bodies retained 4 days on the queue and 14 days in the DLQ. | M | M | Medium | Partial (SSE-KMS on both queues; no payload rule) | Queues per job class; per-tenant concurrency caps; Pydantic message schema allows IDs only; DLQ inspection procedure | devops-sre, backend-engineer | Schema rejects fields outside the allow-list; load test: one tenant enqueues 10,000 jobs, another tenant's job meets the SLO | L |
| TI-33 | A-15, A-16, D-05, D-06 | E9, E1 | I, T | Cross-tenant document access: keys not tenant-prefixed or built from client input; task role reads, writes and lists the whole bucket; presigned URLs long-lived, leaked via logs, email or Referer. | M | H | High | Missing at app level; IAM bucket-wide (`modules/app/main.tf:160-167`) | Keys `tenants/{tenant_id}/{uuid}` built server-side by one helper; access only via a DB row looked up under RLS; remove `ListBucket` from the API role; per-tenant IAM scoping (session tags or access points), feasibility UNVERIFIED; presign GET only, single object, 300 seconds or less (engineering value, not legal), after authorisation, never logged, `Content-Disposition: attachment` | backend-engineer, cloud-security-engineer | Tenant A requests B's document ID, gets 404; key builder rejects `..`, client segments and foreign tenant prefix; presign helper refuses expiry above 300 seconds; log capture test finds no `X-Amz-Signature` | G4 |
| TI-34 | D-07 | E9 | T, I | Malicious upload (HTML, SVG, macro document, malware) served from the bucket executes in user context. | M | M | Medium | Missing | Content-type allow-list, server-side sniffing, malware scan before object is available, `X-Content-Type-Options` and attachment disposition | backend-engineer | SVG with script and EICAR file both rejected | L |
| TI-35 | A-17, A-19, D-22, D-23 | E18, TB8 | I | Cache keys without tenant, shared HTTP caching, search, analytics or vector copies without `tenant_id`; retrieval puts another tenant's chunks into a prompt; data sent to AI or third-party processors without minimisation or regional control. | M | H | High | Partial (`Cache-Control: no-store` default, `core/observability.py:25`); rest Designed only | Typed cache key builder with mandatory tenant first; no CDN caching of API routes; every derived store keeps `tenant_id` with the same RLS or a per-tenant namespace, filter before ranking; Restricted fields excluded from prompts unless approved; provider region and retention recorded | ai-intelligence-architect, data-analytics-engineer, backend-engineer | Same resource ID in two tenants yields different cache keys; builder without tenant raises; `no-store` on every API response; retrieval test with near-identical documents in two tenants never returns B to A; vector tables in the TI-03 catalogue test; prompt filter test for Restricted patterns | L |
| TI-36 | D-17, D-18 | E4, E1 | I, T, R | Bulk export exfiltration by an insider with a legitimate role (unmasked, unaudited, unlimited); CSV or XLSX formula injection in exported cells. | M | H | High | Missing (no export code) | One export helper: masking unless permission held, audited event with row count and fields, rate and size limits, prefix risky leading characters (`=`, `+`, `-`, `@`, tab, CR) | backend-engineer, frontend-engineer | Export without unmask permission returns masked values and an audit event; each trigger character neutralised; CI grep fails on direct `csv.writer` outside the helper | L |

### 3.5 Logging

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-37 | A-18, D-09, D-11 | E4, E10 | I, S | Personal data in application logs: SQLAlchemy error text with bound parameters (`hide_parameters` not set, `db.py:21`), tracebacks logged verbatim (`observability.py:42-43`), paths with natural identifiers (`:77`); client `X-Request-ID` accepted as any ASCII up to 64 characters (`:63`); no `tenant_id` field. | H | M | High | Partial (JSON logs, no bodies) | `create_engine(..., hide_parameters=True)`; surrogate UUIDs only in URLs; redaction filter for PAN, Aadhaar, IFSC, email, phone; request ID `[A-Za-z0-9-]{8,64}` else generated; `tenant_id` from authenticated context; log access restricted by role | backend-engineer, appsec-engineer | IntegrityError with a sentinel fake PAN, sentinel absent from all log output; redaction filter tests per pattern; email-shaped and control-character request IDs replaced; each request log line carries `tenant_id` once auth exists | G4 |
| TI-38 | D-10, D-12, A-18 (part) | E6, E2, E10 | I | RDS slow-query logging (`log_min_duration_statement=1000`, `modules/database/main.tf:29-32`) writes SQL with literal or parameter values to CloudWatch; WAF logs capture query strings with personal data (only `authorization` and `cookie` redacted). | M | H | High | Partial | Bound parameters only; `log_parameter_max_length=0` and `log_parameter_max_length_on_error=0` (availability in the RDS 17 parameter family UNVERIFIED) or rely on `pg_stat_statements`; WAF redacts query string; no personal data in query parameters by API design | database-reliability-engineer, infrastructure-engineer | conftest policy that the parameters are set; staging slow query with sentinel then log group search; Spectral rule forbidding Restricted fields as query parameters | G4 |
| TI-39 | C-25 | E10 | R | Logs below the required retention in India, or missing (ALB and S3 access logs skipped), so an incident cannot be investigated or reported in time. CERT-In Directions of 28 Apr 2022 under IT Act s.70B(6), effective 27 Jun 2022: logs of all ICT systems kept securely within Indian jurisdiction for a rolling 180 days, and incidents reported within 6 hours of noticing (substance confirmed 2026-12-31 from PIB release 1820904 and law-firm summaries; primary text, direction numbering and the FAQ position on copies abroad UNVERIFIED). DPDP Rules 2025 Rule 6: logs kept at least one year, from 13 May 2027 (secondary source; primary text UNVERIFIED). Applies to our own systems from first run, with or without personal data. | H | H | High | Partial (staging app and WAF logs 90 days, `envs/staging/main.tf:43`; ALB logs skipped `modules/app/main.tf:249`; S3 access logs skipped `:48`; flow logs 365; CloudTrail retention UNVERIFIED) | Every environment at least 180 days, production 365 days, all in ap-south-1 (India); ALB, S3 access and CloudTrail logs enabled with the same floor; clock source recorded (traceability of Amazon Time Sync to NIC or NPL UNVERIFIED) | infrastructure-engineer, detection-response-engineer | checkov custom: `retention_in_days` at least 180 on every log group and at least 365 in production; ALB and S3 access logging enabled | G2 |

### 3.6 Encryption, lifecycle, backups and residency

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-40 | D-02, D-03, D-24, C-20 | E6, E9, E7, E10, E19 | I, T, D | One CMK per environment covers RDS, secret, S3, SQS, logs and backup vault with a root `kms:*` policy, so one compromise exposes every tenant and no per-tenant crypto-shredding is possible; future per-tenant data keys misbound (ciphertext swapped between rows or tenants); key disabled or scheduled for deletion. | M | H | High | Partial (rotation on, 30-day window, SCP blocks deletion except apply role, `modules/kms/main.tf:14-22`, `org/main.tf:94`) | ADR: envelope encryption of Restricted columns with per-tenant data keys wrapped by KMS, encryption context with `tenant_id`, table, column and row ID, vetted AEAD library only; separate keys per store; key policy names task, execution and apply roles; CloudTrail alarm on `DisableKey` and `ScheduleKeyDeletion` | data-protection-engineer, aws-cloud-architect, backend-engineer | Owner-role read of a Restricted column yields ciphertext only; decrypt with wrong `tenant_id` context fails; ciphertext swap test fails; deletion alarm present in Terraform and fired in a drill | G3 |
| TI-41 | A-21, D-04, D-19, D-20 | E16, E6, E9, E19, E10 | I, S | Incomplete deletion: tenant offboarding leaves data in DB, S3 versions (90 days), PITR and backups (35 days), DR copy, logs (365 days) and DLQ; no retention schedule so data is kept too long or deleted too early; tenant IDs client-chosen or reused. | M | H | High | Missing (`docs/09` section 6 TODO) | Server-generated, never-reused tenant UUIDs; retention schedule per data category from `security-privacy-officer` (legal periods UNVERIFIED); scheduled deletion with audit and legal hold; data inventory per store; offboarding job across every catalogue store then key destruction via a dedicated role exempted from the deletion SCP | data-protection-engineer, platform-architect, infrastructure-engineer | Offboarding test in staging: zero rows, zero S3 objects and versions under prefix, key PendingDeletion, audit event; retention job test with and without legal hold; script asserting Terraform expiry values match the published retention table | G4 |
| TI-42 | D-21 | E6, E9 | R, I | Data subject request cannot find, export or correct one person's data within the deadline (UNVERIFIED), or discloses the wrong person's data. | M | H | High | Missing | Person-centric index by Person ID; DSR workflow with tenant (controller) identity verification; tenant-scoped export; correction as a new effective-dated version (rule 4) | data-protection-engineer, domain-architect | DSR export for a synthetic person returns all seeded records and none from another person or tenant | G4 |
| TI-43 | D-13, D-14, D-16 | E19, TB11, TB12 | E, T, I | Backups deleted or altered by a compromised production principal (vaults in the production account, no vault lock or access policy); unauthorised restore stands up a copy outside RLS and audit; production data copied to staging or a laptop by snapshot share, dump or CSV. | M | H | High | Partial (account and key separation; `docs/18` says staging synthetic only, not enforced) | Backup copy to a separate backup account; Vault Lock once retention is confirmed; vault access policy denying delete except backup admin; restore only via a break-glass role with MFA and alert on `Restore*`; SCP denying snapshot sharing outside the production account; synthetic data generator as the only staging seed | aws-cloud-architect, infrastructure-engineer, devops-sre | conftest policy requiring vault lock config; EventBridge rule on `Restore*` verified in a drill; SCP present and policy-tested; quarterly restore drill evidence | G4 |
| TI-44 | D-15 | E6, E9, E19, E18 | I | Residency breach: India tenant data, backups or logs leave India; region deny is a console Control Tower control, not in code. | L | H | Medium | Partial (DR copy to ap-south-2; ADR-0001 item 2) | Region allow-list SCP or Control Tower control recorded in code and evidence; tenant region from control plane checked on every storage and processor call; AI and sub-processor regions documented | platform-architect, grc-compliance-manager | Scheduled script lists resources outside ap-south-1 and ap-south-2 in data accounts, result attached as evidence | G4 |

### 3.7 Network and edge

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-45 | A-23, A-25, C-16, D-25 | E3, TB1, TB2, TB3 | I, S | Production ALB serves the API over plain HTTP when `certificate_arn` is empty (default `""`, `envs/production/variables.tf:26-30`; runbook sets it empty at first); DB connection uses `sslmode=require` (`core/config.py:32`), which encrypts but does not verify the server; ALB to task is HTTP inside the VPC. | M | H | High | Partial (`rds.force_ssl=1`; HTTP option intended for staging only) | Terraform validation or precondition: production requires a certificate and :80 always redirects; `sslmode=verify-full` with the RDS CA bundle in the image; in-VPC HTTP accepted for now (residual, section 5) | infrastructure-engineer, backend-engineer | `terraform validate` or plan for production with empty certificate fails; Security Hub ELB.1; unit test: `effective_database_url` contains `sslmode=verify-full` and `sslrootcert` | G2 |
| TI-46 | A-24 | E4, E6 | D | Unauthenticated `/health/ready` builds a new engine per call (`api/health.py:24`) with owner credentials, so floods exhaust DB connections for every tenant; WAF limits only per IP. | M | M | Medium | Missing | One module-level engine; readiness result cached for a few seconds; per-tenant limits after auth | backend-engineer, devops-sre | Load test: 200 requests per second keeps `pg_stat_activity` for the app user at or below pool size | G2 |
| TI-47 | C-22 | E4, E8 | I | Post-compromise exfiltration or connector SSRF over unrestricted egress (all protocols to `0.0.0.0/0`, `modules/app/main.tf:233-238`). | M | M | Medium | Partial (S3 gateway endpoint only) | Interface endpoints (ECR, logs, Secrets Manager, SQS, KMS); egress 443 only; DNS Firewall; connector egress allow-list | aws-cloud-architect, integration-engineer | conftest on SG egress; SSRF test: connector to `169.254.169.254` and private ranges refused | L |
| TI-48 | C-19, C-21 | E6, E9 | I | RDS reachable from the internet or without TLS; S3 bucket made public (account-level BPA is a console step). | L | H | Medium | RDS Exists (`database/main.tf:78`, SG by reference, `force_ssl`); S3 Partial (bucket BPA exists, no account-level BPA in code) | `aws_s3_account_public_access_block` per account; SCP denying changes to it; keep RDS controls | infrastructure-engineer | Security Hub S3.1 and RDS.2; checkov in CI | G2 |

### 3.8 CI/CD, AWS control plane and our estate

| ID | Sources | Element | STRIDE | Threat | L | I | Rating | State | Control | Owner | Test that proves it | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-49 | C-01, C-02, C-03, A-22 (part) | E13, TB6 | E | A workflow on any branch declares `environment: shared-infra`, `staging-infra` or `staging`, which GitHub auto-creates without protection, and assumes the AdministratorAccess apply role (shared account, so ECR and supply chain into production) or the staging deploy role; `production` and `production-infra` have no branch policy, admin bypass on, self-review allowed. Likelihood L: needs repo write (owner only), a compromised founder token or a misbehaving agent session; fork PRs cannot mint OIDC tokens. | L | H | Medium | Missing (`bootstrap/main.tf:121-125`, `:144-147`; three environments absent; runbook step 3 covers only production) | Create all five environments before bootstrap; `*-infra` and `staging` limited to `main`, `production` to `v*.*.*` tags; required reviewer on all `*-infra`; admin bypass off; custom OIDC sub template with `job_workflow_ref` and trust bound to the exact workflow (STS support for that key UNVERIFIED) | infrastructure-engineer | Scheduled workflow via `gh api`: five environments, branch policies set, reviewers on `*-infra`, `can_admins_bypass=false`; fails on drift | G2 |
| TI-50 | A-22, C-13, C-18 | E13, E11, E12 | E | Deploy role can `RegisterTaskDefinition` on `*`, `RunTask` any `hcm-*` family and `PassRole` any `hcm-*` role (`bootstrap/main.tf:216-245`); any workflow on `main` (not only `deploy.yml`) can assume the shared role (`:141-148`); with TI-01 open, an arbitrary task gets owner DB rights across tenants. | L | H | Medium | Partial (OIDC, environment-scoped subjects, PassRole limited to `ecs-tasks`) | PassRole to exact task and execution role ARNs; `RunTask` limited to the migrate family; trust bound to workflow path; after TI-01 the API execution role reads only the app secret | infrastructure-engineer, cloud-security-engineer | Access Analyzer policy check in CI; checkov on PassRole wildcard; Terraform test that `RunTask` resource is the migrate family only | G2 |
| TI-51 | C-04, C-05, C-14, C-15 | E13, E14 | T | Unreviewed or unverified image reaches production: a `v*` tag pushed on an unmerged commit builds and pushes to ECR (no tag ruleset); attestation produced but never verified at deploy; base images by tag (`backend/Dockerfile:2,3,13`; `postgres:17` in `ci.yml:54`); PR builds write the GHA cache read by release builds (cache scoping UNVERIFIED). | L | H | Medium | Partial (actions SHA-pinned; ECR IMMUTABLE; attestation at `deploy.yml:83-88`; ancestry check only in production job) | Tag ruleset on `refs/tags/v*` (creation restricted, no update or delete); tag runs resolve an existing digest only; `gh attestation verify` before `ecs-deploy.sh`; registry allow-list in the script; `FROM` by `@sha256`; separate cache scope or no cache for release builds | devops-sre, infrastructure-engineer | `gh api` ruleset assertion; tag run with no existing digest fails; production step fails closed on attestation; CI grep fails on `FROM` without `@sha256` | G2 |
| TI-52 | C-08, C-09, C-11, C-12, C-26 | E13, E20 | T, I | Terraform pipeline integrity: PR-triggered plan role can write and delete state in every account (`bootstrap/main.tf:169-176`) although plan runs with `-lock=false` (`infra.yml:67`); PR-controlled Terraform (external data source, malicious provider) runs during the production plan with `ReadOnlyAccess` (whether it excludes secret reads is UNVERIFIED); Dependabot PR behaviour with `id-token` UNVERIFIED; main apply uses `-auto-approve` on a fresh plan (`infra.yml:117`). Fork PRs cannot reach any role (verified). | L | H | Medium | Partial | Read-only state policy for plan (`GetObject`, `ListBucket`, `kms:Decrypt`); production plan only on `main` or founder label; scoped read instead of `ReadOnlyAccess`; tflint or conftest banning `external` data source and unpinned providers; apply the saved, reviewed plan file; keep no `pull_request_target`; require approval for external contributors (setting state UNVERIFIED) | infrastructure-engineer, devops-sre | checkov custom: plan role has no `s3:Put*` or `s3:Delete*`; workflow lint bans `pull_request_target`; apply fails if plan hash differs from the reviewed summary | G2 |
| TI-53 | C-06, C-07 | org SCPs, IAM | E | SCP security-services exemption is name-based (`org/main.tf:29-33`): the admin apply role can create `hcm-break-glass` or `aws-controltower-*`, assume it and disable CloudTrail, GuardDuty and Config or create IAM users; apply role can widen `hcm-github-*` trust or the OIDC provider for persistence. | L | H | Medium | Missing (no break-glass role defined in code) | SCP deny `iam:CreateRole`, `UpdateAssumeRolePolicy`, `Attach*`, `Put*RolePolicy`, `DeleteRole` on exempt names and `hcm-github-*`, and OIDC provider changes, except Identity Center admin or Control Tower; break-glass role defined in `org/` with MFA trust | cloud-security-engineer, infrastructure-engineer | checkov custom policy on the org SCP; EventBridge alert on `CreateRole` matching exempt names and on `UpdateAssumeRolePolicy` | G2 |
| TI-54 | C-24, D-14 (alarm), D-24 (alarm) | AWS accounts | R | No GuardDuty, Security Hub (FSBP and CIS), Config or Access Analyzer in code; a compromise goes undetected. | M | H | High | Missing (console steps, `docs/aws/setup-runbook.md:15-18`) | `infra/terraform/org/security` module: delegated admin in the security account, organisation auto-enable, FSBP and CIS standards, aggregator; CloudTrail alarms for KMS, restore and break-glass events | cloud-security-engineer | Scheduled `aws securityhub get-enabled-standards` check; monthly posture report | G2 |
| TI-55 | C-10 | E13 | I | Public repository: plan logs and step summaries are world-readable (account IDs, ARNs, `alarm_email` as SNS endpoint). The alarm address is personal data of the operator and a targeted phishing lead against the single privileged identity (TI-56). | H | M | High | Missing (`infra.yml:40, 67-68`; `modules/app/variables.tf:70`, `main.tf:579-583`) | `alarm_email` `sensitive = true`; redacted plan summary only; group alias instead of a personal address | infrastructure-engineer | Regex scan of `plan.txt` fails the job on an email pattern | G2 |
| TI-56 | I-35, I-37, C-28 | E17, AWS, GitHub | S, E | Compromise of the founder's AWS Identity Center or GitHub identity gives full production and data access; management account outside SCPs; leaver or contractor access not removed same day. | M | H | High | Partial (Identity Center with MFA; SCP denies IAM user keys and root; quarterly access review `docs/runbooks/access-review.md`) | Phishing-resistant MFA (security key) for Identity Center and GitHub; permission sets in Terraform; no standing admin in production data accounts, time-bound elevation; break-glass with alarm on use; console sign-in alerts; same-day leaver checklist | aws-cloud-architect, identity-access-engineer, people-operations-manager | Scheduled check: zero IAM users and access keys per account; Identity Center MFA configuration check; CloudTrail alarm on break-glass assume; access review evidence | G2 |
| TI-57 | I-36, A-22 (GitHub part) | E13 | T, E | A change reaches `main` without independent review: ruleset `protect-main` requires PR and checks (verified, direct push rejected) but 0 approving reviews, so an agent session or a stolen founder token can open and squash-merge a PR that passes CI, then deploy via OIDC (production still behind the environment reviewer). | L | H | Medium | Partial (ruleset active and tested; secret scanning, push protection, CodeQL, dependency review on) | Keep the ruleset; codify it and environment settings in a scheduled drift check; CODEOWNERS on `.github/` and `infra/`; production deploy stays behind the founder reviewer; independent review is structurally unavailable in solo-founder mode (residual, section 5) | devops-sre, infrastructure-engineer | Scheduled `gh api` job asserts `protect-main` exists with the verified settings and fails on drift | L |
| TI-58 | C-27 | Terraform | R | checkov skips without a review date (`bootstrap/main.tf:31-35, 200-201`; `modules/app/main.tf:45-49, 249, 269, 558`; `network/main.tf:63`; `kms/main.tf:12-13`; `ecr/main.tf:12`) silently become permanent. | M | L | Low | Partial | Add `review:` date to each skip; quarterly review | cloud-security-engineer | Governance check fails on a skip without a date | L |

Counts: High 42, Medium 15, Low 1 (58 total).

## 4. Gate groups

I block the design gate for the groups below until the named threats have their control in place and the proving test passing in CI. Mediums listed as blocking are blocking because the fix is small relative to the exposure.

### G1. Blocks: before the first tenant-owned table
Any migration creating a table with `tenant_id`.
- TI-01 High: the application must not connect as the owner role. BLOCKING.
- TI-02 High: single tenant-session dependency and lint rules. BLOCKING.
- TI-03 High: RLS catalogue test and isolation test as `hcm_app`. BLOCKING.
- TI-05 High: tenant-aware FKs and catalogue check. BLOCKING.
- TI-09 High: classification catalogue and CI check. BLOCKING.
- TI-04 Medium, TI-06 Medium, TI-07 Medium: catalogue tests added with TI-03.
- TI-08 (backfill rule only).

### G2. Blocks: before `AWS_DEPLOY_ENABLED` or any real environment
- TI-01 High (repeat): no task definition may reference the master secret.
- TI-45 High: production certificate precondition, `verify-full`.
- TI-54 High: detective controls in code before any workload runs.
- TI-56 High: phishing-resistant MFA and break-glass for the founder.
- TI-08 High: migrate role split.
- TI-49 Medium: create and protect all five environments before running the bootstrap. BLOCKING despite Medium: the bootstrap trust policies assume they exist.
- TI-52 Medium: read-only state for the plan role. BLOCKING (one-statement change).
- TI-53 Medium: SCP exemption hardening. BLOCKING (guardrails are otherwise ineffective against the role they constrain).
- TI-39 High (moved from G4 in 0.3): CERT-In log retention in India applies from the first running system, not from first personal data.
- TI-55 High (raised in 0.3): no personal address in world-readable workflow output.
- TI-46, TI-48, TI-50, TI-51 Medium. BLOCKING (confirmed by `security-privacy-officer` in 0.3: all G2 items block; each is a small change and nothing is deployed yet).

### G3. Blocks: before the auth build starts (design decisions)
The ADRs and `docs/06` sections in section 7 must exist and be reviewed before any authentication or authorisation code merges.
- High: TI-10, TI-11, TI-12, TI-13, TI-14, TI-15, TI-16, TI-17, TI-18, TI-19, TI-20, TI-21, TI-22, TI-23, TI-24, TI-25, TI-26, TI-27, TI-40.
- BLOCKING for the auth design gate: TI-10 and TI-11 (tenant binding), TI-15 (cross-tenant account takeover), TI-20 (deny by default), TI-21 (IDOR). TI-40 is BLOCKING before the first Restricted column (Person, bank, payroll tables).

### G4. Blocks: before the first real personal data in any environment
Also gated by the external penetration test required by CLAUDE.md section 3.
- High: TI-28, TI-29, TI-33, TI-37, TI-38, TI-41, TI-42, TI-43.
- Medium: TI-44.
- All G1, G2 and G3 items must be closed first.
- Privacy preconditions in section 4.1 must be met.

### L. Later (feature-triggered; each blocks its own feature's design gate)
- TI-30 High: before the public API or outbound webhooks ship.
- TI-31 High, TI-32 Medium: before the worker is built.
- TI-34 Medium: before document upload ships (TI-33 is already G4).
- TI-35 High: before any cache, search index, analytics warehouse or the intelligence service.
- TI-36 High: before any export or report download ships.
- TI-47 Medium: before the first connector.
- TI-57 Medium: residual candidate, keep drift check.
- TI-58 Low.

Counts by gate (primary placement): G1 8, G2 13 (plus TI-01 repeated), G3 19, G4 9, Later 9.

### 4.1 Legal and privacy overlay (security-privacy-officer)

Role: the tenant (employer) is the Data Fiduciary or controller; we are the Data Processor or processor. CERT-In applies to us directly. Items marked "knowledge" were not re-read against the primary text this session and are UNVERIFIED until they are.

| Obligation | Source | Applies from | Threats |
|---|---|---|---|
| ICT logs kept in India for a rolling 180 days; cyber incidents reported to CERT-In within 6 hours; point of contact designated | CERT-In Directions 28 Apr 2022, IT Act s.70B(6) (secondary sources checked 2026-12-31; item numbers UNVERIFIED) | 27 Jun 2022, so from our first running system | TI-39, TI-54, TI-44 |
| Reasonable security safeguards (encryption, access control, logging, log retention at least one year) | DPDP Act s.8(5); DPDP Rules 2025 Rule 6 (secondary source) | 13 May 2027 | TI-01 to TI-09, TI-23, TI-28, TI-37, TI-38, TI-40 |
| Breach intimation to the Board without delay and detailed report within 72 hours; affected principals told without delay; no severity threshold | DPDP Act s.8(6); Rules 2025 Rule 7(2)(a), 7(2)(b) | 13 May 2027 | Every TB4 threat; breach evidence depends on TI-28, TI-39, TI-54 |
| Erasure when the purpose ends; processor deletes at end of contract | DPDP Act s.8(7) and Rule 8 (knowledge); GDPR Art. 17 and 28(3)(g) (knowledge) | 13 May 2027; GDPR when an EU tenant is onboarded | TI-41, TI-43 |
| Processor only under a valid contract | DPDP Act s.8(2) (knowledge); GDPR Art. 28 (knowledge) | 13 May 2027 | TI-29, TI-35 (sub-processors) |
| Data principal rights: access, correction, erasure, grievance | DPDP Act s.11 to 13 (knowledge); GDPR Art. 12 to 16 (knowledge) | 13 May 2027 | TI-42 |
| Cross-border transfer by negative list; SDF localisation of notified data | DPDP Act s.16; Rule 13 (secondary source); no list notified as far as known | 13 May 2027 | TI-44, TI-35 |
| Breach deadlines in other jurisdictions are tenant configuration: GDPR 72 hours (Art. 33, knowledge), Singapore 3 days (PDPA, knowledge) | as cited | When a tenant in that jurisdiction is onboarded | TI-41, TI-42 |

Employee data processed by the tenant relies on DPDP Act s.7(i) (employment legitimate use), so consent is not the basis for core HR; this does not remove any obligation above.

Privacy preconditions for G4, in addition to the threats: (1) counsel-reviewed DPA and privacy notice template (`legal-contracts-advisor`, lawyer); (2) retention schedule per data category with cited legal periods (D15); (3) incident and breach runbook meeting the CERT-In 6-hour window and supporting tenants' DPDP Rule 7 reporting, with our contractual notice period to tenants (`detection-response-engineer`, `docs/19`); (4) CERT-In point of contact named and reachable; (5) records of processing per data category: purpose, lawful basis, retention, deletion path, transfer basis. Breach detection and notification are not modelled here; they need their own model with `detection-response-engineer`.

## 5. Residual risk

Reviewed by `security-privacy-officer` on 2026-12-31. No residual risk is accepted at version 0.3; all 58 threats are open. The founder is the only person who can accept risk. Each acceptance below applies only once its conditions exist, lapses at its expiry (at most 90 days, matching `vulnerability-management.md` section 4) and must be renewed in writing. A lapsed acceptance reopens the gate it affects.

| No. | Threat | Residual after control | Recommendation | Conditions and compensating controls | Expiry | Review date | Founder acceptance |
|---|---|---|---|---|---|---|---|
| R1 | TI-57 | No second human reviewer on merges to `main` | Accept with conditions | `protect-main` ruleset with required checks stays active; T-12 drift check running on a schedule; CODEOWNERS on `.github/` and `infra/`; production deploy and every `*-infra` apply behind the founder as environment reviewer; agent sessions never hold admin bypass. Void on the day a second engineer joins (then require one approving review) | 2027-03-31 | 2027-03-31, then quarterly at `/quarterly-grc` | Pending |
| R2 | TI-45 | Plain HTTP between ALB and API tasks inside private subnets | Accept with conditions | Internet listener HTTPS only with :80 redirect (Q3); DB `verify-full` (Q6); tasks in private subnets, no public IP, ingress only from the ALB security group by reference; VPC flow logs kept. Void if a customer contract or regulator requires end-to-end TLS, and re-decided at G4. Whether AWS encrypts this traffic in transit at the network layer for Fargate is UNVERIFIED and is not relied on | 2027-03-31 or G4, whichever first | 2027-03-31 | Pending |
| R3 | TI-40 | One customer-managed KMS key per environment shared by all stores and tenants | Accept with conditions, interim only | Account separation per environment; key policy names specific roles, root `kms:*` reviewed; SCP blocks key deletion; synthetic data only. Expires before the first Restricted column merges (D12 must land) | First Restricted column or 2027-03-31, whichever first | 2027-03-31 | Pending |
| R4 | TI-25 | Maker-checker exception for tenants with too few staff | Accept in principle, final decision at the D7 review | Exception switched on only by a tenant admin with an explicit acknowledgement recorded in audit; every self-approved run alerts all tenant admins and appears in a monthly report; never covers bank detail changes (TI-26 controls always apply) or role grants (TI-27); MSA or DPA states the tenant owns this decision (`legal-contracts-advisor`) | 90 days after D7 is approved | At the D7 design review | Pending |
| R5 | TI-55 | AWS account IDs and resource ARNs visible in public workflow output | Accept with conditions | Account IDs are identifiers, not credentials (AWS position cited from knowledge, UNVERIFIED); no secrets, personal data or plan values beyond resource addresses in summaries; secret scanning and push protection stay on | 2027-03-31 | 2027-03-31 | Pending |
| R6 | TI-55 | Operator's email address in public workflow output | Reject | Personal data in a world-readable log, and a phishing lead against the single privileged identity. Fix: `sensitive = true` (Q10), group alias, regex scan of `plan.txt`. Registered as SEC-2026-012 | n/a | n/a | Pending (confirm rejection) |
| R7 | TI-01 | Interim use of the RDS master credentials by the API in any environment, including staging | Reject | No compensating control reduces owner rights below cross-tenant read and write. Fix before G1 and G2. Registered as SEC-2026-001 | n/a | n/a | Pending (confirm rejection) |
| R8 | This document | Detailed threat model with confirmed open gaps and file references published in a public repository | Accept with conditions | Acceptable only while nothing is deployed and no personal data exists. Before G2 opens, either every G2 item is closed or detailed threat models and open finding detail move to private storage (private repository or GitHub security advisories), leaving a public summary | G2 | Before running the AWS bootstrap | Pending |

Founder decisions required (record each with date in this table and, for findings, in the exceptions table of `vulnerability-management.md`):
1. R1 to R5 and R8: accept with the stated conditions and expiry, or reject.
2. R6 and R7: confirm the rejection.
3. Approve the Restricted classification in section 1, including the default of not storing full Aadhaar numbers until a statutory need is confirmed.
4. Approve log retention values: at least 180 days in every environment and 365 days in production, all in India (cost to `finance-controller`).
5. Name the CERT-In point of contact (realistically the founder) and decide how the 6-hour reporting window is met in solo-founder mode before G4 (alerting to phone, a retained incident response provider, or both).
6. Approve spend and timing for phishing-resistant security keys (TI-56, before the AWS bootstrap), counsel for the DPA, privacy notice and retention periods, and the external penetration test (before G4).
7. Confirm the SLA due dates for SEC-2026-001 to SEC-2026-016, or request exceptions; and create the private GitHub security advisories that hold their detail (repository admin action).

## 6. Test backlog

Owners: `appsec-engineer` (AS) for code-level and CI tests, `offensive-security-tester` (OS) for adversarial suites and pre-production exercises. Other owners noted where the test is infrastructure-level.

| No. | Test | Covers | Owner | Gate |
|---|---|---|---|---|
| T-01 | Deployed-role assertion: API credentials are `hcm_app`, no BYPASSRLS, no superuser, own nothing (CI integration and `ecs-deploy.sh` smoke) | TI-01 | AS, database-reliability-engineer | G1 |
| T-02 | conftest or checkov policy: API and worker task definitions never reference the RDS master secret | TI-01, TI-50 | AS, infrastructure-engineer | G1 |
| T-03 | Semgrep and import-linter rules banning `Session(`, `.connect(`, `set_config` and session-level `SET` outside `hcm/core/db.py`, with fixtures | TI-02, TI-04 | AS | G1 |
| T-04 | `test_rls_catalogue` (ENABLE, FORCE, NULLIF policy with WITH CHECK, `tenant_id NOT NULL`, allow-list) | TI-03 | AS, database-reliability-engineer | G1 |
| T-05 | Isolation test rewritten to run as `hcm_app` in a data schema with UPDATE-to-other-tenant and cross-tenant DELETE cases; integration suite no longer runs as `postgres` | TI-03 | AS | G1 |
| T-06 | Pooled connection reuse test with `pool_size=1` and exception path, same `pg_backend_pid()` | TI-04 | AS | G1 |
| T-07 | Catalogue tests: composite tenant FKs, unique indexes lead with `tenant_id`, `security_invoker` views, `prosecdef` allow-list, no matviews | TI-05, TI-06, TI-07 | AS, database-reliability-engineer | G1 |
| T-08 | Migration classification check: every new column has class and category | TI-09 | AS | G1 |
| T-09 | Log capture with sentinel PAN through an IntegrityError; redaction filter per pattern; request ID validation; no `X-Amz-Signature` or `Authorization` in logs | TI-37, TI-33, TI-17 | AS | G4 (code now) |
| T-10 | `effective_database_url` uses `verify-full` and `sslrootcert`; production plan with empty certificate fails | TI-45 | AS, infrastructure-engineer | G2 |
| T-11 | Readiness flood load test against `pg_stat_activity` | TI-46 | OS | G2 |
| T-12 | Scheduled GitHub drift check: `protect-main` settings, five environments, branch policies, reviewers, admin bypass, tag ruleset | TI-49, TI-51, TI-57 | AS, devops-sre | G2 |
| T-13 | IAM policy checks in CI: plan role read-only on state, PassRole exact ARNs, RunTask migrate only, SCP denies on exempt names, Access Analyzer validation | TI-50, TI-52, TI-53 | AS, cloud-security-engineer | G2 |
| T-14 | Release integrity: attestation verify fails closed, registry allow-list, `FROM` digest grep, tag run without existing digest fails | TI-51 | AS | G2 |
| T-15 | OpenAPI-driven tenant-injection contract test (header, path, query, body) and schema test for `tenant_id` fields | TI-10, TI-24 | AS, OS | G3 |
| T-16 | Identity negative fixture suite: OIDC, SAML, JWT forgery and replay, IdP mix-up, unsolicited SAML | TI-14 | OS | G3 |
| T-17 | Cross-tenant account takeover suite: email linking, unverified domain, tenant switch, subdomain and cookie tossing | TI-11, TI-15, TI-16 | OS | G3 |
| T-18 | Session lifecycle: refresh reuse revokes family, revocation on disable and SCIM deactivate, step-up window, CSRF | TI-17, TI-18, TI-19 | AS | G3 |
| T-19 | Route inventory test: every route declares a permission | TI-20 | AS | G3 |
| T-20 | Authorisation matrix from `docs/06` for users and service principals, including out-of-scope IDs and effective-dated transfers | TI-21, TI-22, TI-30 | AS, OS | G3 |
| T-21 | Masking contract test over responses, exports, search and AI tools; reveal emits audit | TI-23, TI-36 | AS | G3 |
| T-22 | SoD and escalation suite: maker-checker, self-grant, own pay or bank edit, delegation subset, bank change cooling period | TI-25, TI-26, TI-27 | AS, OS | G3 |
| T-23 | Envelope encryption: wrong context and ciphertext swap fail; owner read returns ciphertext | TI-40 | AS | G3 |
| T-24 | Audit immutability: `hcm_app` lacks UPDATE and DELETE on audit tables | TI-28 | AS | G4 |
| T-25 | Support grant lifecycle and control plane secret access test | TI-29 | AS, OS | G4 |
| T-26 | S3 cross-tenant document fetch, key builder traversal, presign ceiling | TI-33 | AS, OS | G4 |
| T-27 | RDS and WAF log sentinel test in staging; parameter policy | TI-38 | AS, database-reliability-engineer | G4 |
| T-28 | Offboarding end-to-end, retention job with legal hold, DSR export completeness | TI-41, TI-42 | AS | G4 |
| T-29 | Backup and restore controls: vault lock policy, `Restore*` alert drill, snapshot sharing SCP | TI-43 | OS, infrastructure-engineer | G4 |
| T-30 | Worker forged-envelope and context-bleed tests; message schema allow-list; noisy-tenant load test | TI-31, TI-32 | AS, OS | L |
| T-31 | Upload abuse (SVG with script, EICAR), CSV formula injection, export audit and limits | TI-34, TI-36 | AS | L |
| T-32 | Cross-tenant retrieval and cache key tests; prompt filter | TI-35 | AS, OS | L |
| T-33 | SSRF suite for connectors (metadata endpoint, private ranges, redirects) | TI-47 | OS | L |
| T-34 | Pre-production adversarial exercise across TB4 by an external penetration tester (CLAUDE.md section 3) | all G1 to G4 | OS (prepares), external tester | G4 |

## 7. Design decisions required

| No. | Decision | Covers | Owner | Needed by |
|---|---|---|---|---|
| D1 | Identity provider ADR: managed versus self-hosted, judged on per-tenant OIDC and SAML, SCIM 2.0, WebAuthn, ap-south-1 residency, export, cost; vendor capabilities UNVERIFIED until checked in vendor docs | TI-12, TI-14 | identity-access-engineer | G3 |
| D2 | Identity and membership model: global person login with per-tenant memberships versus per-tenant identities; external identity key (tenant_id, idp_id, subject) | TI-11, TI-15 | identity-access-engineer, domain-architect | G3 |
| D3 | Session architecture: BFF cookies for web, PKCE for mobile, access token TTL, refresh rotation, server-side permission resolution | TI-17, TI-18 | identity-access-engineer | G3 |
| D4 | Tenant context binding: `TenantContext` from the auth dependency only, new `tenant_session` signature, import-linter rule, subdomain rule | TI-02, TI-10, TI-11 | identity-access-engineer, backend-engineer | G1 (signature), G3 |
| D5 | Policy layer: in-process Python versus OPA or Cedar; how ABAC scope is pushed into SQL for list and search | TI-20, TI-21, TI-22 | identity-access-engineer | G3 |
| D6 | Field classification and masking: where metadata lives, where masking happens, reveal workflow, inheritance by export, search and AI | TI-09, TI-23, TI-36 | data-protection-engineer, identity-access-engineer | G1 (catalogue), G3 |
| D7 | SoD catalogue and tenant configurability floor; small-tenant exception path; bank change cooling period | TI-25, TI-26, TI-27 | identity-access-engineer, payroll-engine-engineer | G3 |
| D8 | Support and impersonation model, customer consent UX, actor claim format, control plane credential separation | TI-29 | identity-access-engineer, platform-architect | G4 |
| D9 | Provisioning: SCIM versus JIT per edition, deprovisioning SLA, revocation propagation | TI-18 | identity-access-engineer, integration-engineer | G3 |
| D10 | Our estate: phishing-resistant MFA for AWS and GitHub, break-glass, codified GitHub settings | TI-56, TI-57, TI-49 | aws-cloud-architect | G2 |
| D11 | `hcm_app` credential mechanism: dedicated Secrets Manager secret versus IAM DB auth, and rotation | TI-01 | database-reliability-engineer, infrastructure-engineer | G1 |
| D12 | Envelope encryption and per-tenant keys ADR (data key granularity, encryption context, crypto-shredding, key per store) | TI-40, TI-41 | data-protection-engineer, aws-cloud-architect | Before first Restricted column |
| D13 | S3 tenant scoping: key layout, removal of `ListBucket`, feasibility of session-tag or access-point scoping | TI-33 | cloud-security-engineer | G4 |
| D14 | Audit store design (append-only mechanism, what is logged for allow and deny, tenant visibility) | TI-28, TI-29 | backend-engineer, security-privacy-officer | G4 |
| D15 | Retention schedule, DSR workflow and deadlines (legal values UNVERIFIED, from `security-privacy-officer` and counsel) | TI-41, TI-42 | security-privacy-officer | G4 |
| D16 | Job envelope and queue topology (IDs only, queues per class, per-tenant caps, producer and consumer roles) | TI-31, TI-32 | backend-engineer, platform-architect | Worker build |
| D17 | Backup account, Vault Lock mode and restore role | TI-43 | aws-cloud-architect | G4 |

## 8. Quick wins

Small code or Terraform changes, each under an hour, ordered by value.

| No. | Change | File:line | Closes or reduces |
|---|---|---|---|
| Q1 | Read-only state policy for the plan role (`GetObject`, `ListBucket`, `kms:Decrypt`); keep write for apply only | `infra/terraform/bootstrap/main.tf:164-183` | TI-52 |
| Q2 | `create_engine(url, pool_pre_ping=True, hide_parameters=True)` | `backend/src/hcm/core/db.py:21` | TI-37 |
| Q3 | Production `certificate_arn` validation (non-empty) or a precondition in the app module when the environment is production | `infra/terraform/envs/production/variables.tf:26-30`, `modules/app/main.tf:3` | TI-45 |
| Q4 | Create `staging`, `staging-infra`, `shared-infra` environments with branch policies and reviewer; set branch policies on the two production environments; admin bypass off (GitHub settings, not code) | GitHub settings; runbook `docs/aws/setup-runbook.md:51` | TI-49 |
| Q5 | Reuse one cached engine for readiness instead of `make_engine(url)` per request | `backend/src/hcm/api/health.py:24` | TI-46 |
| Q6 | `sslmode=verify-full&sslrootcert=...` and ship the RDS CA bundle in the image | `backend/src/hcm/core/config.py:32`, `backend/Dockerfile` | TI-45 |
| Q7 | Require an explicit owner `DATABASE_URL`; drop the fallback to app settings | `backend/migrations/env.py:10` | TI-08 |
| Q8 | Dedicated migrate task role and `readonlyRootFilesystem = true` on the migrate container | `infra/terraform/modules/app/main.tf:537`, `:538-553` | TI-08 |
| Q9 | Tighten request ID to `[A-Za-z0-9-]{8,64}` | `backend/src/hcm/core/observability.py:63` | TI-37 |
| Q10 | `sensitive = true` on `alarm_email` | `infra/terraform/modules/app/variables.tf:70` | TI-55 |
| Q11 | Add `log_parameter_max_length = 0` and `log_parameter_max_length_on_error = 0` (availability in the RDS 17 family UNVERIFIED, confirm with `aws rds describe-db-parameters` first) | `infra/terraform/modules/database/main.tf:29-32` | TI-38 |
| Q12 | Make `make_engine` private and add an import-linter contract | `backend/src/hcm/core/db.py:20` | TI-02 |
| Q13 | Pin `python:3.12-slim` and `uv` by `@sha256` digest | `backend/Dockerfile:2,3,13` | TI-51 |
| Q14 | Restrict `PassRole` to the exact task and execution role ARNs and `RunTask` to the migrate family | `infra/terraform/bootstrap/main.tf:228-245` | TI-50 |
| Q15 | Remove `s3:ListBucket` from the API task role | `infra/terraform/modules/app/main.tf:164-167` | TI-33 |

Not a quick win but the top priority: TI-01 (give `hcm_app` LOGIN through its own secret or IAM auth, wire it into `envs/staging/main.tf:40` and `envs/production/main.tf:45`, keep the master secret for migrate only). Needs D11 and a migration.

## 9. Hand-offs

- `appsec-engineer`: T-01 to T-10, T-12 to T-15, T-18 to T-28, T-30 to T-32; quick wins Q2, Q5, Q6, Q7, Q9, Q12.
- `offensive-security-tester`: T-11, T-16, T-17, T-20, T-22, T-25, T-26, T-29, T-30, T-32 to T-34.
- `identity-access-engineer`: D1 to D9; TI-10 to TI-30.
- `cloud-security-engineer` and `infrastructure-engineer`: TI-01, TI-08, TI-45, TI-48 to TI-55; Q1, Q3, Q4, Q8, Q10, Q11, Q13 to Q15; D10, D11, D13, D17.
- `database-reliability-engineer`: TI-01, TI-03 to TI-07, TI-38; confirm the PostgreSQL behaviour statements (owner bypass, FK checks bypass RLS, `security_invoker`, `rds_superuser` BYPASSRLS).
- `security-privacy-officer`: section 5 residual risk and classification confirmation done in 0.3; D14, D15 and primary-text verification of CERT-In and DPDP values outstanding.
- `vulnerability-manager`: track SEC-2026-001 to SEC-2026-016 in `docs/security/findings.md`.
- `detection-response-engineer`: breach detection and notification model and runbook (section 4.1 precondition 3).

## 10. Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-12-31 | Four specialist passes in `_work/` (architecture A-01 to A-25, identity I-01 to I-37, data protection D-01 to D-25, cloud C-01 to C-29) |
| 0.2 | 2026-12-31 | Merged and de-duplicated into TI-01 to TI-58. Resolved with orchestrator-verified facts: `protect-main` ruleset active and tested (I-36 and A-22 GitHub notes superseded); environment state confirmed (only `production`, `production-infra`); master secret use in API and migrate confirmed; AWS not bootstrapped and auth not built, so AWS and identity threats rated as latent. Likelihood of threats needing repo write lowered to L (TI-49 to TI-53, TI-57). |
| 0.3 | 2026-12-31 | Review by `security-privacy-officer` (numbered 0.3 because 0.2 was already used by the merge). Gate decision block added. TI-39 raised Medium to High (L M to H, I M to H) and moved G4 to G2: logs are disabled or below 180 days as configured, and CERT-In retention applies from the first running system regardless of personal data. TI-55 raised Medium to High (I L to M): the alarm address is personal data in a public log and a phishing lead against the sole privileged identity. TI-01 High confirmed (latent: no tenant table and nothing deployed; becomes Critical under `vulnerability-management.md` once a tenant table runs in a deployed environment). All G2 Mediums confirmed as blocking. Restricted classification confirmed and extended (disability, criminal records, GDPR special categories, Aadhaar minimisation). Section 4.1 legal overlay and G4 privacy preconditions added. Section 5 filled with recommendations R1 to R8, founder acceptance pending. Existing defects registered as SEC-2026-001 to SEC-2026-016. |
