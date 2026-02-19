from app.models.user_cloud import CloudProvider
from app.services.cloud.aws import AWSAdapter
from app.services.cloud.azure import AzureAdapter
from app.services.cloud.mock import MockAdapter

def get_cloud_adapter(provider: CloudProvider, credentials: str):
    if provider == CloudProvider.AWS:
        return AWSAdapter(credentials)
    elif provider == CloudProvider.AZURE:
        return AzureAdapter(credentials)
    elif provider == CloudProvider.MOCK:
        return MockAdapter()
    raise ValueError(f"Unknown provider: {provider}")
