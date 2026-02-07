from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum
from datetime import datetime

class IdentityType(str, Enum):
    WORKLOAD = "workload"
    SERVICE_ACCOUNT = "service_account"
    USER = "user"

class CloudProvider(str, Enum):
    GCP = "gcp"
    AWS = "aws"
    AZURE = "azure"

class IdentityRequest(BaseModel):
    name: str
    type: IdentityType
    provider: CloudProvider
    project_id: str
    roles: List[str]
    ttl_hours: int = Field(default=24, ge=1, le=720)
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)

class RotationRequest(BaseModel):
    identity_id: str
    immediate: bool = False

class IdentityResponse(BaseModel):
    identity_id: str
    name: str
    type: IdentityType
    provider: CloudProvider
    status: str
    created_at: datetime
    expires_at: datetime
    credentials: Optional[Dict[str, Any]] = None
