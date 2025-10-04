# services/metrics

Time-series health metrics (e.g., weight, body fat %). Optimized with TimescaleDB.

**Responsibilities**
- Define hypertables and continuous aggregates for metrics.
- Expose endpoints for batch upsert and time-ranged queries.
- Keep only `user_id` references; PII remains in `services/users`.

**Split later**
Extract as a service with its own DB (managed Postgres + Timescale). API paths remain `/v1/metrics/*` behind a gateway/BFF.
