from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConsumersDevicesUnassignOutputAssignedConsumerProfile:
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceConsumersDevicesUnassignOutputEnrollmentToken:
    id: str
    name: str
@dataclass
class ManagementInstanceConsumersDevicesUnassignOutputClients:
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
class ManagementInstanceConsumersDevicesUnassignOutputDetections:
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
class ManagementInstanceConsumersDevicesUnassignOutput:
    object: str
    id: str
    status: str
    name: str
    os: str
    arch: str
    app_version: str
    clients: List[ManagementInstanceConsumersDevicesUnassignOutputClients]
    detections: List[ManagementInstanceConsumersDevicesUnassignOutputDetections]
    last_seen_at: datetime
    created_at: datetime
    updated_at: datetime
    consumer_profile_id: Optional[str] = None
    assigned_consumer_profile_id: Optional[str] = None
    assigned_consumer_profile: Optional[ManagementInstanceConsumersDevicesUnassignOutputAssignedConsumerProfile] = None
    enrollment_token_id: Optional[str] = None
    enrollment_token: Optional[ManagementInstanceConsumersDevicesUnassignOutputEnrollmentToken] = None
    revoked_at: Optional[datetime] = None


class mapManagementInstanceConsumersDevicesUnassignOutputAssignedConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesUnassignOutputAssignedConsumerProfile:
        return ManagementInstanceConsumersDevicesUnassignOutputAssignedConsumerProfile(
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesUnassignOutputAssignedConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesUnassignOutputEnrollmentToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesUnassignOutputEnrollmentToken:
        return ManagementInstanceConsumersDevicesUnassignOutputEnrollmentToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesUnassignOutputEnrollmentToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesUnassignOutputClients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesUnassignOutputClients:
        return ManagementInstanceConsumersDevicesUnassignOutputClients(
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
    def to_dict(value: Union[ManagementInstanceConsumersDevicesUnassignOutputClients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesUnassignOutputDetections:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesUnassignOutputDetections:
        return ManagementInstanceConsumersDevicesUnassignOutputDetections(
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
    def to_dict(value: Union[ManagementInstanceConsumersDevicesUnassignOutputDetections, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersDevicesUnassignOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersDevicesUnassignOutput:
        return ManagementInstanceConsumersDevicesUnassignOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        assigned_consumer_profile_id=data.get('assigned_consumer_profile_id'),
        assigned_consumer_profile=mapManagementInstanceConsumersDevicesUnassignOutputAssignedConsumerProfile.from_dict(data.get('assigned_consumer_profile')) if data.get('assigned_consumer_profile') else None,
        enrollment_token_id=data.get('enrollment_token_id'),
        enrollment_token=mapManagementInstanceConsumersDevicesUnassignOutputEnrollmentToken.from_dict(data.get('enrollment_token')) if data.get('enrollment_token') else None,
        name=data.get('name'),
        os=data.get('os'),
        arch=data.get('arch'),
        app_version=data.get('app_version'),
        clients=[mapManagementInstanceConsumersDevicesUnassignOutputClients.from_dict(item) for item in data.get('clients', []) if item],
        detections=[mapManagementInstanceConsumersDevicesUnassignOutputDetections.from_dict(item) for item in data.get('detections', []) if item],
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersDevicesUnassignOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

