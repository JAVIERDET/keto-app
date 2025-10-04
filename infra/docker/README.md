# infra/docker

Docker Compose setup for local development.

**Services included**
- Postgres (Timescale) — main DB engine
- Redis — caching/queues
- MinIO — S3-compatible object storage
- Mailhog — email testing
- API — FastAPI service with hot reload

**Usage**
```
make dev.up
make dev.down
make dev.logs
```
