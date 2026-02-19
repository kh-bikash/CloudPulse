import asyncio
from celery import Celery
from celery.schedules import crontab
from app.core.config import settings
from app.core.database import AsyncSessionLocal
from app.services.cloud.manager import get_cloud_adapter
from sqlalchemy.future import select
from app.models.user_cloud import CloudAccount
from app.models.billing_resource import Resource, BillingRecord, Optimization
from app.services.optimization.engine import OptimizationEngine
from sqlalchemy import func
from datetime import datetime, timedelta

celery_app = Celery("worker", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

celery_app.conf.beat_schedule = {
    "scan-resources-every-hour": {
        "task": "app.worker.scan_all_resources",
        "schedule": crontab(minute=0, hour="*"),
    },
    "sync-billing-daily": {
        "task": "app.worker.sync_all_billing",
        "schedule": crontab(minute=0, hour=0),
    },
    "run-optimization-analysis": {
        "task": "app.worker.run_optimization",
        "schedule": crontab(minute=30, hour="*"),
    }
}

async def _scan_resources():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(CloudAccount))
        accounts = result.scalars().all()
        for account in accounts:
            try:
                adapter = get_cloud_adapter(account.provider, account.credentials)
                resources = await adapter.scan_resources()
                # Save to DB logic (duplicated from API for now, should refactor to service)
                for res_data in resources:
                    existing = await db.execute(select(Resource).where(
                        Resource.account_id == account.id,
                        Resource.resource_id == res_data["resource_id"]
                    ))
                    existing_res = existing.scalars().first()
                    if existing_res:
                         existing_res.status = res_data["status"]
                         existing_res.metrics = res_data["metrics"]
                         existing_res.last_scanned = func.now()
                    else:
                        new_res = Resource(
                            account_id=account.id,
                            resource_id=res_data["resource_id"],
                            name=res_data["name"],
                            type=res_data["type"],
                            region=res_data["region"],
                            status=res_data["status"],
                            tags=res_data["tags"],
                            metrics=res_data["metrics"]
                        )
                        db.add(new_res)
                await db.commit()
                print(f"Scanned verified for account {account.name}")
            except Exception as e:
                print(f"Error scanning account {account.name}: {e}")

@celery_app.task
def scan_all_resources():
    loop = asyncio.get_event_loop()
    loop.run_until_complete(_scan_resources())

async def _sync_billing():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(CloudAccount))
        accounts = result.scalars().all()
        end_date = datetime.now()
        start_date = end_date - timedelta(days=1) # Daily sync

        for account in accounts:
            try:
                adapter = get_cloud_adapter(account.provider, account.credentials)
                billing_data = await adapter.get_billing_data(start_date, end_date)
                for record in billing_data:
                     # Check existence logic omitted for brevity in worker, usually rely on constraints or upsert
                     # For now just insert
                    new_record = BillingRecord(
                        account_id=account.id,
                        date=record["date"],
                        service_name=record["service_name"],
                        cost=record["cost"],
                        currency=record["currency"]
                    )
                    db.add(new_record)
                await db.commit()
            except Exception as e:
                print(f"Error syncing billing for {account.name}: {e}")

@celery_app.task
def sync_all_billing():
    loop = asyncio.get_event_loop()
    loop.run_until_complete(_sync_billing())

async def _run_optimization():
    async with AsyncSessionLocal() as db:
        engine = OptimizationEngine(db)
        await engine.run_analysis()

@celery_app.task
def run_optimization():
    loop = asyncio.get_event_loop()
    loop.run_until_complete(_run_optimization())
