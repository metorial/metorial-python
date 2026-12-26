from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsPortalsListOutputItemsPortal:
    id: str
    name: str
    slug: str
@dataclass
class ConnectorsPortalsListOutputItemsListing:
    id: str
    name: str
    is_discoverable: bool
@dataclass
class ConnectorsPortalsListOutputItemsAccessConsumerGroup:
    id: str
    name: str
@dataclass
class ConnectorsPortalsListOutputItemsAccess:
    id: str
    origin: str
    consumer_group: ConnectorsPortalsListOutputItemsAccessConsumerGroup
@dataclass
class ConnectorsPortalsListOutputItems:
    object: str
    id: str
    connector_id: str
    portal: ConnectorsPortalsListOutputItemsPortal
    listing: ConnectorsPortalsListOutputItemsListing
    access: List[ConnectorsPortalsListOutputItemsAccess]
    connections_count: float
@dataclass
class ConnectorsPortalsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectorsPortalsListOutput:
    object: str
    items: List[ConnectorsPortalsListOutputItems]
    pagination: ConnectorsPortalsListOutputPagination


class mapConnectorsPortalsListOutputItemsPortal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListOutputItemsPortal:
        return ConnectorsPortalsListOutputItemsPortal(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListOutputItemsPortal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPortalsListOutputItemsListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListOutputItemsListing:
        return ConnectorsPortalsListOutputItemsListing(
        id=data.get('id'),
        name=data.get('name'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListOutputItemsListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPortalsListOutputItemsAccessConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListOutputItemsAccessConsumerGroup:
        return ConnectorsPortalsListOutputItemsAccessConsumerGroup(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListOutputItemsAccessConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPortalsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListOutputItemsAccess:
        return ConnectorsPortalsListOutputItemsAccess(
        id=data.get('id'),
        origin=data.get('origin'),
        consumer_group=mapConnectorsPortalsListOutputItemsAccessConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPortalsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListOutputItems:
        return ConnectorsPortalsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        portal=mapConnectorsPortalsListOutputItemsPortal.from_dict(data.get('portal')) if data.get('portal') else None,
        listing=mapConnectorsPortalsListOutputItemsListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=[mapConnectorsPortalsListOutputItemsAccess.from_dict(item) for item in data.get('access', []) if item],
        connections_count=data.get('connections_count')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPortalsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListOutputPagination:
        return ConnectorsPortalsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPortalsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListOutput:
        return ConnectorsPortalsListOutput(
        object=data.get('object'),
        items=[mapConnectorsPortalsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectorsPortalsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsPortalsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConnectorsPortalsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPortalsListQuery:
        return ConnectorsPortalsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPortalsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

