from fastapi import APIRouter
router = APIRouter(tags=["reports"])

@router.get("")
async def list_reports():
    return []
