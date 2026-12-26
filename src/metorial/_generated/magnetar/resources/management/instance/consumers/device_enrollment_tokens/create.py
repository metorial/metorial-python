from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConsumersDeviceEnrollmentTokensCreateOutput:
    object: str
    id: str
    status: str
    name: str
    secret_redacted: str
    use_count: float
    pending_device_count: float
    created_at: datetime
    updated_at: datetime
    secret: Optional[str] = None
    max_uses: Optional[float] = None
    expires_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapManagementInstanceConsumersDeviceEnrollmentTokensCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDeviceEnrollmentTokensCreateOutput:
        return ManagementInstanceConsumersDeviceEnrollmentTokensCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        secret=data.get('secret'),
        secret_redacted=data.get('secret_redacted'),
        max_uses=data.get('max_uses'),
        use_count=data.get('use_count'),
        pending_device_count=data.get('pending_device_count'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDeviceEnrollmentTokensCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConsumersDeviceEnrollmentTokensCreateBody:
    name: str
    expires_at: Optional[datetime] = None
    max_uses: Optional[float] = None


class mapManagementInstanceConsumersDeviceEnrollmentTokensCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDeviceEnrollmentTokensCreateBody:
        return ManagementInstanceConsumersDeviceEnrollmentTokensCreateBody(
        name=data.get('name'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        max_uses=data.get('max_uses')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDeviceEnrollmentTokensCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

