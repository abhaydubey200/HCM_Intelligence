Document: Scalability strategy
Version: 0.1
Status: Draft
Owner: platform-architect, devops-sre
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Scalability strategy

Capacity is planned from workload models, not record counts: registered employees, daily active users, peak concurrency (attendance opening, payroll days), throughput and data growth.

## Approach
Stateless API tasks scaled horizontally; bounded pools and queues; asynchronous bulk work (imports, payslips, notifications); keyset pagination; analytical queries off the transactional database; caching only with invalidation rules; per-tenant limits; more cells before more complexity.

## Current state
ECS service autoscaling on CPU in Terraform. No load tests yet. k6 scenarios with realistic tenant, attendance and payroll distributions are required before the first payroll customer. No performance claims are made until measured.
