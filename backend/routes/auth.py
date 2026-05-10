from fastapi import APIRouter
router = APIRouter(
prefix="/auth",
tags=["Auth"]
)
@router.get("/")
def auth_home():
    return {
"message": "Auth route working"
}
@router.post("/register")
def register():
    return {
"status": "register success"
}
@router.post("/login")
def login():
    return {
"status": "login success"
}