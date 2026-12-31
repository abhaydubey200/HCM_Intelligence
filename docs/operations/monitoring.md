Document: Monitoring
Version: 0.1
Status: Draft
Owner: devops-sre
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Monitoring

## Current state
JSON logs (ECS format) to CloudWatch with request IDs; ALB 5xx, unhealthy targets and DLQ alarms to SNS email; Actuator health probes. No metrics endpoint, tracing or dashboards yet.

## Target
OpenTelemetry instrumentation in the core and AI service; Prometheus metrics (latency, throughput, errors, pool usage, queue depth, worker throughput, per-tenant usage with bounded cardinality); Grafana dashboards; security alerts from the detection catalogue ([docs/security/detection](../security/detection/README.md)). No personal data in labels or trace attributes.
