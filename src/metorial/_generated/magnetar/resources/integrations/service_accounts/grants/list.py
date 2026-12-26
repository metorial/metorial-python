from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class IntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class IntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class IntegrationsServiceAccountsGrantsListOutputItems:
    object: str
    id: str
    service_account_id: str
    consumer_group: IntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[IntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile] = None
@dataclass
class IntegrationsServiceAccountsGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class IntegrationsServiceAccountsGrantsListOutput:
    object: str
    items: List[IntegrationsServiceAccountsGrantsListOutputItems]
    pagination: IntegrationsServiceAccountsGrantsListOutputPagination


class mapIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
        return IntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
        return IntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsListOutputItems:
        return IntegrationsServiceAccountsGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsListOutputPagination:
        return IntegrationsServiceAccountsGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsListOutput:
        return IntegrationsServiceAccountsGrantsListOutput(
        object=data.get('object'),
        items=[mapIntegrationsServiceAccountsGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapIntegrationsServiceAccountsGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class IntegrationsServiceAccountsGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapIntegrationsServiceAccountsGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsListQuery:
        return IntegrationsServiceAccountsGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

