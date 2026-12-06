from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementOrganizationTelemetryExportDestinationsEventsListOutputItems:
    object: str
    id: str
    destination_id: str
    type: str
    created_at: datetime
    message: Optional[str] = None
    details: Optional[Dict[str, Any]] = None
    source_kind: Optional[str] = None
@dataclass
class ManagementOrganizationTelemetryExportDestinationsEventsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementOrganizationTelemetryExportDestinationsEventsListOutput:
    object: str
    items: List[ManagementOrganizationTelemetryExportDestinationsEventsListOutputItems]
    pagination: ManagementOrganizationTelemetryExportDestinationsEventsListOutputPagination


class mapManagementOrganizationTelemetryExportDestinationsEventsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsEventsListOutputItems:
        return ManagementOrganizationTelemetryExportDestinationsEventsListOutputItems(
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
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsEventsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportDestinationsEventsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsEventsListOutputPagination:
        return ManagementOrganizationTelemetryExportDestinationsEventsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsEventsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportDestinationsEventsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsEventsListOutput:
        return ManagementOrganizationTelemetryExportDestinationsEventsListOutput(
        object=data.get('object'),
        items=[mapManagementOrganizationTelemetryExportDestinationsEventsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementOrganizationTelemetryExportDestinationsEventsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsEventsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementOrganizationTelemetryExportDestinationsEventsListQuery:
    before: Optional[str] = None


class mapManagementOrganizationTelemetryExportDestinationsEventsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsEventsListQuery:
        return ManagementOrganizationTelemetryExportDestinationsEventsListQuery(
        before=data.get('before')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsEventsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

