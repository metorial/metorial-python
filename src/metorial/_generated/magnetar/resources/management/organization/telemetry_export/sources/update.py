from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementOrganizationTelemetryExportSourcesUpdateOutputFilter:
    project_ids: List[str]
    instance_ids: List[str]
    types: List[str]
@dataclass
class ManagementOrganizationTelemetryExportSourcesUpdateOutputOptions:
    include_tool_name: Optional[bool] = None
    include_input: Optional[bool] = None
    include_output: Optional[bool] = None
    include_error_details: Optional[bool] = None
    include_content: Optional[bool] = None
    include_metadata: Optional[bool] = None
    include_cost: Optional[bool] = None
    include_identity: Optional[bool] = None
    include_session_context: Optional[bool] = None
@dataclass
class ManagementOrganizationTelemetryExportSourcesUpdateOutputDeliveryGuarantees:
    project_id: str
    project_name: str
    data_retention_level: str
    delivery: str
@dataclass
class ManagementOrganizationTelemetryExportSourcesUpdateOutputTargets:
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
class ManagementOrganizationTelemetryExportSourcesUpdateOutput:
    object: str
    kind: str
    organization_id: str
    name: str
    description: str
    available: bool
    signals: List[str]
    status: str
    filter: ManagementOrganizationTelemetryExportSourcesUpdateOutputFilter
    delivery_guarantees: List[ManagementOrganizationTelemetryExportSourcesUpdateOutputDeliveryGuarantees]
    destination_ids: List[str]
    targets: List[ManagementOrganizationTelemetryExportSourcesUpdateOutputTargets]
    options: Optional[ManagementOrganizationTelemetryExportSourcesUpdateOutputOptions] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class mapManagementOrganizationTelemetryExportSourcesUpdateOutputFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateOutputFilter:
        return ManagementOrganizationTelemetryExportSourcesUpdateOutputFilter(
        project_ids=data.get('project_ids', []),
        instance_ids=data.get('instance_ids', []),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateOutputFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportSourcesUpdateOutputOptions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateOutputOptions:
        return ManagementOrganizationTelemetryExportSourcesUpdateOutputOptions(
        include_tool_name=data.get('include_tool_name'),
        include_input=data.get('include_input'),
        include_output=data.get('include_output'),
        include_error_details=data.get('include_error_details'),
        include_content=data.get('include_content'),
        include_metadata=data.get('include_metadata'),
        include_cost=data.get('include_cost'),
        include_identity=data.get('include_identity'),
        include_session_context=data.get('include_session_context')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateOutputOptions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportSourcesUpdateOutputDeliveryGuarantees:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateOutputDeliveryGuarantees:
        return ManagementOrganizationTelemetryExportSourcesUpdateOutputDeliveryGuarantees(
        project_id=data.get('project_id'),
        project_name=data.get('project_name'),
        data_retention_level=data.get('data_retention_level'),
        delivery=data.get('delivery')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateOutputDeliveryGuarantees, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportSourcesUpdateOutputTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateOutputTargets:
        return ManagementOrganizationTelemetryExportSourcesUpdateOutputTargets(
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
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateOutputTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportSourcesUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateOutput:
        return ManagementOrganizationTelemetryExportSourcesUpdateOutput(
        object=data.get('object'),
        kind=data.get('kind'),
        organization_id=data.get('organization_id'),
        name=data.get('name'),
        description=data.get('description'),
        available=data.get('available'),
        signals=data.get('signals', []),
        status=data.get('status'),
        filter=mapManagementOrganizationTelemetryExportSourcesUpdateOutputFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        options=mapManagementOrganizationTelemetryExportSourcesUpdateOutputOptions.from_dict(data.get('options')) if data.get('options') else None,
        delivery_guarantees=[mapManagementOrganizationTelemetryExportSourcesUpdateOutputDeliveryGuarantees.from_dict(item) for item in data.get('delivery_guarantees', []) if item],
        destination_ids=data.get('destination_ids', []),
        targets=[mapManagementOrganizationTelemetryExportSourcesUpdateOutputTargets.from_dict(item) for item in data.get('targets', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementOrganizationTelemetryExportSourcesUpdateBodyFilter:
    project_ids: Optional[List[str]] = None
    instance_ids: Optional[List[str]] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementOrganizationTelemetryExportSourcesUpdateBodyOptions:
    include_tool_name: Optional[bool] = None
    include_input: Optional[bool] = None
    include_output: Optional[bool] = None
    include_error_details: Optional[bool] = None
    include_content: Optional[bool] = None
    include_metadata: Optional[bool] = None
    include_cost: Optional[bool] = None
    include_identity: Optional[bool] = None
    include_session_context: Optional[bool] = None
@dataclass
class ManagementOrganizationTelemetryExportSourcesUpdateBody:
    status: Optional[str] = None
    filter: Optional[ManagementOrganizationTelemetryExportSourcesUpdateBodyFilter] = None
    options: Optional[ManagementOrganizationTelemetryExportSourcesUpdateBodyOptions] = None
    destination_ids: Optional[List[str]] = None


class mapManagementOrganizationTelemetryExportSourcesUpdateBodyFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateBodyFilter:
        return ManagementOrganizationTelemetryExportSourcesUpdateBodyFilter(
        project_ids=data.get('project_ids', []),
        instance_ids=data.get('instance_ids', []),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateBodyFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportSourcesUpdateBodyOptions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateBodyOptions:
        return ManagementOrganizationTelemetryExportSourcesUpdateBodyOptions(
        include_tool_name=data.get('include_tool_name'),
        include_input=data.get('include_input'),
        include_output=data.get('include_output'),
        include_error_details=data.get('include_error_details'),
        include_content=data.get('include_content'),
        include_metadata=data.get('include_metadata'),
        include_cost=data.get('include_cost'),
        include_identity=data.get('include_identity'),
        include_session_context=data.get('include_session_context')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateBodyOptions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportSourcesUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportSourcesUpdateBody:
        return ManagementOrganizationTelemetryExportSourcesUpdateBody(
        status=data.get('status'),
        filter=mapManagementOrganizationTelemetryExportSourcesUpdateBodyFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        options=mapManagementOrganizationTelemetryExportSourcesUpdateBodyOptions.from_dict(data.get('options')) if data.get('options') else None,
        destination_ids=data.get('destination_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportSourcesUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

