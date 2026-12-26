from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerIntegrationsServiceAccountsListOutputItems:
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
class ConsumerIntegrationsServiceAccountsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerIntegrationsServiceAccountsListOutput:
    object: str
    items: List[ConsumerIntegrationsServiceAccountsListOutputItems]
    pagination: ConsumerIntegrationsServiceAccountsListOutputPagination


class mapConsumerIntegrationsServiceAccountsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerIntegrationsServiceAccountsListOutputItems:
        return ConsumerIntegrationsServiceAccountsListOutputItems(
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
    def to_dict(value: Union[ConsumerIntegrationsServiceAccountsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerIntegrationsServiceAccountsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerIntegrationsServiceAccountsListOutputPagination:
        return ConsumerIntegrationsServiceAccountsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerIntegrationsServiceAccountsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerIntegrationsServiceAccountsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerIntegrationsServiceAccountsListOutput:
        return ConsumerIntegrationsServiceAccountsListOutput(
        object=data.get('object'),
        items=[mapConsumerIntegrationsServiceAccountsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerIntegrationsServiceAccountsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerIntegrationsServiceAccountsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

