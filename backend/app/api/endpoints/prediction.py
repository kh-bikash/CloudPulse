from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api import deps
from app.models.user_cloud import User
from app.services.prediction.engine import PredictionEngine

router = APIRouter()

@router.get("/monthly")
async def get_monthly_prediction(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Get monthly cost prediction.
    """
    engine = PredictionEngine(db, current_user.id)
    return await engine.predict_next_month()
