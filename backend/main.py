from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from routes.auth import router as auth_router
from routes.users import router as users_router
from routes.posts import router as posts_router
from routes.chat import router as chat_router
from routes.groups import router as groups_router
from routes.channels import router as channels_router

app = FastAPI(
    title="CHIKA API",
    description="Backend du réseau social CHIKA",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DOSSIER STATIC
app.mount("/static", StaticFiles(directory="static"), name="static")

# FAVICON
@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse("static/favicon.ico")

# ROUTES
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(posts_router)
app.include_router(chat_router)
app.include_router(groups_router)
app.include_router(channels_router)

# HOME
@app.get("/")
def home():
    return {
        "app": "CHIKA",
        "status": "online",
        "message": "CHIKA backend running"
    }