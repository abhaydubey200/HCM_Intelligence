Document: Detection catalogue
Version: 0.1
Status: Draft
Owner: detection-response-engineer
Approvers: Founder
Last updated: 2026-12-31

# Detection catalogue

Each detection needs a data source that exists before it is marked live. Status: Planned, Live, Tuned.

| ID | Detection | Source | Severity | Playbook | Status |
|---|---|---|---|---|---|
| D1 | GuardDuty finding, high severity | GuardDuty | SEV1 | Contain affected resource, preserve evidence | Planned |
| D2 | Root or break-glass role used | CloudTrail | SEV1 | Confirm with founder; rotate if not expected | Planned |
| D3 | Security service disabled or CloudTrail stopped | CloudTrail, Config | SEV1 | Re-enable; investigate actor | Planned |
| D4 | Brute force or credential stuffing on login | Application audit, WAF | SEV2 | Block source, force resets for targeted accounts | Planned |
| D5 | Bulk export or unusual volume of record access by one user | Application audit | SEV2 | Suspend session, confirm with tenant admin | Planned |
| D6 | Repeated cross-tenant access denials | Application audit, RLS errors | SEV1 | Treat as attack or defect; investigate immediately | Planned |
| D7 | Bank detail change followed by payroll release within cooling period | Application audit | SEV1 | Hold payment file; verify with employee out of band | Planned |
| D8 | WAF rate-limit spike | WAF logs | SEV3 | Review sources; tighten rules | Planned |
| D9 | Leaked secret detected | Secret scanning, gitleaks | SEV1 | Rotate first, then investigate use | Live (scanning on) |

## Playbook format
Trigger, first 15 minutes (contain), evidence to preserve, investigation steps, recovery, communication, reporting duties check.
