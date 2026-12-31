---
description: Design, implement and plan an AWS infrastructure change
argument-hint: <what to change and why>
---

Change AWS infrastructure: $ARGUMENTS

1. `aws-cloud-architect`: design the change, alternatives, security impact, monthly cost at staging and production; write or update an ADR if a decision changes.
2. `infrastructure-engineer`: implement in `infra/terraform/`, run `terraform fmt` and `terraform validate` where available, and describe the expected plan (adds, changes, destroys).
3. `security-privacy-officer`: review IAM, KMS, network exposure and data location.
4. `code-reviewer`: review.

Then open a PR; CI produces the real plan. The founder approves the apply in the GitHub environment. Never apply from a laptop to production.
