from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings

from services.users.api import router as users_router
from services.metrics.api import router as metrics_router
from services.nutrition.api import router as nutrition_router
from services.reports.api import router as reports_router

app = FastAPI(title="Keto API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.allowed_origins.split(",") if o.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE = "/v1"
app.include_router(users_router, prefix=f"{BASE}/users")
app.include_router(metrics_router, prefix=f"{BASE}/metrics")
app.include_router(nutrition_router, prefix=f"{BASE}/nutrition")
app.include_router(reports_router, prefix=f"{BASE}/reports")

@app.get("/healthz")
def healthz():
    return {"ok": True}
