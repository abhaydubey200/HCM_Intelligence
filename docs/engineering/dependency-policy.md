Document: Dependency policy
Version: 0.1
Status: Draft
Owner: supply-chain-security-engineer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Dependency policy

1. Before adding or upgrading a major dependency: official documentation, security support, compatibility with the stack, production stability, integrations; record the reason in the pull request, and an ADR for significant upgrades.
2. Prefer LTS and supported stable releases; never beta, alpha, milestone, snapshot or experimental in production.
3. Versions: Spring Boot BOM manages Spring and most Java libraries; explicit versions only where the BOM does not; `uv.lock` and `package-lock.json` committed; installs from lock files only.
4. GitHub Actions pinned to commit SHAs; base images pinned (digest pinning planned, SEC-2026-011).
5. Dependabot weekly for Maven, uv, npm, Docker and Actions; Python minor and major runtime bumps ignored (deliberate decision).
6. One library per job: one ORM approach per module, one HTTP client, one logging facade.
