Document: API standards
Version: 0.1
Status: Draft
Owner: integration-engineer, backend-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# API standards

## Rules
REST, versioned under `/api/v1`; OpenAPI as the contract; request and response DTOs (never entities); Bean Validation; authentication and authorisation on every endpoint; tenant from the verified identity; idempotency keys on retriable writes; standard error body (RFC 9457 problem details, UNVERIFIED that Spring Boot 4.2 defaults match our shape); cursor pagination, filtering and sorting; request ID in `X-Request-ID`; no stack traces or personal data in errors; backward-compatible changes; typed frontend clients generated from OpenAPI.

## Current state
Only probes exist. No OpenAPI generation yet (library choice to be verified for Spring Boot 4.2 before adding). Errors: `server.error.include-stacktrace=never`, `include-message=never`.
