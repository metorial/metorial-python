from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsCreateOutputIntegrations:
    object: str
    integration_id: str
    position: float
    name: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsCreateOutputFlow:
    object: str
    mode: str
    has_unpublished_changes: bool
    id: Optional[str] = None
    current_version_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsCreateOutput:
    object: str
    id: str
    status: str
    name: str
    metadata: Dict[str, Any]
    integrations: List[DashboardInstanceConnectorsCreateOutputIntegrations]
    allow_personal_connections: bool
    personal_connection_availability: str
    flow: DashboardInstanceConnectorsCreateOutputFlow
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None


class mapDashboardInstanceConnectorsCreateOutputIntegrations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCreateOutputIntegrations:
        return DashboardInstanceConnectorsCreateOutputIntegrations(
        object=data.get('object'),
        integration_id=data.get('integration_id'),
        position=data.get('position'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCreateOutputIntegrations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsCreateOutputFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCreateOutputFlow:
        return DashboardInstanceConnectorsCreateOutputFlow(
        object=data.get('object'),
        id=data.get('id'),
        mode=data.get('mode'),
        current_version_id=data.get('current_version_id'),
        has_unpublished_changes=data.get('has_unpublished_changes')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCreateOutputFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCreateOutput:
        return DashboardInstanceConnectorsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        metadata=data.get('metadata'),
        integration_id=data.get('integration_id'),
        integrations=[mapDashboardInstanceConnectorsCreateOutputIntegrations.from_dict(item) for item in data.get('integrations', []) if item],
        allow_personal_connections=data.get('allow_personal_connections'),
        personal_connection_availability=data.get('personal_connection_availability'),
        flow=mapDashboardInstanceConnectorsCreateOutputFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsCreateBody:
    name: str
    integration_ids: List[str]
    description: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    allow_personal_connections: Optional[bool] = None
    personal_connection_availability: Optional[str] = None


class mapDashboardInstanceConnectorsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCreateBody:
        return DashboardInstanceConnectorsCreateBody(
        name=data.get('name'),
        description=data.get('description'),
        metadata=data.get('metadata'),
        integration_ids=data.get('integration_ids', []),
        allow_personal_connections=data.get('allow_personal_connections'),
        personal_connection_availability=data.get('personal_connection_availability')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

