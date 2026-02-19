import boto3
import json
from datetime import datetime
from typing import List, Dict, Any
from app.services.cloud.adapter import CloudAdapter

class AWSAdapter(CloudAdapter):
    def __init__(self, credentials: str):
        creds = json.loads(credentials)
        self.access_key = creds.get("aws_access_key_id")
        self.secret_key = creds.get("aws_secret_access_key")
        self.region = creds.get("region", "us-east-1")
        self.session = boto3.Session(
            aws_access_key_id=self.access_key,
            aws_secret_access_key=self.secret_key,
            region_name=self.region
        )

    async def validate_credentials(self, credentials: str) -> bool:
        try:
            sts = self.session.client('sts')
            sts.get_caller_identity()
            return True
        except Exception:
            return False

    async def get_billing_data(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        # Real implementation would use Cost Explorer API (ce)
        # Simplified for now to avoid complexity without real keys
        return []

    async def scan_resources(self) -> List[Dict[str, Any]]:
        ec2 = self.session.client('ec2')
        response = ec2.describe_instances()
        resources = []
        for reservation in response['Reservations']:
            for instance in reservation['Instances']:
                resources.append({
                    "resource_id": instance['InstanceId'],
                    "name": self._get_tag(instance, 'Name'),
                    "type": "EC2",
                    "region": self.region,
                    "status": instance['State']['Name'],
                    "tags": {t['Key']: t['Value'] for t in instance.get('Tags', [])},
                    "metrics": {} # Would require CloudWatch
                })
        return resources

    def _get_tag(self, instance, key):
        if 'Tags' in instance:
            for tag in instance['Tags']:
                if tag['Key'] == key:
                    return tag['Value']
        return ""
