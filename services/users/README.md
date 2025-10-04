# services/users

User-facing domain for identities, profiles, and consents (PII).

**Responsibilities**
- Expose routers for `/v1/users/*` endpoints.
- Own persistence for PII (`pii` schema) and related migrations.
- Provide use-cases (commands/queries) for user data access.

**Split later**
This package can become its own service by lifting its router and repo into a separate repo and wiring it behind an API gateway.
