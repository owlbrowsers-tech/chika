from fastapi import APIRouter

router = APIRouter(
    prefix="/groups",
    tags=["Groups"]
)

@router.get("/")
def groups():
    return {
        "groups": []
    }