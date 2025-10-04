from fastapi import APIRouter
router = APIRouter(tags=["nutrition"])

@router.get("/foods/search")
async def foods_search(q: str, page: int = 1):
    return {"query": q, "page": page, "results": []}
