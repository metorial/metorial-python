from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsListOutputItemsIntegrations:
    object: str
    integration_id: str
    position: float
    name: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsListOutputItemsFlow:
    object: str
    mode: str
    has_unpublished_changes: bool
    id: Optional[str] = None
    current_version_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsListOutputItems:
    object: str
    id: str
    status: str
    name: str
    metadata: Dict[str, Any]
    integrations: List[ManagementInstanceConnectorsListOutputItemsIntegrations]
    allow_personal_connections: bool
    personal_connection_availability: str
    flow: ManagementInstanceConnectorsListOutputItemsFlow
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectorsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsListOutput:
    object: str
    items: List[ManagementInstanceConnectorsListOutputItems]
    pagination: ManagementInstanceConnectorsListOutputPagination


class mapManagementInstanceConnectorsListOutputItemsIntegrations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsListOutputItemsIntegrations:
        return ManagementInstanceConnectorsListOutputItemsIntegrations(
        object=data.get('object'),
        integration_id=data.get('integration_id'),
        position=data.get('position'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsListOutputItemsIntegrations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsListOutputItemsFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsListOutputItemsFlow:
        return ManagementInstanceConnectorsListOutputItemsFlow(
        object=data.get('object'),
        id=data.get('id'),
        mode=data.get('mode'),
        current_version_id=data.get('current_version_id'),
        has_unpublished_changes=data.get('has_unpublished_changes')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsListOutputItemsFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsListOutputItems:
        return ManagementInstanceConnectorsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        metadata=data.get('metadata'),
        integration_id=data.get('integration_id'),
        integrations=[mapManagementInstanceConnectorsListOutputItemsIntegrations.from_dict(item) for item in data.get('integrations', []) if item],
        allow_personal_connections=data.get('allow_personal_connections'),
        personal_connection_availability=data.get('personal_connection_availability'),
        flow=mapManagementInstanceConnectorsListOutputItemsFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsListOutputPagination:
        return ManagementInstanceConnectorsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsListOutput:
        return ManagementInstanceConnectorsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    integration_id: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None
    search: Optional[str] = None


class mapManagementInstanceConnectorsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsListQuery:
        return ManagementInstanceConnectorsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        integration_id=data.get('integration_id'),
        status=data.get('status'),
        search=data.get('search')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

