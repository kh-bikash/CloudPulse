import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
from app.services.cloud.adapter import CloudAdapter

class MockAdapter(CloudAdapter):
    async def validate_credentials(self, credentials: str) -> bool:
        return True

    async def get_billing_data(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        data = []
        current_date = start_date
        while current_date <= end_date:
            data.append({
                "date": current_date,
                "service_name": "Mock EC2",
                "cost": random.uniform(10.0, 50.0),
                "currency": "USD"
            })
            data.append({
                "date": current_date,
                "service_name": "Mock RDS",
                "cost": random.uniform(5.0, 20.0),
                "currency": "USD"
            })
            current_date += timedelta(days=1)
        return data

    async def scan_resources(self) -> List[Dict[str, Any]]:
        return [
            {
                "resource_id": "i-1234567890abcdef0",
                "name": "mock-web-server",
                "type": "EC2",
                "region": "us-east-1",
                "status": "running",
                "tags": {"Environment": "Production"},
                "metrics": {"cpu_avg": 2.5, "network_in": 1000}
            },
            {
                "resource_id": "i-0987654321fedcba0",
                "name": "mock-dev-box",
                "type": "EC2",
                "region": "us-west-2",
                "status": "running",
                "tags": {"Environment": "Dev"},
                "metrics": {"cpu_avg": 0.1, "network_in": 50} 
            },
            {
                "resource_id": "vol-0abc123def456",
                "name": "orphan-disk",
                "type": "EBS",
                "region": "us-east-1",
                "status": "available",
                "tags": {},
                "metrics": {} 
            }
        ]
