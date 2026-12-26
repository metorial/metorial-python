from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsIntegrationsSetOutputIntegrations:
    object: str
    integration_id: str
    position: float
    name: Optional[str] = None
@dataclass
class ConnectorsIntegrationsSetOutputFlow:
    object: str
    mode: str
    has_unpublished_changes: bool
    id: Optional[str] = None
    current_version_id: Optional[str] = None
@dataclass
class ConnectorsIntegrationsSetOutput:
    object: str
    id: str
    status: str
    name: str
    metadata: Dict[str, Any]
    integrations: List[ConnectorsIntegrationsSetOutputIntegrations]
    allow_personal_connections: bool
    personal_connection_availability: str
    flow: ConnectorsIntegrationsSetOutputFlow
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None


class mapConnectorsIntegrationsSetOutputIntegrations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsIntegrationsSetOutputIntegrations:
        return ConnectorsIntegrationsSetOutputIntegrations(
        object=data.get('object'),
        integration_id=data.get('integration_id'),
        position=data.get('position'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsIntegrationsSetOutputIntegrations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsIntegrationsSetOutputFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsIntegrationsSetOutputFlow:
        return ConnectorsIntegrationsSetOutputFlow(
        object=data.get('object'),
        id=data.get('id'),
        mode=data.get('mode'),
        current_version_id=data.get('current_version_id'),
        has_unpublished_changes=data.get('has_unpublished_changes')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsIntegrationsSetOutputFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsIntegrationsSetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsIntegrationsSetOutput:
        return ConnectorsIntegrationsSetOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        metadata=data.get('metadata'),
        integration_id=data.get('integration_id'),
        integrations=[mapConnectorsIntegrationsSetOutputIntegrations.from_dict(item) for item in data.get('integrations', []) if item],
        allow_personal_connections=data.get('allow_personal_connections'),
        personal_connection_availability=data.get('personal_connection_availability'),
        flow=mapConnectorsIntegrationsSetOutputFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsIntegrationsSetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsIntegrationsSetBody:
    integration_ids: List[str]


class mapConnectorsIntegrationsSetBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsIntegrationsSetBody:
        return ConnectorsIntegrationsSetBody(
        integration_ids=data.get('integration_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsIntegrationsSetBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

