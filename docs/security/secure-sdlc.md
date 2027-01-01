Document: Secure development checklist
Version: 0.1
Status: Draft
Owner: appsec-engineer
Approvers: Founder
Last updated: 2026-12-31

# Secure development checklist

Used by build agents while coding and by `appsec-engineer` in `/sec-review`. Standards referenced: OWASP ASVS and OWASP Top 10 (current releases; record the version used in each review).

## Every change
- [ ] No secrets, tokens or personal data in code, tests, fixtures, logs or commit messages.
- [ ] New dependencies are justified in the pull request and installed from lock files.

## API and backend
- [ ] Every endpoint has an explicit authorisation check; default deny.
- [ ] Tenant comes from the authenticated context only, and queries run through the tenant session (RLS). New tenant table has an isolation test.
- [ ] Object access checks the caller's scope (legal entity, department, reporting line), not only the role (IDOR).
- [ ] Input validated with Bean Validation on request DTOs; entities never bound from requests (no mass assignment).
- [ ] SQL through Spring Data or `JdbcTemplate` with bound parameters only; no string-built SQL.
- [ ] Exports neutralise spreadsheet formulas (cells starting with =, +, -, @).
- [ ] Outbound calls to tenant-supplied URLs go through the connector egress allow-list (SSRF).
- [ ] Uploads: type and size limits, malware scan, private storage, short-lived signed URLs.
- [ ] Sensitive actions (bank details, payroll approval, bulk export, role change) need re-authentication or approval and emit audit events.
- [ ] Errors do not leak stack traces or internal identifiers.
- [ ] Rate limits on authentication, export and AI endpoints.

## Frontend
- [ ] No `dangerouslySetInnerHTML` without a sanitiser; no secrets in the bundle.
- [ ] Restricted fields masked by default.

## Data
- [ ] New columns classified; Restricted columns encrypted at application level when the mechanism exists.
- [ ] Retention and deletion defined for new data categories.

## Infrastructure and pipeline
- [ ] Terraform changes pass checkov; any skip has a reason.
- [ ] Workflow permissions minimal; Actions pinned to SHAs.

## AI
- [ ] Retrieved content treated as untrusted; tools enforce the caller's permissions; state changes are human-approved proposals.
