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
6. Money uses exact decimal types (Python `Decimal`, PostgreSQL `numeric`). Never float. Rounding rules come from the country pack, not code defaults.
7. Every tenant-owned row carries `tenant_id`; RLS plus tenant-aware foreign keys enforce isolation. A query path that bypasses tenant scoping is a P0 defect.
8. Domain events go through a transactional outbox. Consumers are idempotent.
9. AI never decides payroll amounts, statutory compliance, termination, or final hiring. AI may analyse, explain, recommend, and initiate approved workflows, under the caller's permissions, with audit.
10. No compliance claim (statutory, certification, country coverage) ships in UI, docs or marketing until the compliance owner has signed it off with a cited source.
11. Do not guess APIs, versions, rates, dates, thresholds or legal provisions. Cite a source or mark it `UNVERIFIED`.

## 2. Architecture baseline (change only via ADR)

| Area | Decision |
|---|---|
| Shape | Modular monolith, bounded contexts as Python packages with enforced import boundaries |
| Backend | Python + FastAPI, SQLAlchemy 2.x, Pydantic v2 |
| Frontend | React + TypeScript, shared design system |
| Database | PostgreSQL, logical schemas per domain, RLS for tenancy |
| Async | Celery for simple jobs; Temporal for long-running durable workflows (payroll runs, approvals) |
| Events | Transactional outbox; Kafka/Redpanda only when an ADR justifies it |
| Storage | S3-compatible object storage |
| AI | Separate Python intelligence service, permission-aware retrieval, pgvector first |
| Planes | Control plane (tenants, billing, entitlements, region) separate from data plane |
| Cloud | AWS, ap-south-1 first; multi-account; ECS Fargate, RDS PostgreSQL, SQS, S3, KMS (ADR-0001) |
| CI/CD | GitHub Actions, OIDC to AWS, build once and promote by digest, Terraform via CI only (ADR-0002) |

ADRs live in `docs/adr/`. Template: `docs/adr/0000-template.md`.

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
| `backend-engineer` | FastAPI services, persistence, migrations |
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
- Tests: unit, integration, tenant-isolation test for any new tenant-owned table.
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

Code folders: `backend/` (walking skeleton: FastAPI, health probes, tenant-session helper, reference RLS isolation test), `infra/terraform/` (AWS), `.github/` (CI/CD). `frontend/` and `intelligence/` are created when their build starts.
Also created when first used: `grc/`, `partners/`, `company/`, `analytics/`.

## 8. Writing style

Concise, no emojis, no em-dashes. British spelling in product docs (organisation, localisation) to match the baseline.
