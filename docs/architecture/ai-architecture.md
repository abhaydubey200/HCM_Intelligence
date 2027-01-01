Document: AI architecture
Version: 0.1
Status: Draft
Owner: ai-intelligence-architect, ai-security-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# AI architecture

```
Frontend -> Core API (authentication, authorisation, tenant) -> AI orchestration -> Python AI service -> governed semantic layer -> authorised tenant data
```

## Rules
Every AI request carries verified tenant and user context from the core API; permissions apply before retrieval; no free SQL for models; no direct database access by the AI service; tenant-isolated RAG and embeddings; retrieval audit; no personal data in prompts or logs beyond need; cited sources; confidence and uncertainty shown; human approval for high-impact employment and all financial decisions. AI recommends and explains; it never calculates authoritative payroll or statutory values.

## Current state
`intelligence/` is a FastAPI skeleton with probes only. No model provider, retrieval or agents. Not deployed (no Terraform service yet).
