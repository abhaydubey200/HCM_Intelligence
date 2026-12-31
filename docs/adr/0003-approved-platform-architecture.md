# ADR-0003: Approved platform architecture and technology stack (2027 to 2035)

Status: Accepted by the founder on 2026-12-31 (decision to move the core backend to Java)
Date: 2026-12-31
Deciders: Founder; platform-architect, domain-architect, security-architect
Supersedes: the "Backend" row of the CLAUDE.md architecture baseline (Python + FastAPI) and the application stack in ADR-0001. AWS decisions in ADR-0001 and CI/CD decisions in ADR-0002 stand.

## 1. Decision
Modular core, multi-tenant SaaS, cell-based deployment, selective microservices, and an AI intelligence layer.

| Area | Decision | Version baseline (verified 2026-12-31) |
|---|---|---|
| Core backend (system of record) | Java, Spring Boot, Spring Modulith modular monolith, Maven | Java 25 LTS (Temurin 25.0.5), Spring Boot 4.2.1, Spring Modulith 2.2.0 |
| Persistence | Spring Data JDBC or JPA, chosen per module; Flyway migrations | Flyway as managed by the Spring Boot BOM |
| Database | PostgreSQL with RLS, one shared cluster per cell | PostgreSQL 18 (RDS 18.7 available) |
| AI and ML | Python FastAPI service, never a second HR business engine | Python 3.12 |
| Frontend | React and TypeScript (strict) | Vite today; Next.js 16 only through its own ADR |
| Async | Transactional outbox to SQS; Temporal for durable workflows; Kafka only by ADR | |
| Cache, analytics, search | Valkey, ClickHouse, OpenSearch: each only when a measured need is recorded in an ADR | |
| Observability | OpenTelemetry, Prometheus, Grafana (CloudWatch until then) | |
| Cloud and delivery | AWS (ADR-0001), GitHub Actions with OIDC (ADR-0002), Terraform, managed containers (ECS Fargate); Kubernetes only by ADR | |

## 2. Business reason
Enterprise HCM buyers expect a long-lived, strongly typed, well-supported core for payroll and HR records, and the platform must run for many years with strict module boundaries. Owner decision recorded in the session of 2026-12-31.

## 3. Engineering justification
- Spring Modulith verifies module boundaries and cycles in the build, which the architecture rules require.
- Static typing, `BigDecimal` and a mature transaction model suit deterministic payroll.
- The switch is cheapest now: the previous Python backend held only health probes, a tenant session helper, one migration and tests; no business modules existed.

## 4. Alternatives considered
- Keep Python and FastAPI for the core: one language for a solo founder, but boundary enforcement would rely on import-linter and the owner chose Java.
- Kotlin on Spring: not chosen, to keep one JVM language.

## 5. Performance implications
JVM start-up is slower than Python; acceptable for long-running ECS tasks. Container memory set with `MaxRAMPercentage`. Virtual threads are available on Java 25 if measurements justify them.

## 6. Security implications
- The API connects as `hcm_app` (no BYPASSRLS, owns nothing); only the migrate task holds owner credentials (fixes SEC-2026-001, TI-01).
- `hcm_app` login set with client-side SCRAM hashing (PgJDBC `alterUserPassword`), so the password never reaches server logs.
- PgJDBC `logServerErrorDetail=false` keeps row values out of exception messages.
- CodeQL now scans Java.

## 7. Operational implications
Two runtimes (JVM, Python) and two dependency ecosystems (Maven, uv). Dependabot covers both.

## 8. Cost implications
Slightly larger task memory for the JVM; no new paid services.

## 9. Migration plan
Done in one change because no business functionality existed: Python code moved to `intelligence/` as the AI service skeleton; the Alembic baseline became Flyway `V1__baseline.sql` with identical content; CI, the container image, the deploy script and Terraform were updated.

## 10. Rollback plan
Revert the merge commit. Nothing is deployed and no data exists, so no data migration is needed.
