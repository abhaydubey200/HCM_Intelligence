# Security policy

## Reporting a vulnerability

Do not open a public issue. Use GitHub private vulnerability reporting on this repository (Security tab, "Report a vulnerability").
We aim to acknowledge reports within 3 working days and to fix confirmed issues within the targets in [docs/security/vulnerability-management.md](docs/security/vulnerability-management.md). Please give us time to fix an issue before disclosing it; we credit reporters who ask to be credited.

Testing rules: test only against your own local copy of this code. Do not test hosted environments, access other people's data, or run denial-of-service tests.

## Scope

The application code, infrastructure definitions and CI/CD workflows in this repository.

## Practices

- Secret scanning with push protection (GitHub and gitleaks), dependency review and dependency audits (pip-audit, npm audit) run on every pull request.
- Container images are scanned for vulnerabilities (grype) and Terraform for misconfiguration (checkov).
- CodeQL static analysis runs on pull requests and weekly.
- Container images are built in CI with SBOM and signed build provenance.
- Production deploys need manual approval in the `production` environment.

## Security programme

See [docs/security/README.md](docs/security/README.md).
