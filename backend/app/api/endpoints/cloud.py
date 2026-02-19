from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.future import select
from sqlalchemy.sql import func

from app.api import deps
from app.models.user_cloud import User, CloudAccount, CloudProvider
from app.schemas.user import User as UserSchema
from app.services.cloud.manager import get_cloud_adapter
from pydantic import BaseModel

router = APIRouter()

class CloudAccountCreate(BaseModel):
    name: str
    provider: CloudProvider
    credentials: str # JSON string

class CloudAccountOut(BaseModel):
    id: int
    name: str
    provider: CloudProvider

    class Config:
        from_attributes = True

@router.post("/", response_model=CloudAccountOut)
async def create_cloud_account(
    account_in: CloudAccountCreate,
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Add a new cloud account.
    """
    adapter = get_cloud_adapter(account_in.provider, account_in.credentials)
    if not await adapter.validate_credentials(account_in.credentials):
         raise HTTPException(status_code=400, detail="Invalid credentials")

    account = CloudAccount(
        name=account_in.name,
        provider=account_in.provider,
        credentials=account_in.credentials,
        owner_id=current_user.id
    )
    db.add(account)
    await db.commit()
    await db.refresh(account)
    return account

@router.get("/", response_model=List[CloudAccountOut])
async def get_cloud_accounts(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Get all cloud accounts for current user.
    """
    result = await db.execute(select(CloudAccount).where(CloudAccount.owner_id == current_user.id))
    return result.scalars().all()

@router.get("/resources", response_model=List[dict])
async def get_all_resources(
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Get all resources across all accounts.
    """
    # Import Resource model here to avoid circular imports if any
    from app.models.billing_resource import Resource
    stmt = select(Resource).join(CloudAccount).where(CloudAccount.owner_id == current_user.id)
    result = await db.execute(stmt)
    resources = result.scalars().all()
    # return as dicts
    return [{
        "id": r.id,
        "resource_id": r.resource_id,
        "name": r.name,
        "type": r.type,
        "region": r.region,
        "status": r.status,
        "account_id": r.account_id
    } for r in resources]

@router.post("/{account_id}/scan")
async def scan_account(
    account_id: int,
    current_user: User = Depends(deps.get_current_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Trigger a scan for a cloud account.
    """
    result = await db.execute(select(CloudAccount).where(CloudAccount.id == account_id, CloudAccount.owner_id == current_user.id))
    account = result.scalars().first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    adapter = get_cloud_adapter(account.provider, account.credentials)
    resources = await adapter.scan_resources()
    
    # Store resources in DB
    from app.models.billing_resource import Resource as ResourceModel
    
    saved_count = 0
    for res_data in resources:
        # Check if resource exists
        existing = await db.execute(select(ResourceModel).where(
            ResourceModel.account_id == account.id,
            ResourceModel.resource_id == res_data["resource_id"]
        ))
        existing_resource = existing.scalars().first()
        
        if existing_resource:
            existing_resource.status = res_data["status"]
            existing_resource.metrics = res_data["metrics"]
            existing_resource.last_scanned = func.now()
        else:
            new_resource = ResourceModel(
                account_id=account.id,
                resource_id=res_data["resource_id"],
                name=res_data["name"],
                type=res_data["type"],
                region=res_data["region"],
                status=res_data["status"],
                tags=res_data["tags"],
                metrics=res_data["metrics"]
            )
            db.add(new_resource)
            saved_count += 1
            
    await db.commit()
    return {"status": "scanned", "resources_found": len(resources), "new_resources": saved_count}
