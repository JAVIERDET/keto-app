# apps/api

FastAPI backend that composes domain packages from `services/` and exposes a stable REST API.

**Responsibilities**
- Mount per-domain routers under `/v1` (e.g., `/v1/users`, `/v1/metrics`).
- Enforce cross-cutting concerns (CORS, auth middleware, rate-limits later).
- Host generated request/response models from `packages/contracts` (via codegen).

**Structure**
- `app/` — Application wiring (FastAPI app, middleware, config).
- `alembic/` — Database migrations (multi-head ready per domain).
- `pyproject.toml` — Python dependencies and toolchain configuration.
