from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConsumersDevicesListOutputItemsAssignedConsumerProfile:
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceConsumersDevicesListOutputItemsEnrollmentToken:
    id: str
    name: str
@dataclass
class ManagementInstanceConsumersDevicesListOutputItemsClients:
    object: str
    key: str
    name: str
    detected: bool
    installable: bool
    supports_skills: bool
    enabled: bool
    excluded_magic_mcp_server_ids: List[str]
    excluded_skill_ids: List[str]
@dataclass
class ManagementInstanceConsumersDevicesListOutputItemsDetections:
    object: str
    id: str
    tool_key: str
    tool_name: str
    state: str
    confidence: str
    signal_kinds: List[str]
    stale: bool
    first_seen_at: datetime
    last_seen_at: datetime
    version: Optional[str] = None
@dataclass
class ManagementInstanceConsumersDevicesListOutputItems:
    object: str
    id: str
    status: str
    name: str
    os: str
    arch: str
    app_version: str
    clients: List[ManagementInstanceConsumersDevicesListOutputItemsClients]
    detections: List[ManagementInstanceConsumersDevicesListOutputItemsDetections]
    last_seen_at: datetime
    created_at: datetime
    updated_at: datetime
    consumer_profile_id: Optional[str] = None
    assigned_consumer_profile_id: Optional[str] = None
    assigned_consumer_profile: Optional[ManagementInstanceConsumersDevicesListOutputItemsAssignedConsumerProfile] = None
    enrollment_token_id: Optional[str] = None
    enrollment_token: Optional[ManagementInstanceConsumersDevicesListOutputItemsEnrollmentToken] = None
    revoked_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConsumersDevicesListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConsumersDevicesListOutput:
    object: str
    items: List[ManagementInstanceConsumersDevicesListOutputItems]
    pagination: ManagementInstanceConsumersDevicesListOutputPagination


class mapManagementInstanceConsumersDevicesListOutputItemsAssignedConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListOutputItemsAssignedConsumerProfile:
        return ManagementInstanceConsumersDevicesListOutputItemsAssignedConsumerProfile(
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListOutputItemsAssignedConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesListOutputItemsEnrollmentToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListOutputItemsEnrollmentToken:
        return ManagementInstanceConsumersDevicesListOutputItemsEnrollmentToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListOutputItemsEnrollmentToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesListOutputItemsClients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListOutputItemsClients:
        return ManagementInstanceConsumersDevicesListOutputItemsClients(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        detected=data.get('detected'),
        installable=data.get('installable'),
        supports_skills=data.get('supports_skills'),
        enabled=data.get('enabled'),
        excluded_magic_mcp_server_ids=data.get('excluded_magic_mcp_server_ids', []),
        excluded_skill_ids=data.get('excluded_skill_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListOutputItemsClients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesListOutputItemsDetections:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListOutputItemsDetections:
        return ManagementInstanceConsumersDevicesListOutputItemsDetections(
        object=data.get('object'),
        id=data.get('id'),
        tool_key=data.get('tool_key'),
        tool_name=data.get('tool_name'),
        state=data.get('state'),
        confidence=data.get('confidence'),
        signal_kinds=data.get('signal_kinds', []),
        version=data.get('version'),
        stale=data.get('stale'),
        first_seen_at=datetime.fromisoformat(data.get('first_seen_at').replace('Z', '+00:00')) if data.get('first_seen_at') else None,
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListOutputItemsDetections, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListOutputItems:
        return ManagementInstanceConsumersDevicesListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        assigned_consumer_profile_id=data.get('assigned_consumer_profile_id'),
        assigned_consumer_profile=mapManagementInstanceConsumersDevicesListOutputItemsAssignedConsumerProfile.from_dict(data.get('assigned_consumer_profile')) if data.get('assigned_consumer_profile') else None,
        enrollment_token_id=data.get('enrollment_token_id'),
        enrollment_token=mapManagementInstanceConsumersDevicesListOutputItemsEnrollmentToken.from_dict(data.get('enrollment_token')) if data.get('enrollment_token') else None,
        name=data.get('name'),
        os=data.get('os'),
        arch=data.get('arch'),
        app_version=data.get('app_version'),
        clients=[mapManagementInstanceConsumersDevicesListOutputItemsClients.from_dict(item) for item in data.get('clients', []) if item],
        detections=[mapManagementInstanceConsumersDevicesListOutputItemsDetections.from_dict(item) for item in data.get('detections', []) if item],
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListOutputPagination:
        return ManagementInstanceConsumersDevicesListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListOutput:
        return ManagementInstanceConsumersDevicesListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConsumersDevicesListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConsumersDevicesListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConsumersDevicesListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    consumer_profile_id: Optional[Union[str, List[str]]] = None
    consumer_id: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None


class mapManagementInstanceConsumersDevicesListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesListQuery:
        return ManagementInstanceConsumersDevicesListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_id=data.get('consumer_id'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

