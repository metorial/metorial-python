from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementOrganizationTelemetryExportDestinationsUpdateOutputHealth:
    status: str
    last_error_message: Optional[str] = None
    last_error_at: Optional[datetime] = None
    last_delivered_at: Optional[datetime] = None
@dataclass
class ManagementOrganizationTelemetryExportDestinationsUpdateOutput:
    object: str
    id: str
    organization_id: str
    provider: str
    name: str
    status: str
    config: Dict[str, Any]
    health: ManagementOrganizationTelemetryExportDestinationsUpdateOutputHealth
    source_kinds: List[str]
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    audit_log_stream_id: Optional[str] = None


class mapManagementOrganizationTelemetryExportDestinationsUpdateOutputHealth:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsUpdateOutputHealth:
        return ManagementOrganizationTelemetryExportDestinationsUpdateOutputHealth(
        status=data.get('status'),
        last_error_message=data.get('last_error_message'),
        last_error_at=datetime.fromisoformat(data.get('last_error_at').replace('Z', '+00:00')) if data.get('last_error_at') else None,
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsUpdateOutputHealth, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportDestinationsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsUpdateOutput:
        return ManagementOrganizationTelemetryExportDestinationsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        organization_id=data.get('organization_id'),
        provider=data.get('provider'),
        name=data.get('name'),
        description=data.get('description'),
        status=data.get('status'),
        config=data.get('config'),
        health=mapManagementOrganizationTelemetryExportDestinationsUpdateOutputHealth.from_dict(data.get('health')) if data.get('health') else None,
        source_kinds=data.get('source_kinds', []),
        audit_log_stream_id=data.get('audit_log_stream_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementOrganizationTelemetryExportDestinationsUpdateBody:
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    config: Optional[Dict[str, Any]] = None


class mapManagementOrganizationTelemetryExportDestinationsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsUpdateBody:
        return ManagementOrganizationTelemetryExportDestinationsUpdateBody(
        name=data.get('name'),
        description=data.get('description'),
        status=data.get('status'),
        config=data.get('config')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

