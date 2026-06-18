from fastapi import FastAPI
from app.config import settings
from app.database import engine, Base
from app.api.v1.endpoints.users import router as user_router

app = FastAPI(title=settings.PROJECT_NAME, version="1.0.0")

# Startup Event: This automatically runs when the app boots up.
# It creates the PostgreSQL tables if they don't already exist.
@app.on_event("startup")
async def startup_event():
    async with engine.begin() as connection:
        # This scans all files inheriting from 'Base' and creates tables for them
        await connection.run_sync(Base.metadata.create_all)

# Register our user endpoints under the prefix "/users"
app.include_router(user_router, prefix="/users", tags=["Users"])

@app.get("/")
async def root():
    return {"status": "healthy", "project": settings.PROJECT_NAME}
