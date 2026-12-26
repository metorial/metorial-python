from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsPortalsListOutputItemsPortal:
    id: str
    name: str
    slug: str
@dataclass
class DashboardInstanceConnectorsPortalsListOutputItemsListing:
    id: str
    name: str
    is_discoverable: bool
@dataclass
class DashboardInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup:
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsPortalsListOutputItemsAccess:
    id: str
    origin: str
    consumer_group: DashboardInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup
@dataclass
class DashboardInstanceConnectorsPortalsListOutputItems:
    object: str
    id: str
    connector_id: str
    portal: DashboardInstanceConnectorsPortalsListOutputItemsPortal
    listing: DashboardInstanceConnectorsPortalsListOutputItemsListing
    access: List[DashboardInstanceConnectorsPortalsListOutputItemsAccess]
    connections_count: float
@dataclass
class DashboardInstanceConnectorsPortalsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsPortalsListOutput:
    object: str
    items: List[DashboardInstanceConnectorsPortalsListOutputItems]
    pagination: DashboardInstanceConnectorsPortalsListOutputPagination


class mapDashboardInstanceConnectorsPortalsListOutputItemsPortal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListOutputItemsPortal:
        return DashboardInstanceConnectorsPortalsListOutputItemsPortal(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListOutputItemsPortal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPortalsListOutputItemsListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListOutputItemsListing:
        return DashboardInstanceConnectorsPortalsListOutputItemsListing(
        id=data.get('id'),
        name=data.get('name'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListOutputItemsListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup:
        return DashboardInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPortalsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListOutputItemsAccess:
        return DashboardInstanceConnectorsPortalsListOutputItemsAccess(
        id=data.get('id'),
        origin=data.get('origin'),
        consumer_group=mapDashboardInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPortalsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListOutputItems:
        return DashboardInstanceConnectorsPortalsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        portal=mapDashboardInstanceConnectorsPortalsListOutputItemsPortal.from_dict(data.get('portal')) if data.get('portal') else None,
        listing=mapDashboardInstanceConnectorsPortalsListOutputItemsListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=[mapDashboardInstanceConnectorsPortalsListOutputItemsAccess.from_dict(item) for item in data.get('access', []) if item],
        connections_count=data.get('connections_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPortalsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListOutputPagination:
        return DashboardInstanceConnectorsPortalsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPortalsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListOutput:
        return DashboardInstanceConnectorsPortalsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceConnectorsPortalsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceConnectorsPortalsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsPortalsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapDashboardInstanceConnectorsPortalsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPortalsListQuery:
        return DashboardInstanceConnectorsPortalsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPortalsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

