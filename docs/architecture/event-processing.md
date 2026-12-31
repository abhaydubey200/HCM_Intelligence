Document: Event processing
Version: 0.1
Status: Draft
Owner: platform-architect
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Event processing

## Progression
1. Now: transactional outbox table written in the same transaction as the domain change, relayed to SQS, processed by idempotent workers with retries and a dead-letter queue.
2. Temporal: durable, long-running workflows (payroll runs, approvals with timers and human signals).
3. Kafka: only by ADR for replay, high throughput or many independent consumers.

## Requirements
Idempotency keys, retry policy, dead-letter handling, visible failures, correlation ID, tenant context in every message (verified on receipt), versioned event schemas, safe replay, monitoring. Never assume exactly-once.

## Current state
SQS queue and DLQ exist in Terraform. No outbox, relay or workers in code.
