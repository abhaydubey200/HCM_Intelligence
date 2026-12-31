---
description: Security review of the current change or a named area before merge
argument-hint: [branch, PR number or path]
---

Security review of: $ARGUMENTS (default: the current branch against main)

1. `appsec-engineer`: review the diff against `docs/security/secure-sdlc.md` (authorisation, tenant scoping, injection, SSRF, uploads, exports, secrets, personal data in logs). Every real finding gets a failing test and fix guidance.
2. Add specialists only where the diff touches their area: `identity-access-engineer` (auth, roles, sessions, tokens), `data-protection-engineer` (restricted fields, retention, encryption), `cloud-security-engineer` (Terraform, IAM, network), `supply-chain-security-engineer` (workflows, Dockerfiles, dependencies), `ai-security-engineer` (prompts, retrieval, tools).
3. Report findings by severity (Critical, High, Medium, Low) with file and line. Critical or High blocks the merge; record anything accepted in `docs/security/vulnerability-management.md` exceptions with the founder's approval.
4. Do not put exploit detail for unfixed issues in public pull request comments; use a private security advisory.
