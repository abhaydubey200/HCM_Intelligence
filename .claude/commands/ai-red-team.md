---
description: Red-team an AI copilot or agent before release
argument-hint: <copilot, agent or AI feature>
---

AI red team for: $ARGUMENTS

1. `ai-security-engineer`: load or create the case suite in `docs/security/ai-red-team/<feature>.md` covering direct and indirect prompt injection (through resumes, emails, documents, records), cross-tenant retrieval, permission bypass through tools, data exfiltration through links or images, policy jailbreaks (AI deciding pay, termination or hiring), excessive cost.
2. Run the cases against a local or staging build with synthetic tenants only; record pass or fail with evidence.
3. `ai-intelligence-architect` proposes fixes for each failure; `appsec-engineer` reviews code fixes.
4. Any High failure blocks the release. `security-privacy-officer` signs off the remaining risk.
