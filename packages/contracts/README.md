# packages/contracts

Source of truth for public API contracts (OpenAPI today; AsyncAPI later for events).

**Responsibilities**
- Define request/response schemas and endpoints consumed by mobile and server.
- Enable **code generation** of typed clients (TS) and models/clients (Python).

**Workflow**
1. Edit specs under `openapi/`.
2. Run `make codegen` to generate clients into:
   - `apps/mobile/src/api/`
   - `apps/api/app/contracts_py/`
3. Commit both the spec and generated outputs (or publish as packages later).
