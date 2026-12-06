from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementOrganizationTelemetryExportDestinationsCreateOutputHealth:
    status: str
    last_error_message: Optional[str] = None
    last_error_at: Optional[datetime] = None
    last_delivered_at: Optional[datetime] = None
@dataclass
class ManagementOrganizationTelemetryExportDestinationsCreateOutput:
    object: str
    id: str
    organization_id: str
    provider: str
    name: str
    status: str
    config: Dict[str, Any]
    health: ManagementOrganizationTelemetryExportDestinationsCreateOutputHealth
    source_kinds: List[str]
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    audit_log_stream_id: Optional[str] = None


class mapManagementOrganizationTelemetryExportDestinationsCreateOutputHealth:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsCreateOutputHealth:
        return ManagementOrganizationTelemetryExportDestinationsCreateOutputHealth(
        status=data.get('status'),
        last_error_message=data.get('last_error_message'),
        last_error_at=datetime.fromisoformat(data.get('last_error_at').replace('Z', '+00:00')) if data.get('last_error_at') else None,
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsCreateOutputHealth, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportDestinationsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsCreateOutput:
        return ManagementOrganizationTelemetryExportDestinationsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        organization_id=data.get('organization_id'),
        provider=data.get('provider'),
        name=data.get('name'),
        description=data.get('description'),
        status=data.get('status'),
        config=data.get('config'),
        health=mapManagementOrganizationTelemetryExportDestinationsCreateOutputHealth.from_dict(data.get('health')) if data.get('health') else None,
        source_kinds=data.get('source_kinds', []),
        audit_log_stream_id=data.get('audit_log_stream_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementOrganizationTelemetryExportDestinationsCreateBody:
    provider: str
    name: str
    config: Dict[str, Any]
    description: Optional[str] = None
    status: Optional[str] = None


class mapManagementOrganizationTelemetryExportDestinationsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsCreateBody:
        return ManagementOrganizationTelemetryExportDestinationsCreateBody(
        provider=data.get('provider'),
        name=data.get('name'),
        description=data.get('description'),
        status=data.get('status'),
        config=data.get('config')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

