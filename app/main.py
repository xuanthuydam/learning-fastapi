from fastapi import FastAPI
from app.routers import health, users

app = FastAPI(
    title="My FastAPI Project",
    description="FastAPI Init Source + Swagger Example",
    version="1.0.0",
    docs_url="/docs",         # Swagger UI
    redoc_url="/redoc",       # ReDoc
    openapi_url="/openapi.json"
)

app.include_router(health.router)
app.include_router(users.router)