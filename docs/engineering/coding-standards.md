Document: Coding standards
Version: 0.1
Status: Draft
Owner: code-reviewer
Approvers: Founder
Last updated: 2026-12-31
Traces to: ADR-0003, CLAUDE.md section 2

# Coding standards

## Java (core)
Java 25, Spring Boot 4.2. Constructor injection; package-private by default; records for value objects and DTOs; `BigDecimal` for money with explicit scale and rounding from the country pack; `java.time` with `Instant` or `OffsetDateTime` for timestamps and `LocalDate` for HR dates; no `float` or `double` in production code; no business logic in controllers; checked inputs with Bean Validation; no personal data in logs or exception messages.

## Python (AI service only)
Python 3.12, FastAPI, ruff, mypy strict, pytest. No HR business rules.

## TypeScript (frontend)
Strict mode, feature folders, typed API client, no security decisions in the browser.

## All code
Small pull requests with Conventional Commit titles; no secrets; no `UNVERIFIED` values in shipped code; British spelling in user-facing text.
