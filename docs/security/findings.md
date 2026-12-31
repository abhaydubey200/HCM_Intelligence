Document: Security findings register
Version: 0.2
Status: Draft
Owner: vulnerability-manager
Approvers: Founder
Last updated: 2026-12-31

# Security findings register

IDs and status only. Detail for open findings lives in private GitHub security advisories.

| ID | Severity | Source | Area | Owner | Found | Due | Status |
|---|---|---|---|---|---|---|---|
| SEC-2026-001 | High | Threat model TI-01 | Database role separation for application tasks | infrastructure-engineer | 2026-12-31 | 2027-01-14 | Fixed in code (ADR-0003 change); verify on first deploy |
| SEC-2026-002 | High | Threat model TI-08 | Migration task role, credentials and container hardening | infrastructure-engineer | 2026-12-31 | 2027-01-14 | Open |
| SEC-2026-003 | High | Threat model TI-45 | Transport security defaults (edge listener, database TLS verification) | infrastructure-engineer | 2026-12-31 | 2027-01-14 | Open |
| SEC-2026-004 | Medium | Threat model TI-37 | Application log content and request ID handling | backend-engineer | 2026-12-31 | 2027-03-01 | In progress: safe request IDs and PgJDBC error detail off; log review pending |
| SEC-2026-005 | Medium | Threat model TI-38 | Database and WAF logging parameters | database-reliability-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-006 | Medium | Threat model TI-39 | Log retention and access logging below CERT-In minimum | infrastructure-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-007 | Medium | Threat model TI-49 | GitHub deployment environments and branch policies | infrastructure-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-008 | Medium | Threat model TI-52 | Terraform plan role state permissions | infrastructure-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-009 | Medium | Threat model TI-50 | Deploy role scope (task definitions, pass role) | infrastructure-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-010 | Medium | Threat model TI-53 | Organisation SCP exemption design | cloud-security-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-011 | Medium | Threat model TI-51 | Release integrity (tag protection, attestation verification, image pinning) | supply-chain-security-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-012 | Medium | Threat model TI-55 | Personal data in public workflow output | infrastructure-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-013 | Medium | Threat model TI-46 | Readiness probe database connection handling | backend-engineer | 2026-12-31 | 2027-03-01 | Closed: readiness now uses the pooled DataSource health check |
| SEC-2026-014 | Medium | Threat model TI-33, TI-31 | Shared task role scope for object storage and queues | cloud-security-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-015 | Medium | Threat model TI-47 | Task network egress scope | cloud-security-engineer | 2026-12-31 | 2027-03-01 | Open |
| SEC-2026-016 | Low | Threat model TI-58 | Static analysis skips without review dates | cloud-security-engineer | 2026-12-31 | 2027-06-29 | Open |

Notes (security-privacy-officer, 2026-12-31):
- All sixteen are latent: nothing is deployed in AWS and no tenant-owned table or personal data exists. Severity follows `vulnerability-management.md` section 1 on today's exposure. SEC-2026-001 becomes Critical if it is still open when a tenant-owned table runs in a deployed environment.
- SLA due dates do not relax the gates. Each finding also blocks the gate named for its threat in `threat-models/tenant-isolation-access-foundation.md`, whichever comes first.
- Design-level gaps with no existing code (for example authentication, audit store, deletion) are tracked in the threat model, not here.
