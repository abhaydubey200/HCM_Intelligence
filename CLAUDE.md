# HCM Intelligence (working name, repo folder "Udaan HR")

A global Human Capital Management and Workforce Operations SaaS, with India as the first implementation market.
Product baseline: the 31 Dec 2026 strategy text, plus the research validation in `reports/` and the governing docs in `docs/`.

This file is the project constitution. Every human and every agent working here follows it.

## 1. Non-negotiable product rules

1. One product, one codebase. No customer-specific branches or forks. Every request is classified (see 4) before work starts.
2. Global first, India first-implemented. No Indian (or any country) logic in the universal core. Country behaviour lives in versioned country packs.
3. Universal workforce model: Person, Worker, Work Relationship, Employment, Position, Assignment, Legal Entity, Work Location, Payroll Relationship, Compensation are separate entities. Never model "employee" as one wide table.
4. Effective dating everywhere HR history matters. Corrections never overwrite history; they create new versions with valid-time and transaction-time.
5. Completed payroll results are immutable. Corrections are retro or off-cycle runs that reference the original.
6. Money uses exact decimal types (Java `BigDecimal`, Python `Decimal` in the AI service, PostgreSQL `numeric`). Never float. Rounding rules come from the country pack, not code defaults.
7. Every tenant-owned row carries `tenant_id`; RLS plus tenant-aware foreign keys enforce isolation. A query path that bypasses tenant scoping is a P0 defect.
8. Domain events go through a transactional outbox. Consumers are idempotent.
9. AI never decides payroll amounts, statutory compliance, termination, or final hiring. AI may analyse, explain, recommend, and initiate approved workflows, under the caller's permissions, with audit.
10. No compliance claim (statutory, certification, country coverage) ships in UI, docs or marketing until the compliance owner has signed it off with a cited source.
11. Do not guess APIs, versions, rates, dates, thresholds or legal provisions. Cite a source or mark it `UNVERIFIED`.

## 2. Architecture baseline (change only via ADR)

Approved architecture (ADR-0003): modular core, multi-tenant SaaS, cell-based deployment, selective microservices, AI intelligence layer. Build the smallest architecture that meets present requirements; every item marked "by ADR" stays out until an ADR shows a measured need.

| Area | Decision |
|---|---|
| Core backend | Java 25 LTS, Spring Boot 4.2, Spring Modulith modular monolith, Maven (`backend/`). The system of record for all HR and payroll logic |
| Persistence | Spring Data JDBC or JPA chosen per module (never both for one module's tables), Flyway migrations, expand and contract |
| API | REST with OpenAPI, request and response DTOs, versioned; gRPC internally only by ADR |
| Frontend | React + TypeScript (strict), Vite today; Next.js 16 only by ADR. Never business logic in the frontend or route handlers |
| Motion and visuals | Tiered (ADR-0004, `docs/engineering/motion-and-interaction.md`): CSS and `motion` in the product core; Rive and dotLottie for moments; three.js, React Three Fiber and Rapier or Matter.js physics only on showcase surfaces; reduced motion honoured; premium means fast and clear first |
| AI | Python FastAPI service (`intelligence/`): LLM, RAG, analytics, ML. Never a second HR business engine; calls go through the core API's authorisation |
| Database | PostgreSQL 18, logical schemas per domain, RLS for tenancy, decimal money, `timestamptz` |
| Async | Transactional outbox to SQS with idempotent workers; Temporal for durable workflows; Kafka only by ADR |
| Cache, analytics, search | Valkey, ClickHouse, OpenSearch only by ADR; PostgreSQL search first |
| Storage | S3-compatible object storage, tenant-scoped keys |
| Planes and cells | Control plane (tenants, billing, entitlements, placement, region) separate from the tenant data plane; start with one production cell; tenant-to-cell placement metadata |
| Observability | OpenTelemetry, Prometheus, Grafana; CloudWatch until then; no personal data in logs, labels or traces |
| Cloud | AWS only, ap-south-1 first; multi-account; ECS Fargate, RDS PostgreSQL, SQS, S3, KMS (ADR-0001); Kubernetes only by ADR |
| CI/CD | GitHub Actions, OIDC to AWS, build once and promote by digest, Terraform via CI only (ADR-0002) |

Forbidden without an ADR: another backend language or framework (no Go, Rust or Node.js business services, no new Python HR modules), another ORM, frontend framework, database, broker, cache or cloud, a new microservice, distributed transactions, a change to tenancy strategy, employee data ownership or authentication architecture. Every ADR covers decision, business reason, engineering justification, alternatives, performance, security, operations, cost, migration and rollback. Upgrade a major dependency only after checking official documentation, security support and compatibility; pin versions; never ship beta, snapshot or experimental releases.

ADRs live in `docs/adr/` (template `0000-template.md`). Architecture documents: `docs/architecture/`, `docs/engineering/`, `docs/operations/`.

### 2.1 Tenant security rules
1. Tenant context comes from the authenticated identity and verified server-side membership, never from the browser (headers, path, body).
2. Tenant-owned data is reached only through `TenantTransactions`, which applies `app.tenant_id` transaction-locally.
3. Every tenant-owned table has `id`, `tenant_id`, `created_at`, `updated_at`, `created_by`, `updated_by`; tenant-scoped unique constraints, composite indexes and foreign keys; `ENABLE` and `FORCE ROW LEVEL SECURITY` with the fail-closed policy `tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid`.
4. The API connects as `hcm_app` (no BYPASSRLS, owns nothing). Only the migrate task holds owner credentials.
5. Cache keys, object storage keys, search indexes, jobs and AI retrieval are tenant-scoped. Administrative cross-tenant access is explicit, authorised and audited.
6. A cross-tenant access defect blocks release.

### 2.2 Enforcement in the build
`./mvnw verify` runs Spring Modulith verification (module boundaries, no cycles), ArchUnit rules (no floating point, tenant access only through the tenancy module), Testcontainers tenant isolation tests as `hcm_app`, and the tenant table catalogue check. CI fails if those suites do not run. Never suppress a failing test to get a green build, and never report a test you did not run.

## 3. The agent team

Agents live in `.claude/agents/`. The main session acts as the **orchestrator**: it routes work, sequences handoffs, and merges results. Subagents do not spawn other subagents.

| Agent | Owns |
|---|---|
| `product-strategist` | Vision, PRD, scope, editions, prioritisation, requirement classification |
| `commercial-strategist` | Pricing, packaging, GTM, competitive positioning |
| `domain-architect` | Universal workforce model, bounded contexts, ERD, events |
| `platform-architect` | Multi-tenancy, control/data plane, infra, deployment models, ADRs |
| `india-compliance-specialist` | India Labour Codes, payroll statutory rules, statutory reports |
| `localisation-architect` | Country-pack framework and non-India countries |
| `payroll-engine-engineer` | Gross-to-net engine, rule versioning, retro, reconciliation |
| `backend-engineer` | Java and Spring Boot core services, persistence, Flyway migrations |
| `frontend-engineer` | React/TS app, role workspaces, design system implementation |
| `ux-designer` | Journeys, screen specs, accessibility, design system |
| `integration-engineer` | Integration Hub, connectors, webhooks, public API |
| `ai-intelligence-architect` | Copilots, agents, RAG, AI governance |
| `security-privacy-officer` | Threat models, IAM, DPDP/GDPR/AI-law controls, certifications |
| `data-analytics-engineer` | Metrics layer, projections, warehouse, workforce intelligence |
| `qa-engineer` | Test strategy, payroll golden datasets, regression |
| `devops-sre` | CI/CD, environments, observability, DR, cost |
| `implementation-lead` | Onboarding, migration, industry templates, customer rollout |
| `docs-governor` | The 20 governing documents, traceability, versioning |
| `delivery-manager` | Solo-capacity roadmap, weekly plans and reviews, risks, sequencing |
| `code-reviewer` | Pre-merge review against this constitution |
| `mobile-engineer` | Employee and manager mobile app, offline attendance, kiosk mode |
| `help-content-writer` | Help centre, customer release notes, training material |
| `presales-engineer` | Discovery, demos, proposals, ROI models, RFPs, pilots |
| `marketing-strategist` | Positioning, website, content, campaigns, case studies |
| `customer-support-specialist` | Ticket triage, escalation, SLAs, knowledge base gaps |
| `payroll-operations-specialist` | Monthly payroll runs, cut-offs, parallel runs, statutory due dates |
| `legal-contracts-advisor` | Draft MSA, DPA, SLA, privacy policy, redlines (counsel approves) |
| `finance-controller` | Budget, runway, cost register, unit economics (CA confirms tax) |
| `regulatory-monitor` | Watch regulatory change, write impact notes for compliance |
| `aws-cloud-architect` | AWS landing zone, accounts, network, service choices, Well-Architected reviews |
| `infrastructure-engineer` | Terraform modules and environments, OIDC roles, policy-as-code |
| `database-reliability-engineer` | PostgreSQL migrations safety, RLS performance, backups, restore drills |
| `grc-compliance-manager` | ISO 27001 / SOC 2 programme, risk register, policies, control evidence |
| `customer-success-manager` | Adoption, health scores, QBRs, renewals, expansion |
| `partnerships-manager` | Payroll, biometric, accounting and channel partners, AWS Marketplace |
| `people-operations-manager` | Hiring and HR for our own company |
| `corporate-compliance-officer` | Our own company's ROC, GST, TDS and registrations (CA files) |
| `product-analytics-manager` | Product usage analytics, activation, retention, experiments |
| `security-architect` | Threat models, security design review, secure defaults |
| `appsec-engineer` | Secure code review, scanner triage, security tests |
| `identity-access-engineer` | Authentication, SSO, MFA, RBAC/ABAC, field-level access, staff access |
| `data-protection-engineer` | Classification, encryption, masking, retention, deletion, residency |
| `cloud-security-engineer` | AWS security services, IAM, SCPs, KMS, network, security logging |
| `supply-chain-security-engineer` | Actions pinning, dependencies, SBOM, provenance, images |
| `ai-security-engineer` | Prompt injection, retrieval permissions, agent tools, AI red team |
| `detection-response-engineer` | Logging standard, detections, security incidents, breach reporting |
| `vulnerability-manager` | Findings register, remediation SLAs, exceptions, metrics |
| `offensive-security-tester` | Internal attack testing (local and staging only), external pentest pack |

Solo-founder mode: the founder is the only human on the team, so the founder approves every gate. Three gates also need an outside professional before anything reaches customers: statutory rules (payroll consultant or CA), contracts and privacy documents (lawyer), and security before handling real personal data (penetration tester). Agents prepare the work for them; they do not replace them.

Full operating model, RACI, handoff protocol and the solo-founder operating rhythm: `docs/operating-model/agent-team.md`.

Slash commands in `.claude/commands/`: `/feature-intake`, `/adr`, `/compliance-check`, `/team-review`, `/weekly-plan`, `/review-code`, `/release`, `/onboard-customer`, `/payroll-run-check`, `/reg-watch`, `/proposal`, `/support-triage`, `/month-close`, `/infra-change`, `/incident`, `/quarterly-grc`, and the security set `/threat-model`, `/sec-review`, `/vuln-triage`, `/ai-red-team`, `/pentest-prep`, `/security-posture`.

Security team: `security-privacy-officer` leads ten security specialists; programme, cadence and decision rights in `docs/security/README.md`.

## 4. Requirement intake (every request)

Classify before building. Use `/feature-intake`.

| Class | Where it goes |
|---|---|
| Core | Universal product |
| Configuration | Tenant-defined rules/fields/workflows, no code |
| Industry pack | Reusable installable template |
| Country pack | Versioned local regulatory content |
| Premium module | Entitlement-gated capability |
| Integration | Connector in the Integration Hub |
| Enterprise extension | Governed extension point, never a fork |

## 5. Delivery workflow

`Intake -> Spec (PRD/FRS section) -> Design (ADR, ERD, screen spec) -> Build -> Verify (tests, security, compliance) -> Release -> Learn`

Gates:
- Spec gate: `product-strategist` approves scope and acceptance criteria.
- Design gate: `domain-architect` or `platform-architect` approves; `security-privacy-officer` reviews anything touching personal data.
- Compliance gate: `india-compliance-specialist` (or `localisation-architect`) signs off any statutory logic, with sources.
- Verify gate: `qa-engineer` confirms tests; payroll changes need golden-dataset parity.

## 6. Definition of done

- Acceptance criteria met and traced to a requirement ID.
- Tests: unit, integration (Testcontainers), API contract, migration, tenant isolation for any new tenant-owned table, authorisation for any new endpoint, payroll golden datasets for payroll changes.
- Migrations are reversible or have a documented forward-fix.
- Audit events emitted for every state change on HR, payroll, or access data.
- Docs updated (FRS section, API spec, ADR if a decision changed).
- No `UNVERIFIED` statutory value left in shipped code.

## 7. Repository layout

```
docs/                 20 governing documents, ADRs, operating model
research_notes/       raw research by topic
reports/              synthesised research reports
.claude/agents/       agent team definitions
.claude/commands/     team slash commands
video/                proposal video pipeline
```

Created when first used: `docs/delivery/`, `docs/regulatory/`, `docs/releases/`, `content/` (help and release notes), `sales/`, `marketing/`, `customers/`, `support/`, `operations/payroll/`, `legal/`, `finance/`. Customer personal data never goes in the repository; refer to records by ID.

Code folders: `backend/` (core platform, Java and Spring Boot: probes, tenancy module, Flyway baseline, RLS isolation suite), `intelligence/` (AI service skeleton, Python FastAPI), `frontend/` (React skeleton), `infra/terraform/` (AWS), `.github/` (CI/CD), `tools/ci/` (constitution check).
Also created when first used: `grc/`, `partners/`, `company/`, `analytics/`.

## 8. Writing style

Concise, no emojis, no em-dashes. British spelling in product docs (organisation, localisation) to match the baseline.
