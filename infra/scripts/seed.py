import os, asyncio, uuid, datetime, asyncpg

DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/keto").replace("+asyncpg","")
SAMPLE_USER_ID = str(uuid.uuid4())

async def main():
    conn = await asyncpg.connect(DB_URL)
    try:
        await conn.execute("INSERT INTO pii.users (id, email, created_at) VALUES ($1,$2,$3) ON CONFLICT DO NOTHING",
                           SAMPLE_USER_ID, "demo@keto.local", datetime.datetime.utcnow())
        for i in range(30):
            await conn.execute(
                "INSERT INTO metrics.metric_points (user_id, metric_type, ts, value, unit, source) VALUES ($1,$2,$3,$4,$5,$6) ON CONFLICT DO NOTHING",
                SAMPLE_USER_ID, "weight", datetime.datetime.utcnow() - datetime.timedelta(days=30 - i), 80.0 - i*0.2, "kg", "seed"
            )
    finally:
        await conn.close()
    print("Seeded demo data. User:", SAMPLE_USER_ID)

if __name__ == "__main__":
    asyncio.run(main())
