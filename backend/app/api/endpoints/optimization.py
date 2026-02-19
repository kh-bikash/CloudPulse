from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.future import select
from app.api import deps
from app.models.billing_resource import Optimization, Resource
from app.models.user_cloud import User
from app.services.optimization.engine import OptimizationEngine
from pydantic import BaseModel

router = APIRouter()

class OptimizationOut(BaseModel):
    id: int
    resource_id: int
    type: str
    severity: str
    description: str
    estimated_savings: float
    status: str

    class Config:
        from_attributes = True

@router.post("/analyze")
async def trigger_analysis(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Trigger on-demand optimization analysis.
    """
    engine = OptimizationEngine(db)
    count = await engine.run_analysis()
    return {"status": "analysis_complete", "recommendations_generated": count}

@router.get("/", response_model=List[OptimizationOut])
async def get_optimizations(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Get all optimization recommendations.
    """
    # Filter by user via join? For now just return all (assuming admin-like view or single tenant per user logic improvement needed)
    # Better: Join Optimization -> Resource -> CloudAccount -> User
    stmt = select(Optimization).join(Resource).join(Resource.account).where(Resource.account.has(owner_id=current_user.id))
    result = await db.execute(stmt)
    return result.scalars().all()
