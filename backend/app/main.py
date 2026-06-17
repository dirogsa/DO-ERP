from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.initial_data import init_db
from app.routers.auth import router as auth_router
from app.routers.health import router as health_router

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix=settings.api_prefix, tags=["auth"])
app.include_router(health_router)

@app.on_event("startup")
def startup_event():
    init_db()
