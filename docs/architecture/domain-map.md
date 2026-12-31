Document: Domain map
Version: 0.1
Status: Draft
Owner: domain-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Domain map

## Control plane
Tenant registration and provisioning, organisation configuration, subscriptions, billing and entitlements, plans, tenant placement and cell registry, regional configuration, identity provider configuration, feature management, platform administration, usage metering, platform monitoring. Must not read tenant business data except through audited, authorised paths.

## Tenant data plane (Spring Modulith modules, planned)
| Module | Owns | Depends on (published API or events only) |
|---|---|---|
| corehr | Person, Worker, Work Relationship, Employment, Assignment | organisation |
| organisation | Legal Entity, Work Location, Department, Position | |
| workforce, attendance, leave, shift | Time and absence records | corehr, organisation |
| payroll | Pay runs, results, payslips (immutable) | corehr, compensation, attendance, leave |
| compensation | Salary structures, effective-dated pay | corehr |
| recruitment, onboarding | Requisitions, candidates, onboarding tasks | organisation, corehr |
| performance, learning, talent | Reviews, goals, courses | corehr |
| expenses | Claims | corehr |
| compliance | Statutory reports, registers (country packs) | payroll, corehr |
| integrations | Connectors, webhooks | published APIs only |
| documents | Files and metadata | |
| workflow | Approvals | |
| audit | Audit trail | all (events) |

## Current state
Implemented modules: `tenant` (tenancy), `database` (migrations and role credentials), `observability`. No business modules yet.
