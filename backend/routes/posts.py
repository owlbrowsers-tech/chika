from fastapi import APIRouter

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/")
def get_posts():
    return {
        "posts": []
    }

@router.post("/create")
def create_post():
    return {
        "status": "post created"
    }