from fastapi import FastAPI

from app.api.routes.health import router as health_router

app = FastAPI(
    title="Crypt Signal API",
    description="API for the Crypt AI Crypto Signal Intelligence platform.",
    version="0.1.0",
)

app.include_router(health_router)
