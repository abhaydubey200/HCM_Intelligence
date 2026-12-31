# Secret rotation

| Secret | Where | Rotation |
|---|---|---|
| RDS master password | Secrets Manager (managed by RDS) | Enable automatic rotation in RDS; rotate immediately if exposed |
| Application DB login (`hcm_app`) | Secrets Manager or IAM database authentication | 90 days, or switch to IAM auth (no stored password) |
| Third-party API keys (email, SMS, payment) | Secrets Manager | 90 days or per provider policy |
| GitHub to AWS | none (OIDC) | Nothing to rotate; review trust policies quarterly |

## If a secret is exposed
1. Rotate it first, then investigate.
2. Search history with gitleaks; if it reached Git, treat it as public even after removal.
3. Review CloudTrail for use of the exposed credential; follow [incident-response.md](incident-response.md).
