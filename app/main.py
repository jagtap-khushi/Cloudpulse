from fastapi import FastAPI, BackgroundTasks
from contextlib import asynccontextmanager
from app.api.routes import router
from app.core.monitoring import setup_logging
from config.settings import get_settings

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    yield

app = FastAPI(
    title="CloudPulse",
    description="Real-time event-driven cloud identity management",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "CloudPulse"}

@app.get("/")
async def root():
    return {"service": "CloudPulse", "version": "1.0.0"}
