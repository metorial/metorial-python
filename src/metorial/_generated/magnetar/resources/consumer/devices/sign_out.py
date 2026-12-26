from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerDevicesSignOutOutputAssignedConsumerProfile:
    id: str
    name: str
    email: str
@dataclass
class ConsumerDevicesSignOutOutputEnrollmentToken:
    id: str
    name: str
@dataclass
class ConsumerDevicesSignOutOutputClients:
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
class ConsumerDevicesSignOutOutputDetections:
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
class ConsumerDevicesSignOutOutput:
    object: str
    id: str
    status: str
    name: str
    os: str
    arch: str
    app_version: str
    clients: List[ConsumerDevicesSignOutOutputClients]
    detections: List[ConsumerDevicesSignOutOutputDetections]
    last_seen_at: datetime
    created_at: datetime
    updated_at: datetime
    consumer_profile_id: Optional[str] = None
    assigned_consumer_profile_id: Optional[str] = None
    assigned_consumer_profile: Optional[ConsumerDevicesSignOutOutputAssignedConsumerProfile] = None
    enrollment_token_id: Optional[str] = None
    enrollment_token: Optional[ConsumerDevicesSignOutOutputEnrollmentToken] = None
    revoked_at: Optional[datetime] = None


class mapConsumerDevicesSignOutOutputAssignedConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesSignOutOutputAssignedConsumerProfile:
        return ConsumerDevicesSignOutOutputAssignedConsumerProfile(
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesSignOutOutputAssignedConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesSignOutOutputEnrollmentToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesSignOutOutputEnrollmentToken:
        return ConsumerDevicesSignOutOutputEnrollmentToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesSignOutOutputEnrollmentToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesSignOutOutputClients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesSignOutOutputClients:
        return ConsumerDevicesSignOutOutputClients(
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
    def to_dict(value: Union[ConsumerDevicesSignOutOutputClients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesSignOutOutputDetections:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesSignOutOutputDetections:
        return ConsumerDevicesSignOutOutputDetections(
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
    def to_dict(value: Union[ConsumerDevicesSignOutOutputDetections, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesSignOutOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesSignOutOutput:
        return ConsumerDevicesSignOutOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        assigned_consumer_profile_id=data.get('assigned_consumer_profile_id'),
        assigned_consumer_profile=mapConsumerDevicesSignOutOutputAssignedConsumerProfile.from_dict(data.get('assigned_consumer_profile')) if data.get('assigned_consumer_profile') else None,
        enrollment_token_id=data.get('enrollment_token_id'),
        enrollment_token=mapConsumerDevicesSignOutOutputEnrollmentToken.from_dict(data.get('enrollment_token')) if data.get('enrollment_token') else None,
        name=data.get('name'),
        os=data.get('os'),
        arch=data.get('arch'),
        app_version=data.get('app_version'),
        clients=[mapConsumerDevicesSignOutOutputClients.from_dict(item) for item in data.get('clients', []) if item],
        detections=[mapConsumerDevicesSignOutOutputDetections.from_dict(item) for item in data.get('detections', []) if item],
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesSignOutOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

