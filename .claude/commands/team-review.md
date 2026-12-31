---
description: Run a multi-agent review of a document or change before a gate
argument-hint: <path or description of what to review>
---

Review: $ARGUMENTS

Run these agents in parallel, each read-only, each returning findings ranked by severity with file and line references:
- `security-privacy-officer`: isolation, authz, PII, regulatory obligations.
- `domain-architect`: model integrity, effective dating, events.
- `qa-engineer`: testability, missing tests, traceability.
- `product-strategist`: scope and acceptance criteria fit.
Add `india-compliance-specialist` if statutory logic is involved, and `ai-intelligence-architect` if AI is involved.

Then merge the findings, remove duplicates, and give a gate verdict: Pass | Pass with conditions | Block.
