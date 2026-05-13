from fastapi import APIRouter

router = APIRouter()

@router.get("/status-api")
async def status_api():
    return {
        "status": "ok"
    }