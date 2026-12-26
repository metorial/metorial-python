from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItems:
    object: str
    id: str
    service_account_id: str
    consumer_group: DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile] = None
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsListOutput:
    object: str
    items: List[DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItems]
    pagination: DashboardInstanceIntegrationsServiceAccountsGrantsListOutputPagination


class mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup:
        return DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile:
        return DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItems:
        return DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsListOutputPagination:
        return DashboardInstanceIntegrationsServiceAccountsGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsListOutput:
        return DashboardInstanceIntegrationsServiceAccountsGrantsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapDashboardInstanceIntegrationsServiceAccountsGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsListQuery:
        return DashboardInstanceIntegrationsServiceAccountsGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

