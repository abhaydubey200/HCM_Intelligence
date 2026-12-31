# HCM_Intelligence

A global Human Capital Management and Workforce Operations SaaS, with India as the first implementation market.

- Project constitution and rules: [CLAUDE.md](CLAUDE.md)
- Governing documents: [docs/](docs/README.md)
- Research: [reports/](reports/)
- Agent team: [.claude/agents/](.claude/agents/) and [operating model](docs/operating-model/agent-team.md)
- CI/CD and environments: [docs/18-devops-deployment.md](docs/18-devops-deployment.md) and [.github/workflows/](.github/workflows/)

## Local development

| Part | Folder | Stack | Check locally |
|---|---|---|---|
| Core platform (system of record) | `backend/` | Java 25, Spring Boot 4.2, Spring Modulith, Flyway, PostgreSQL 18 | `./mvnw verify` (integration tests need Docker) |
| AI service | `intelligence/` | Python 3.12, FastAPI | `uv sync`, then `uv run pytest` |
| Web app | `frontend/` | React, TypeScript, Vite | `npm ci`, then `npm test` |

Run everything: `docker compose up -d` (PostgreSQL 18, a one-off migrate run, then the API on port 8000).

Architecture: [docs/architecture/system-overview.md](docs/architecture/system-overview.md). Decision: [ADR-0003](docs/adr/0003-approved-platform-architecture.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Every change goes through a pull request and the CI gates; `main` is protected.
