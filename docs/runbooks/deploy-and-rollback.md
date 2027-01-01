# Deploy and rollback

## Normal release
1. Merge to `main`; the Deploy workflow builds the image once, migrates and deploys staging, then smoke-tests `/readyz`.
2. Check staging. Confirm no customer payroll window is open.
3. Tag the commit: `git tag v1.2.3 && git push origin v1.2.3`.
4. Approve the `production` environment in GitHub Actions. The same image digest is deployed; a GitHub release records it.

## Rollback
- Failed rollout: the ECS deployment circuit breaker returns to the previous task definition automatically; the workflow fails and says so.
- Bad release that passed health checks: re-run the Deploy workflow for the previous release tag (Actions, Deploy, run on tag), or push a new tag on the previous good commit. Migrations are expand and contract, so the previous image works with the newer schema.
- Never roll back a migration that dropped data; restore instead ([restore-database.md](restore-database.md)).

## Checks after any production change
- `/readyz` returns `{"status":"UP"}`; ALB 5xx alarm quiet; no messages in the jobs dead-letter queue.
