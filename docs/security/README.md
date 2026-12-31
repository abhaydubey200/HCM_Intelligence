Document: Security team and programme
Version: 0.1
Status: Draft
Owner: security-privacy-officer
Approvers: Founder
Last updated: 2026-12-31

# Security team and programme

## 1. Team

`security-privacy-officer` leads the security team (CISO and data protection role). Ten specialists report to it. The founder is the only human and accepts risk; an external penetration tester, a lawyer and later certification auditors cover what agents cannot.

| Agent | Area |
|---|---|
| security-privacy-officer | Lead: policy, privacy law, risk acceptance, release blocks |
| security-architect | Threat models, security design review, secure defaults |
| appsec-engineer | Secure code review, scanner triage, security tests |
| identity-access-engineer | Authentication, SSO, MFA, RBAC and ABAC, field-level access, staff access |
| data-protection-engineer | Classification, encryption, masking, retention, deletion, residency |
| cloud-security-engineer | AWS security services, IAM, SCPs, KMS, network, logging |
| supply-chain-security-engineer | Actions, dependencies, SBOM, provenance, images |
| ai-security-engineer | Prompt injection, retrieval permissions, agent tools, AI red team |
| detection-response-engineer | Logging standard, detections, security incidents, breach reporting |
| vulnerability-manager | Findings register, SLAs, exceptions, metrics |
| offensive-security-tester | Internal attack testing on local and staging, external pentest pack |

Related: `grc-compliance-manager` (ISO 27001, SOC 2 evidence), `code-reviewer` (merge gate), `devops-sre` (operations), `legal-contracts-advisor` (security terms in contracts).

## 2. Where security sits in delivery

| Stage | Security activity | Agent | Command |
|---|---|---|---|
| Design | Threat model, residual risk accepted | security-architect, specialists | `/threat-model` |
| Build | Secure coding checklist, security tests | appsec-engineer | `docs/security/secure-sdlc.md` |
| Pull request | Automated scans (CodeQL, dependency review, gitleaks, pip-audit, npm audit, grype, checkov), security review if sensitive | appsec-engineer, specialists | `/sec-review` |
| AI release | Red team cases pass | ai-security-engineer | `/ai-red-team` |
| Before real personal data | Internal attack testing, then external penetration test | offensive-security-tester | `/pentest-prep` |
| Operate | Findings triage, posture review, detections, incidents | vulnerability-manager, cloud-security-engineer, detection-response-engineer | `/vuln-triage`, `/security-posture`, `/incident` |

## 3. Cadence

| Cadence | Activity | Command |
|---|---|---|
| Every sensitive pull request | Security review | `/sec-review` |
| Weekly | Triage new findings | `/vuln-triage all` |
| Monthly | Posture review and report in `posture/` | `/security-posture` |
| Quarterly | Tabletop exercise, checkov skip review, access review | `/quarterly-grc` |
| Each AI release | Red team | `/ai-red-team` |
| Yearly and after major change | External penetration test | `/pentest-prep external` |

## 4. Decision rights

- Any security agent can raise a block with a severity; `security-privacy-officer` confirms it.
- Critical and High findings block release unless the founder accepts the risk in writing in the exceptions table.
- No security or certification claim in sales or marketing until evidence exists and `security-privacy-officer` signs it off (constitution rule 10).

## 5. Folders

`threat-models/`, `detection/`, `pentest/`, `posture/`, `ai-red-team/`, `findings.md`, `vulnerability-management.md`, `secure-sdlc.md`.
