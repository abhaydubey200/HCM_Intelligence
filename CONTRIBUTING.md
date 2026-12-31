# Contributing

1. Classify the request first (`/feature-intake`) and reference its requirement ID in the branch and PR.
2. Branch from `main`: `feat/REQ-123-short-name`, `fix/REQ-123-short-name`, `docs/...`, `chore/...`.
3. Use Conventional Commits for commit messages and PR titles (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`, `ci:`).
4. Run `/review-code` before opening the PR. Fill in the PR template checklist honestly.
5. All CI checks must pass. `main` accepts squash merges from PRs only; no direct pushes, no force pushes.
6. Statutory logic needs compliance sign-off with a cited source (`/compliance-check`). Nothing marked `UNVERIFIED` ships.
7. Never commit secrets, `.env` files or customer personal data. Use synthetic data in tests and fixtures.
