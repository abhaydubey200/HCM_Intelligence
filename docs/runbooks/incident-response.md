# Incident response

| Severity | Meaning | Response |
|---|---|---|
| SEV1 | Customer payroll or statutory deadline at risk, data exposure suspected, or production down | Start now, any hour; customer update within 1 hour, then every 2 hours |
| SEV2 | Major feature down for many users, workaround exists | Same working day; updates every 4 hours |
| SEV3 | Degraded or single customer | Next working day |

## Steps
1. Open `docs/incidents/<date>-<slug>.md` and start a timeline (UTC).
2. Stabilise first: roll back to the last good digest if a change is suspected ([deploy-and-rollback.md](deploy-and-rollback.md)).
3. Personal data involved or suspected: stop, involve `security-privacy-officer`, preserve evidence (CloudTrail, logs), and check DPDP and CERT-In reporting duties and timelines from primary sources.
4. Customer updates: drafted by `customer-support-specialist`, sent by the founder.
5. Close with a blameless review: timeline, root cause, contributing factors, actions with owners and dates.
