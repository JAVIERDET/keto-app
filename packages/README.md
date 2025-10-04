# packages/

Reusable, framework-agnostic libraries and assets shared by multiple apps/services.

- **contracts/** — Source of truth for API shapes (OpenAPI). Codegen produces typed clients for mobile and Python models for the API.
- **ui/** — (Optional) Shared React Native UI components & design tokens.
- **ts-utils/** — Small TypeScript utilities (no React Native or Node-specific globals).
- **py-lib/** — Small Python helpers/types (no DB, no HTTP, no FastAPI). Keep it pure to avoid tight coupling.
