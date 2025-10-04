# .github/workflows

GitHub Actions workflows.

- **api.yml** — CI for the FastAPI backend (lint, typecheck, tests).
- **contracts.yml** — Validates contracts and runs codegen.
- **mobile.yml** — Type-checks and lints the mobile app.

When splitting into multiple repos, copy the relevant workflow file(s) into each new repo.
