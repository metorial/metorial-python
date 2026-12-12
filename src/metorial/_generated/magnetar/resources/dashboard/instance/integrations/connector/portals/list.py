from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListOutputItemsPortal:
    id: str
    name: str
    slug: str
@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListOutputItemsListing:
    id: str
    name: str
    is_discoverable: bool
@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
    id: str
    name: str
@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccess:
    id: str
    consumer_group: DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup
@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListOutputItems:
    object: str
    id: str
    portal: DashboardInstanceIntegrationsConnectorPortalsListOutputItemsPortal
    listing: DashboardInstanceIntegrationsConnectorPortalsListOutputItemsListing
    access: List[DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccess]
    connections_count: float
@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListOutput:
    object: str
    items: List[DashboardInstanceIntegrationsConnectorPortalsListOutputItems]
    pagination: DashboardInstanceIntegrationsConnectorPortalsListOutputPagination


class mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsPortal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListOutputItemsPortal:
        return DashboardInstanceIntegrationsConnectorPortalsListOutputItemsPortal(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListOutputItemsPortal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListOutputItemsListing:
        return DashboardInstanceIntegrationsConnectorPortalsListOutputItemsListing(
        id=data.get('id'),
        name=data.get('name'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListOutputItemsListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
        return DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccess:
        return DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccess(
        id=data.get('id'),
        consumer_group=mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsConnectorPortalsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListOutputItems:
        return DashboardInstanceIntegrationsConnectorPortalsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        portal=mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsPortal.from_dict(data.get('portal')) if data.get('portal') else None,
        listing=mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=[mapDashboardInstanceIntegrationsConnectorPortalsListOutputItemsAccess.from_dict(item) for item in data.get('access', []) if item],
        connections_count=data.get('connections_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsConnectorPortalsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListOutputPagination:
        return DashboardInstanceIntegrationsConnectorPortalsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsConnectorPortalsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListOutput:
        return DashboardInstanceIntegrationsConnectorPortalsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceIntegrationsConnectorPortalsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceIntegrationsConnectorPortalsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceIntegrationsConnectorPortalsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapDashboardInstanceIntegrationsConnectorPortalsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsConnectorPortalsListQuery:
        return DashboardInstanceIntegrationsConnectorPortalsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsConnectorPortalsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

