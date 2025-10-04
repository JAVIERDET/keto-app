# services/

Domain-oriented modules packaged as independent Python packages **inside** the monorepo.
Each domain has its own routers, models, and migrations so later it can be split into a standalone service with minimal changes.

- **users/** — PII, profiles, consents, auth adapters.
- **metrics/** — Time-series health metrics (Timescale hypertables).
- **nutrition/** — Foods, barcode search, meal logs.
- **reports/** — Aggregations/materialized views built on domain data.
