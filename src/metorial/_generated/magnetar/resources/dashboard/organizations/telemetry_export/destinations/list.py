from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardOrganizationsTelemetryExportDestinationsListOutputItemsHealth:
    status: str
    last_error_message: Optional[str] = None
    last_error_at: Optional[datetime] = None
    last_delivered_at: Optional[datetime] = None
@dataclass
class DashboardOrganizationsTelemetryExportDestinationsListOutputItems:
    object: str
    id: str
    organization_id: str
    provider: str
    name: str
    status: str
    config: Dict[str, Any]
    health: DashboardOrganizationsTelemetryExportDestinationsListOutputItemsHealth
    source_kinds: List[str]
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    audit_log_stream_id: Optional[str] = None
@dataclass
class DashboardOrganizationsTelemetryExportDestinationsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardOrganizationsTelemetryExportDestinationsListOutput:
    object: str
    items: List[DashboardOrganizationsTelemetryExportDestinationsListOutputItems]
    pagination: DashboardOrganizationsTelemetryExportDestinationsListOutputPagination


class mapDashboardOrganizationsTelemetryExportDestinationsListOutputItemsHealth:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsListOutputItemsHealth:
        return DashboardOrganizationsTelemetryExportDestinationsListOutputItemsHealth(
        status=data.get('status'),
        last_error_message=data.get('last_error_message'),
        last_error_at=datetime.fromisoformat(data.get('last_error_at').replace('Z', '+00:00')) if data.get('last_error_at') else None,
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsListOutputItemsHealth, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportDestinationsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsListOutputItems:
        return DashboardOrganizationsTelemetryExportDestinationsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        organization_id=data.get('organization_id'),
        provider=data.get('provider'),
        name=data.get('name'),
        description=data.get('description'),
        status=data.get('status'),
        config=data.get('config'),
        health=mapDashboardOrganizationsTelemetryExportDestinationsListOutputItemsHealth.from_dict(data.get('health')) if data.get('health') else None,
        source_kinds=data.get('source_kinds', []),
        audit_log_stream_id=data.get('audit_log_stream_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportDestinationsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsListOutputPagination:
        return DashboardOrganizationsTelemetryExportDestinationsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportDestinationsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsListOutput:
        return DashboardOrganizationsTelemetryExportDestinationsListOutput(
        object=data.get('object'),
        items=[mapDashboardOrganizationsTelemetryExportDestinationsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardOrganizationsTelemetryExportDestinationsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

