from fastapi import APIRouter

router = APIRouter(
    prefix="/channels",
    tags=["Channels"]
)

@router.get("/")
def channels():
    return {
        "channels": []
    }