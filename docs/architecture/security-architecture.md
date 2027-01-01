Document: Security architecture
Version: 0.1
Status: Draft
Owner: security-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Security architecture

Baseline: OWASP ASVS 5.0.0 for verification (adopted by owner instruction; map controls when features land). Programme: [docs/security/README.md](../security/README.md). Threat model: [tenant isolation](../security/threat-models/tenant-isolation-access-foundation.md).

## Current controls
- Least-privilege database role for the API; owner credentials only in the migrate task; app password hashed client-side.
- Security headers and safe request IDs on every response.
- JSON logs without request bodies; PgJDBC server error detail disabled.
- CI: CodeQL (Java, Python, Actions), dependency review, gitleaks, pip-audit, npm audit, grype image scan, checkov, secret scanning with push protection.
- AWS: org guardrail SCPs, KMS everywhere, private subnets, WAF, OIDC with no stored keys.

## Not built
Authentication (OIDC, SAML, SCIM, MFA through an established IdP, never a custom protocol), RBAC and ABAC, field-level security, audit store, rate limiting, CSRF handling for browser sessions, SSRF egress controls, detective AWS services. Open findings: [findings.md](../security/findings.md).
