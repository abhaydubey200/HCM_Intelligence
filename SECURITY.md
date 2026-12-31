# Security policy

## Reporting a vulnerability

Do not open a public issue. Use GitHub private vulnerability reporting on this repository (Security tab, "Report a vulnerability").
We aim to acknowledge reports within 3 working days.

## Scope

The application code, infrastructure definitions and CI/CD workflows in this repository.

## Practices

- Secret scanning (gitleaks) and dependency audits run on every pull request.
- CodeQL static analysis runs on pull requests and weekly.
- Container images are built in CI with SBOM and signed build provenance.
- Production deploys need manual approval in the `production` environment.
