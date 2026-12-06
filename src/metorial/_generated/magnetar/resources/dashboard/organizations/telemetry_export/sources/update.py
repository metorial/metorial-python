from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardOrganizationsTelemetryExportSourcesUpdateOutputFilter:
    project_ids: List[str]
    instance_ids: List[str]
    types: List[str]
@dataclass
class DashboardOrganizationsTelemetryExportSourcesUpdateOutputTargets:
    object: str
    source_kind: str
    health: str
    pending_batch_count: float
    delivered_record_count: float
    dropped_record_count: float
    consecutive_error_count: float
    created_at: datetime
    destination_id: Optional[str] = None
    last_error_message: Optional[str] = None
    last_error_code: Optional[str] = None
    last_error_at: Optional[datetime] = None
    failing_since: Optional[datetime] = None
    paused_at: Optional[datetime] = None
    next_attempt_at: Optional[datetime] = None
    last_delivered_at: Optional[datetime] = None
@dataclass
class DashboardOrganizationsTelemetryExportSourcesUpdateOutput:
    object: str
    kind: str
    organization_id: str
    name: str
    description: str
    available: bool
    signals: List[str]
    status: str
    filter: DashboardOrganizationsTelemetryExportSourcesUpdateOutputFilter
    destination_ids: List[str]
    targets: List[DashboardOrganizationsTelemetryExportSourcesUpdateOutputTargets]
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class mapDashboardOrganizationsTelemetryExportSourcesUpdateOutputFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportSourcesUpdateOutputFilter:
        return DashboardOrganizationsTelemetryExportSourcesUpdateOutputFilter(
        project_ids=data.get('project_ids', []),
        instance_ids=data.get('instance_ids', []),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportSourcesUpdateOutputFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportSourcesUpdateOutputTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportSourcesUpdateOutputTargets:
        return DashboardOrganizationsTelemetryExportSourcesUpdateOutputTargets(
        object=data.get('object'),
        destination_id=data.get('destination_id'),
        source_kind=data.get('source_kind'),
        health=data.get('health'),
        pending_batch_count=data.get('pending_batch_count'),
        delivered_record_count=data.get('delivered_record_count'),
        dropped_record_count=data.get('dropped_record_count'),
        consecutive_error_count=data.get('consecutive_error_count'),
        last_error_message=data.get('last_error_message'),
        last_error_code=data.get('last_error_code'),
        last_error_at=datetime.fromisoformat(data.get('last_error_at').replace('Z', '+00:00')) if data.get('last_error_at') else None,
        failing_since=datetime.fromisoformat(data.get('failing_since').replace('Z', '+00:00')) if data.get('failing_since') else None,
        paused_at=datetime.fromisoformat(data.get('paused_at').replace('Z', '+00:00')) if data.get('paused_at') else None,
        next_attempt_at=datetime.fromisoformat(data.get('next_attempt_at').replace('Z', '+00:00')) if data.get('next_attempt_at') else None,
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportSourcesUpdateOutputTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportSourcesUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportSourcesUpdateOutput:
        return DashboardOrganizationsTelemetryExportSourcesUpdateOutput(
        object=data.get('object'),
        kind=data.get('kind'),
        organization_id=data.get('organization_id'),
        name=data.get('name'),
        description=data.get('description'),
        available=data.get('available'),
        signals=data.get('signals', []),
        status=data.get('status'),
        filter=mapDashboardOrganizationsTelemetryExportSourcesUpdateOutputFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        destination_ids=data.get('destination_ids', []),
        targets=[mapDashboardOrganizationsTelemetryExportSourcesUpdateOutputTargets.from_dict(item) for item in data.get('targets', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportSourcesUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardOrganizationsTelemetryExportSourcesUpdateBodyFilter:
    project_ids: Optional[List[str]] = None
    instance_ids: Optional[List[str]] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardOrganizationsTelemetryExportSourcesUpdateBody:
    status: Optional[str] = None
    filter: Optional[DashboardOrganizationsTelemetryExportSourcesUpdateBodyFilter] = None
    destination_ids: Optional[List[str]] = None


class mapDashboardOrganizationsTelemetryExportSourcesUpdateBodyFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportSourcesUpdateBodyFilter:
        return DashboardOrganizationsTelemetryExportSourcesUpdateBodyFilter(
        project_ids=data.get('project_ids', []),
        instance_ids=data.get('instance_ids', []),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportSourcesUpdateBodyFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportSourcesUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportSourcesUpdateBody:
        return DashboardOrganizationsTelemetryExportSourcesUpdateBody(
        status=data.get('status'),
        filter=mapDashboardOrganizationsTelemetryExportSourcesUpdateBodyFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        destination_ids=data.get('destination_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportSourcesUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

