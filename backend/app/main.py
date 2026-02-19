from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.api import api_router

app = FastAPI(title=settings.PROJECT_NAME)

print("Starting backend...")
print(f"Database URL: {settings.DATABASE_URL}")

# Set all CORS enabled origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    from app.core.database import engine, Base
    from app.models import User, CloudAccount, BillingRecord, Resource, Optimization
    import time
    import asyncio
    from sqlalchemy.exc import OperationalError
    
    retries = 5
    while retries > 0:
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            break
        except Exception as e:
            retries -= 1
            print(f"Database not ready, retrying in 2s... Error: {e}")
            await asyncio.sleep(2)

@app.get("/")
def read_root():
    return {"message": "Welcome to CloudPulse API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

app.include_router(api_router, prefix=settings.API_V1_STR)
