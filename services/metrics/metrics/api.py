from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from datetime import datetime

router = APIRouter(tags=["metrics"])

class MetricPoint(BaseModel):
    user_id: str
    metric_type: str
    ts: datetime
    value: float
    unit: str = "kg"

@router.get("")
async def list_metrics(metric_type: str, user_id: str, limit: int = 100):
    return []

@router.post("")
async def upsert_metrics(points: List[MetricPoint]):
    return {"inserted": len(points)}
