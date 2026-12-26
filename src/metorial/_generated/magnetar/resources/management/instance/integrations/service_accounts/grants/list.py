from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItems:
    object: str
    id: str
    service_account_id: str
    consumer_group: ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile] = None
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsListOutput:
    object: str
    items: List[ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItems]
    pagination: ManagementInstanceIntegrationsServiceAccountsGrantsListOutputPagination


class mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
        return ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
        return ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItems:
        return ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsListOutputPagination:
        return ManagementInstanceIntegrationsServiceAccountsGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsListOutput:
        return ManagementInstanceIntegrationsServiceAccountsGrantsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceIntegrationsServiceAccountsGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceIntegrationsServiceAccountsGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsListQuery:
        return ManagementInstanceIntegrationsServiceAccountsGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

