from fastapi import APIRouter
from uuid import uuid4

router = APIRouter(tags=["users"])

@router.get("/me")
async def me():
    return {"id": str(uuid4()), "email": "demo@keto.local"}
