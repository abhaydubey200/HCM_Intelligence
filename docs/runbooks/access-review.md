# Access review (quarterly)

1. AWS IAM Identity Center: list users and permission sets per account; remove anyone who no longer needs access; confirm MFA for all.
2. AWS: confirm no IAM users or access keys exist (the SCP blocks new ones); review `hcm-github-*` role trust policies still name only this repository.
3. GitHub: collaborators, deploy keys, Actions secrets, environment reviewers, installed apps.
4. SaaS tools (email, support desk, analytics, payment gateway): users and API keys.
5. Save the evidence (exports or screenshots) to `grc/evidence/<quarter>/access-review/` and note findings in the quarterly GRC review.
