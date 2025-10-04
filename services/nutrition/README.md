# services/nutrition

Nutrition features: foods database, barcode search, meal logs.

**Responsibilities**
- Provide search endpoints and meal logging APIs.
- Optionally cache external datasets (e.g., Open Food Facts) locally.
- Emit domain events (future) for analytics and reports.

**Split later**
Becomes an independent service with its own migrations and storage.
