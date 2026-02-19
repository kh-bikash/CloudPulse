from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.future import select
from sqlalchemy import func
from app.api import deps
from app.models.billing_resource import BillingRecord
from app.models.user_cloud import CloudAccount
from app.services.cloud.manager import get_cloud_adapter
from app.models.user_cloud import User
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/sync")
async def sync_billing(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Force sync of billing data from all cloud accounts.
    """
    accounts_result = await db.execute(select(CloudAccount).where(CloudAccount.owner_id == current_user.id))
    accounts = accounts_result.scalars().all()
    
    total_records = 0
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    
    for account in accounts:
        adapter = get_cloud_adapter(account.provider, account.credentials)
        billing_data = await adapter.get_billing_data(start_date, end_date)
        
        for record in billing_data:
            # Simple upsert logic (check existence by date/service/account)
            # For simplicity, we just add if not exists
            existing = await db.execute(select(BillingRecord).where(
                BillingRecord.account_id == account.id,
                BillingRecord.date == record["date"],
                BillingRecord.service_name == record["service_name"]
            ))
            if not existing.scalars().first():
                new_record = BillingRecord(
                    account_id=account.id,
                    date=record["date"],
                    service_name=record["service_name"],
                    cost=record["cost"],
                    currency=record["currency"]
                )
                db.add(new_record)
                total_records += 1
                
    await db.commit()
    return {"status": "synced", "records_added": total_records}

@router.get("/summary")
async def get_summary(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Get billing summary (total cost) for the current month.
    """
    # Simply sum all costs for current user accounts
    stmt = select(func.sum(BillingRecord.cost)).join(CloudAccount).where(CloudAccount.owner_id == current_user.id)
    result = await db.execute(stmt)
    total_cost = result.scalar() or 0.0
    return {"total_cost": total_cost, "currency": "USD"}

@router.get("/history")
async def get_history(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
     """
     daily cost history
     """
     stmt = select(BillingRecord.date, func.sum(BillingRecord.cost)).join(CloudAccount).where(CloudAccount.owner_id == current_user.id).group_by(BillingRecord.date).order_by(BillingRecord.date)
     result = await db.execute(stmt)
     rows = result.all()
     return [{"date": r[0], "cost": r[1]} for r in rows]
