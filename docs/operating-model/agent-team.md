Document: Agent Team Operating Model
Version: 0.2
Status: Draft
Owner: docs-governor
Approvers: Product owner (human)
Last updated: 2026-12-31

# Agent team operating model

## 1. Structure

The main Claude Code session is the **orchestrator**. It reads the request, classifies it, picks the agents, sequences handoffs, and merges results. Subagents run with a fresh context, so the orchestrator must pass each one: the requirement ID, the relevant doc paths, and the expected output path.

Humans stay accountable. Agents draft, design, build and verify; a named human approves gates, legal content, pricing and releases.

```
                         HUMAN PRODUCT OWNER
                                 |
                        ORCHESTRATOR (main session)
                                 |
   +-------------+---------------+---------------+-------------+
   |             |               |               |             |
 STRATEGY     ARCHITECTURE    COMPLIANCE       BUILD        ASSURANCE
 product-     domain-         india-           backend-     qa-engineer
 strategist   architect       compliance-      engineer     security-
 commercial-  platform-       specialist       frontend-    privacy-officer
 strategist   architect       localisation-    engineer     docs-governor
              ai-intelligence architect        payroll-
              -architect                       engine-engineer
                                               integration-engineer
                                               data-analytics-engineer
                                               ux-designer
                                               devops-sre
                                 |
                        DELIVERY: implementation-lead
```

### 1.1 Full team (48 agents)

| Group | Agents |
|---|---|
| Strategy | product-strategist, commercial-strategist |
| Architecture | domain-architect, platform-architect, ai-intelligence-architect, aws-cloud-architect |
| Compliance | india-compliance-specialist, localisation-architect, regulatory-monitor, grc-compliance-manager |
| Build | backend-engineer, frontend-engineer, mobile-engineer, payroll-engine-engineer, integration-engineer, data-analytics-engineer, ux-designer |
| Cloud and operations | infrastructure-engineer, devops-sre, database-reliability-engineer |
| Assurance | code-reviewer, qa-engineer, docs-governor |
| Security (led by security-privacy-officer) | security-privacy-officer, security-architect, appsec-engineer, identity-access-engineer, data-protection-engineer, cloud-security-engineer, supply-chain-security-engineer, ai-security-engineer, detection-response-engineer, vulnerability-manager, offensive-security-tester |
| Go to market | marketing-strategist, presales-engineer, partnerships-manager, help-content-writer, product-analytics-manager |
| Customer operations | implementation-lead, payroll-operations-specialist, customer-support-specialist, customer-success-manager |
| Company | delivery-manager, finance-controller, legal-contracts-advisor, corporate-compliance-officer, people-operations-manager |

### 1.2 Solo-founder mode

The founder is the only human. Every gate in section 2 is approved by the founder, and three need an outside professional before anything reaches customers:

| Gate | Outside professional | Prepared by |
|---|---|---|
| Statutory rules and payroll go-live | Payroll consultant or chartered accountant | india-compliance-specialist, payroll-operations-specialist |
| Contracts, terms, privacy policy, DPA | Lawyer | legal-contracts-advisor |
| First real personal data in production | Penetration tester | offensive-security-tester, security-architect, security-privacy-officer |
| Tax and statutory accounts | Chartered accountant | finance-controller |

Rules for solo mode:
- Plan to 70% of available hours; payroll deadlines and support take the rest (`/weekly-plan`).
- No change merges without `/review-code`, because there is no second human reviewer.
- No deploy during a customer's payroll window (`operations/payroll/calendar.md`).
- One release goal at a time; everything else waits in the backlog.

### 1.3 Operating rhythm

| Cadence | Command | Agent |
|---|---|---|
| Every change | `/review-code` | code-reviewer |
| Weekly | `/weekly-plan plan` and `/weekly-plan review` | delivery-manager |
| Weekly | `/reg-watch` | regulatory-monitor, then india-compliance-specialist |
| Weekly | `/support-triage queue` | customer-support-specialist |
| Monthly, per customer | `/payroll-run-check <customer> <month> pre`, then `post` | payroll-operations-specialist |
| Monthly | `/month-close <month>` | finance-controller |
| Each release | `/release <version>` | multi-agent gate sequence |
| Each new customer | `/proposal`, then `/onboard-customer` | presales-engineer, implementation-lead |
| Each infrastructure change | `/infra-change` | aws-cloud-architect, infrastructure-engineer |
| Any production incident | `/incident` | devops-sre, customer-support-specialist |
| Quarterly | `/quarterly-grc` | grc-compliance-manager, database-reliability-engineer |
| Every sensitive change | `/sec-review` | appsec-engineer and specialists |
| Each new module, integration or AI feature | `/threat-model` | security-architect and specialists |
| Weekly | `/vuln-triage all` | vulnerability-manager |
| Monthly | `/security-posture` | security team, report by security-privacy-officer |
| Each AI release | `/ai-red-team` | ai-security-engineer |
| Before real personal data, then yearly | `/pentest-prep` | offensive-security-tester |
| Monthly | company compliance calendar | corporate-compliance-officer |

## 2. Workflow and gates

| Stage | Lead | Consulted | Gate / exit criterion |
|---|---|---|---|
| Intake | product-strategist | implementation-lead, commercial-strategist | Request classified, REQ ID assigned |
| Spec | product-strategist | ux-designer, domain-architect | Acceptance criteria approved |
| Design | domain-architect / platform-architect | security-architect, security-privacy-officer, ai-intelligence-architect | ERD/ADR approved; PII classified; threat model with no open High |
| Compliance spec | india-compliance-specialist / localisation-architect | payroll-engine-engineer | Rules cited, test vectors written, legal review flagged |
| Build | backend / frontend / payroll / integration engineers | domain-architect | Code + tests pass locally |
| Verify | qa-engineer | appsec-engineer, security-privacy-officer | Tests, isolation suite, payroll parity, security checks green |
| Release | devops-sre | docs-governor | Deployed, docs and release notes updated |
| Learn | implementation-lead | product-strategist | Feedback classified into backlog |

## 3. RACI for the 20 governing documents

R = writes, A = approves (human sign-off always required in addition), C = consulted.

| # | Document | R | A | C |
|---|---|---|---|---|
| 01 | Product Vision & Strategy | product-strategist | Product owner | commercial-strategist |
| 02 | Competitor Intelligence | commercial-strategist | product-strategist | all |
| 03 | Master PRD | product-strategist | Product owner | domain-architect, ux-designer |
| 04 | Functional Requirements Spec | product-strategist | product-strategist | all domain agents |
| 05 | Module & Feature Catalogue | product-strategist | Product owner | commercial-strategist |
| 06 | User Roles & Permission Matrix | security-privacy-officer | platform-architect | product-strategist |
| 07 | UI/UX Design System & Screens | ux-designer | product-strategist | frontend-engineer |
| 08 | Multi-Tenant Architecture | platform-architect | CTO | security-privacy-officer, devops-sre |
| 09 | Database Design & ERD | domain-architect | platform-architect | backend-engineer |
| 10 | API & Integration Spec | integration-engineer | platform-architect | domain-architect |
| 11 | Country Localisation Architecture | localisation-architect | platform-architect | india-compliance-specialist |
| 12 | India Payroll & Compliance | india-compliance-specialist | Qualified payroll/legal reviewer | payroll-engine-engineer |
| 13 | AI & Workforce Intelligence | ai-intelligence-architect | CTO | security-privacy-officer |
| 14 | Security & Privacy | security-privacy-officer | CTO / DPO | platform-architect |
| 15 | Subscription & Billing | commercial-strategist | Product owner | platform-architect |
| 16 | Industry Templates | implementation-lead | product-strategist | domain-architect |
| 17 | Testing & QA Strategy | qa-engineer | CTO | all engineers |
| 18 | DevOps & Deployment | devops-sre | platform-architect | security-privacy-officer |
| 19 | DR & Business Continuity | devops-sre | CTO | security-privacy-officer |
| 20 | Roadmap | product-strategist | Product owner | all |

## 4. Handoff protocol

Every agent ends its work with a handoff block:

```
HANDOFF
From: <agent>
To: <agent>
Requirement: REQ-...
Produced: <paths>
Decisions made: <list>
Open questions: <list>
Unverified items: <list>
Risks: <list>
```

The orchestrator does not start the next agent while "Unverified items" contains statutory values or security assumptions that block that agent's work.

## 5. Parallelism rules

- Agents that only read and write docs in different files can run in parallel (e.g. ux-designer and domain-architect on the same feature).
- Two writers never edit the same files at the same time.
- Build agents start only after the design gate.

## 6. Standard plays

| Play | Sequence |
|---|---|
| New module | product-strategist -> (domain-architect + ux-designer in parallel) -> security-privacy-officer -> backend + frontend -> qa-engineer -> docs-governor |
| New statutory rule | india-compliance-specialist -> payroll-engine-engineer -> qa-engineer (golden set) -> human legal review -> release |
| New country | localisation-architect -> commercial-strategist (viability) -> integration-engineer or payroll-engine-engineer -> qa-engineer |
| New integration | integration-engineer -> security-architect (`/threat-model`, SSRF and secrets) -> qa-engineer (contract tests) |
| AI feature | ai-intelligence-architect -> ai-security-engineer (threat model) -> backend-engineer -> qa-engineer (evals) -> ai-security-engineer (`/ai-red-team`) -> security-privacy-officer (AI risk) |
| Security finding | vulnerability-manager (triage) -> appsec-engineer or cloud-security-engineer (fix with test) -> offensive-security-tester (retest) -> vulnerability-manager (close) |
| Enterprise customer request | implementation-lead -> /feature-intake -> product-strategist |
| Every code change | build agent -> code-reviewer -> qa-engineer |
| Mobile feature | ux-designer -> mobile-engineer -> security-privacy-officer (device data) -> qa-engineer |
| Regulatory change | regulatory-monitor -> india-compliance-specialist -> payroll-engine-engineer -> qa-engineer -> help-content-writer |
| New deal | marketing-strategist (lead) -> presales-engineer -> commercial-strategist -> legal-contracts-advisor -> implementation-lead |
| Customer go-live | implementation-lead -> payroll-operations-specialist (parallel runs) -> customer-support-specialist |
| Support incident | customer-support-specialist -> build agent or payroll-operations-specialist -> code-reviewer -> help-content-writer |
| Month close | finance-controller -> delivery-manager |
| Infrastructure change | aws-cloud-architect (design) -> infrastructure-engineer -> security-privacy-officer -> code-reviewer -> CI plan -> founder approves apply |
| Database migration | backend-engineer -> database-reliability-engineer (lock and rollback review) -> code-reviewer -> qa-engineer |
| Production incident | devops-sre (incident lead) -> customer-support-specialist (customer updates) -> security-privacy-officer if data involved -> post-incident review |
| Certification readiness | grc-compliance-manager -> security-privacy-officer -> outside auditor |
| First hire | people-operations-manager -> finance-controller -> legal-contracts-advisor -> corporate-compliance-officer |
