from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardOrganizationsTelemetryExportDestinationsCreateOutputHealth:
    status: str
    last_error_message: Optional[str] = None
    last_error_at: Optional[datetime] = None
    last_delivered_at: Optional[datetime] = None
@dataclass
class DashboardOrganizationsTelemetryExportDestinationsCreateOutput:
    object: str
    id: str
    organization_id: str
    provider: str
    name: str
    status: str
    config: Dict[str, Any]
    health: DashboardOrganizationsTelemetryExportDestinationsCreateOutputHealth
    source_kinds: List[str]
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    audit_log_stream_id: Optional[str] = None


class mapDashboardOrganizationsTelemetryExportDestinationsCreateOutputHealth:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsCreateOutputHealth:
        return DashboardOrganizationsTelemetryExportDestinationsCreateOutputHealth(
        status=data.get('status'),
        last_error_message=data.get('last_error_message'),
        last_error_at=datetime.fromisoformat(data.get('last_error_at').replace('Z', '+00:00')) if data.get('last_error_at') else None,
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsCreateOutputHealth, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportDestinationsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsCreateOutput:
        return DashboardOrganizationsTelemetryExportDestinationsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        organization_id=data.get('organization_id'),
        provider=data.get('provider'),
        name=data.get('name'),
        description=data.get('description'),
        status=data.get('status'),
        config=data.get('config'),
        health=mapDashboardOrganizationsTelemetryExportDestinationsCreateOutputHealth.from_dict(data.get('health')) if data.get('health') else None,
        source_kinds=data.get('source_kinds', []),
        audit_log_stream_id=data.get('audit_log_stream_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardOrganizationsTelemetryExportDestinationsCreateBody:
    provider: str
    name: str
    config: Dict[str, Any]
    description: Optional[str] = None
    status: Optional[str] = None


class mapDashboardOrganizationsTelemetryExportDestinationsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsCreateBody:
        return DashboardOrganizationsTelemetryExportDestinationsCreateBody(
        provider=data.get('provider'),
        name=data.get('name'),
        description=data.get('description'),
        status=data.get('status'),
        config=data.get('config')
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

