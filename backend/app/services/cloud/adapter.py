from abc import ABC, abstractmethod
from typing import List, Dict, Any
from datetime import datetime

class CloudAdapter(ABC):
    @abstractmethod
    async def validate_credentials(self, credentials: str) -> bool:
        """Validate if provided credentials are correct."""
        pass

    @abstractmethod
    async def get_billing_data(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        """Fetch daily billing data."""
        pass

    @abstractmethod
    async def scan_resources(self) -> List[Dict[str, Any]]:
        """Scan for active resources (VMs, Disks, SQL)."""
        pass
