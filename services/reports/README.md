# services/reports

Aggregations and summaries across domains (read models).

**Responsibilities**
- Materialized views and precomputed aggregates for charts/dashboards.
- Expose `/v1/reports/*` endpoints returning summarized data.
- Prefer reading from domain facts; avoid joining PII unless necessary.

**Split later**
Moves to a read-optimized service consuming domain events or read replicas.
