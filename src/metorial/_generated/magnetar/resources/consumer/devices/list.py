from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerDevicesListOutputItemsAssignedConsumerProfile:
    id: str
    name: str
    email: str
@dataclass
class ConsumerDevicesListOutputItemsEnrollmentToken:
    id: str
    name: str
@dataclass
class ConsumerDevicesListOutputItemsClients:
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
class ConsumerDevicesListOutputItemsDetections:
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
class ConsumerDevicesListOutputItems:
    object: str
    id: str
    status: str
    name: str
    os: str
    arch: str
    app_version: str
    clients: List[ConsumerDevicesListOutputItemsClients]
    detections: List[ConsumerDevicesListOutputItemsDetections]
    last_seen_at: datetime
    created_at: datetime
    updated_at: datetime
    consumer_profile_id: Optional[str] = None
    assigned_consumer_profile_id: Optional[str] = None
    assigned_consumer_profile: Optional[ConsumerDevicesListOutputItemsAssignedConsumerProfile] = None
    enrollment_token_id: Optional[str] = None
    enrollment_token: Optional[ConsumerDevicesListOutputItemsEnrollmentToken] = None
    revoked_at: Optional[datetime] = None
@dataclass
class ConsumerDevicesListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerDevicesListOutput:
    object: str
    items: List[ConsumerDevicesListOutputItems]
    pagination: ConsumerDevicesListOutputPagination


class mapConsumerDevicesListOutputItemsAssignedConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListOutputItemsAssignedConsumerProfile:
        return ConsumerDevicesListOutputItemsAssignedConsumerProfile(
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesListOutputItemsAssignedConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesListOutputItemsEnrollmentToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListOutputItemsEnrollmentToken:
        return ConsumerDevicesListOutputItemsEnrollmentToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesListOutputItemsEnrollmentToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesListOutputItemsClients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListOutputItemsClients:
        return ConsumerDevicesListOutputItemsClients(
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
    def to_dict(value: Union[ConsumerDevicesListOutputItemsClients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesListOutputItemsDetections:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListOutputItemsDetections:
        return ConsumerDevicesListOutputItemsDetections(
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
    def to_dict(value: Union[ConsumerDevicesListOutputItemsDetections, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListOutputItems:
        return ConsumerDevicesListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        assigned_consumer_profile_id=data.get('assigned_consumer_profile_id'),
        assigned_consumer_profile=mapConsumerDevicesListOutputItemsAssignedConsumerProfile.from_dict(data.get('assigned_consumer_profile')) if data.get('assigned_consumer_profile') else None,
        enrollment_token_id=data.get('enrollment_token_id'),
        enrollment_token=mapConsumerDevicesListOutputItemsEnrollmentToken.from_dict(data.get('enrollment_token')) if data.get('enrollment_token') else None,
        name=data.get('name'),
        os=data.get('os'),
        arch=data.get('arch'),
        app_version=data.get('app_version'),
        clients=[mapConsumerDevicesListOutputItemsClients.from_dict(item) for item in data.get('clients', []) if item],
        detections=[mapConsumerDevicesListOutputItemsDetections.from_dict(item) for item in data.get('detections', []) if item],
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListOutputPagination:
        return ConsumerDevicesListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListOutput:
        return ConsumerDevicesListOutput(
        object=data.get('object'),
        items=[mapConsumerDevicesListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerDevicesListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerDevicesListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    status: Optional[Union[str, List[str]]] = None


class mapConsumerDevicesListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesListQuery:
        return ConsumerDevicesListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

