from fastapi import APIRouter
from app.api.endpoints import auth, cloud, optimization, billing, prediction

api_router = APIRouter()
api_router.include_router(auth.router, tags=["login"])
api_router.include_router(cloud.router, prefix="/cloud", tags=["cloud"])
api_router.include_router(optimization.router, prefix="/optimization", tags=["optimization"])
api_router.include_router(billing.router, prefix="/billing", tags=["billing"])
api_router.include_router(prediction.router, prefix="/prediction", tags=["prediction"])
