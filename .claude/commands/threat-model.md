---
description: Threat-model a module, integration or AI feature with STRIDE
argument-hint: <module, integration or feature>
---

Threat model for: $ARGUMENTS

1. `security-architect`: copy `docs/security/threat-models/TEMPLATE.md` to `docs/security/threat-models/<slug>.md`. Draw the data flow and trust boundaries, then list threats by STRIDE per element with likelihood, impact, control, owner and the test that proves the control.
2. In parallel, for the parts they own: `identity-access-engineer` (authentication, authorisation, segregation of duties), `data-protection-engineer` (classification, encryption, retention), `cloud-security-engineer` (AWS exposure), `ai-security-engineer` if any model, retrieval or agent is involved.
3. `security-architect` merges the results, rates residual risk and lists the tests that `appsec-engineer` and `offensive-security-tester` must add.
4. `security-privacy-officer` accepts or rejects the residual risk. Any open High blocks the design gate.
