from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings
import uvicorn

from db.session import engine, Base
from routes.auth_routes import auth_router
from routes.task_routes import task_router
from db.models.base import BaseModel
from db.models.user import User
from db.models.task import Task

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🔄 Checking database... Creating tables if not exist...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Tables ready.")
    yield

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="A simple task manager API with user authentication",
    debug=settings.DEBUG,
    lifespan=lifespan,   # 👈 THIS was missing
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.CLIENT_ORIGIN, "http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(task_router)

@app.get("/", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "message": "Task Manager API is running"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=settings.APP_PORT, log_level="info", reload=settings.DEBUG)