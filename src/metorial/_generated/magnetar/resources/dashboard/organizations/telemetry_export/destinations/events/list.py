from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardOrganizationsTelemetryExportDestinationsEventsListOutputItems:
    object: str
    id: str
    destination_id: str
    type: str
    created_at: datetime
    message: Optional[str] = None
    details: Optional[Dict[str, Any]] = None
    source_kind: Optional[str] = None
@dataclass
class DashboardOrganizationsTelemetryExportDestinationsEventsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardOrganizationsTelemetryExportDestinationsEventsListOutput:
    object: str
    items: List[DashboardOrganizationsTelemetryExportDestinationsEventsListOutputItems]
    pagination: DashboardOrganizationsTelemetryExportDestinationsEventsListOutputPagination


class mapDashboardOrganizationsTelemetryExportDestinationsEventsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsEventsListOutputItems:
        return DashboardOrganizationsTelemetryExportDestinationsEventsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        destination_id=data.get('destination_id'),
        type=data.get('type'),
        message=data.get('message'),
        details=data.get('details'),
        source_kind=data.get('source_kind'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsEventsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportDestinationsEventsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsEventsListOutputPagination:
        return DashboardOrganizationsTelemetryExportDestinationsEventsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsEventsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportDestinationsEventsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsEventsListOutput:
        return DashboardOrganizationsTelemetryExportDestinationsEventsListOutput(
        object=data.get('object'),
        items=[mapDashboardOrganizationsTelemetryExportDestinationsEventsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardOrganizationsTelemetryExportDestinationsEventsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsEventsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardOrganizationsTelemetryExportDestinationsEventsListQuery:
    before: Optional[str] = None


class mapDashboardOrganizationsTelemetryExportDestinationsEventsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsEventsListQuery:
        return DashboardOrganizationsTelemetryExportDestinationsEventsListQuery(
        before=data.get('before')
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsEventsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

