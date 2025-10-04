# apps/

Holds executable applications for the project.

- **mobile/** — The React Native app (TypeScript). Consumes generated API clients from `packages/contracts`.
- **api/** — The FastAPI backend running as a single service (for now). It composes domain packages from `services/` and exposes versioned REST endpoints under `/v1`.
