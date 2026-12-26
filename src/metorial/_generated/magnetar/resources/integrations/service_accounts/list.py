from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class IntegrationsServiceAccountsListOutputItems:
    object: str
    id: str
    status: str
    auth_status: str
    name: str
    availability: str
    is_default: bool
    integration_id: str
    integration_instance_id: str
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    created_by_actor_id: Optional[str] = None
    archived_at: Optional[datetime] = None
@dataclass
class IntegrationsServiceAccountsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class IntegrationsServiceAccountsListOutput:
    object: str
    items: List[IntegrationsServiceAccountsListOutputItems]
    pagination: IntegrationsServiceAccountsListOutputPagination


class mapIntegrationsServiceAccountsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsListOutputItems:
        return IntegrationsServiceAccountsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        auth_status=data.get('auth_status'),
        name=data.get('name'),
        description=data.get('description'),
        availability=data.get('availability'),
        is_default=data.get('is_default'),
        integration_id=data.get('integration_id'),
        integration_instance_id=data.get('integration_instance_id'),
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsListOutputPagination:
        return IntegrationsServiceAccountsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsListOutput:
        return IntegrationsServiceAccountsListOutput(
        object=data.get('object'),
        items=[mapIntegrationsServiceAccountsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapIntegrationsServiceAccountsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class IntegrationsServiceAccountsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    status: Optional[Union[str, List[str]]] = None


class mapIntegrationsServiceAccountsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsListQuery:
        return IntegrationsServiceAccountsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

