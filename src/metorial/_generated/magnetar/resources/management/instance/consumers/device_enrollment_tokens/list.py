from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConsumersDeviceEnrollmentTokensListOutputItems:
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
@dataclass
class ManagementInstanceConsumersDeviceEnrollmentTokensListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConsumersDeviceEnrollmentTokensListOutput:
    object: str
    items: List[ManagementInstanceConsumersDeviceEnrollmentTokensListOutputItems]
    pagination: ManagementInstanceConsumersDeviceEnrollmentTokensListOutputPagination


class mapManagementInstanceConsumersDeviceEnrollmentTokensListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDeviceEnrollmentTokensListOutputItems:
        return ManagementInstanceConsumersDeviceEnrollmentTokensListOutputItems(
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
    def to_dict(value: Union[ManagementInstanceConsumersDeviceEnrollmentTokensListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDeviceEnrollmentTokensListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDeviceEnrollmentTokensListOutputPagination:
        return ManagementInstanceConsumersDeviceEnrollmentTokensListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDeviceEnrollmentTokensListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDeviceEnrollmentTokensListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDeviceEnrollmentTokensListOutput:
        return ManagementInstanceConsumersDeviceEnrollmentTokensListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConsumersDeviceEnrollmentTokensListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConsumersDeviceEnrollmentTokensListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDeviceEnrollmentTokensListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConsumersDeviceEnrollmentTokensListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    status: Optional[Union[str, List[str]]] = None


class mapManagementInstanceConsumersDeviceEnrollmentTokensListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDeviceEnrollmentTokensListQuery:
        return ManagementInstanceConsumersDeviceEnrollmentTokensListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDeviceEnrollmentTokensListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

