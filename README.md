# HCM_Intelligence

A global Human Capital Management and Workforce Operations SaaS, with India as the first implementation market.

- Project constitution and rules: [CLAUDE.md](CLAUDE.md)
- Governing documents: [docs/](docs/README.md)
- Research: [reports/](reports/)
- Agent team: [.claude/agents/](.claude/agents/) and [operating model](docs/operating-model/agent-team.md)
- CI/CD and environments: [docs/18-devops-deployment.md](docs/18-devops-deployment.md) and [.github/workflows/](.github/workflows/)

## Local development

```
cd backend
uv sync
uv run pytest -m "not integration"
```

Integration tests need PostgreSQL: `docker compose up -d db`, then `uv run pytest`.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Every change goes through a pull request and the CI gates; `main` is protected.
