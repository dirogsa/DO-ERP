from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.initial_data import init_db
from app.routers.auth import router as auth_router
from app.routers.health import router as health_router
from app.utils.process_utils import list_python_processes
import logging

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
async def startup_event():
    logger = logging.getLogger("uvicorn.error")
    procs = list_python_processes()
    logger.info("INSTANCE STARTUP | Active Python Processes: %d", len(procs))
    if len(procs) > 1:
        logger.warning("WARNING: Multiple processes detected! You might have ZOMBIES.")
    for p in procs:
        logger.info("PID=%s Name=%s Cmd=%s", p.get("pid"), p.get("name"), " ".join(p.get("cmdline", [])))

    # Try to initialize DB, but don't let init_db failure stop the app startup
    try:
        await init_db()
    except Exception:
        logger.exception("init_db() failed during startup — continuing without blocking startup")
