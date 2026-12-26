from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsPortalsListOutputItemsPortal:
    id: str
    name: str
    slug: str
@dataclass
class ManagementInstanceConnectorsPortalsListOutputItemsListing:
    id: str
    name: str
    is_discoverable: bool
@dataclass
class ManagementInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup:
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsPortalsListOutputItemsAccess:
    id: str
    origin: str
    consumer_group: ManagementInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup
@dataclass
class ManagementInstanceConnectorsPortalsListOutputItems:
    object: str
    id: str
    connector_id: str
    portal: ManagementInstanceConnectorsPortalsListOutputItemsPortal
    listing: ManagementInstanceConnectorsPortalsListOutputItemsListing
    access: List[ManagementInstanceConnectorsPortalsListOutputItemsAccess]
    connections_count: float
@dataclass
class ManagementInstanceConnectorsPortalsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsPortalsListOutput:
    object: str
    items: List[ManagementInstanceConnectorsPortalsListOutputItems]
    pagination: ManagementInstanceConnectorsPortalsListOutputPagination


class mapManagementInstanceConnectorsPortalsListOutputItemsPortal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListOutputItemsPortal:
        return ManagementInstanceConnectorsPortalsListOutputItemsPortal(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListOutputItemsPortal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPortalsListOutputItemsListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListOutputItemsListing:
        return ManagementInstanceConnectorsPortalsListOutputItemsListing(
        id=data.get('id'),
        name=data.get('name'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListOutputItemsListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup:
        return ManagementInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPortalsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListOutputItemsAccess:
        return ManagementInstanceConnectorsPortalsListOutputItemsAccess(
        id=data.get('id'),
        origin=data.get('origin'),
        consumer_group=mapManagementInstanceConnectorsPortalsListOutputItemsAccessConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPortalsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListOutputItems:
        return ManagementInstanceConnectorsPortalsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        portal=mapManagementInstanceConnectorsPortalsListOutputItemsPortal.from_dict(data.get('portal')) if data.get('portal') else None,
        listing=mapManagementInstanceConnectorsPortalsListOutputItemsListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=[mapManagementInstanceConnectorsPortalsListOutputItemsAccess.from_dict(item) for item in data.get('access', []) if item],
        connections_count=data.get('connections_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPortalsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListOutputPagination:
        return ManagementInstanceConnectorsPortalsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPortalsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListOutput:
        return ManagementInstanceConnectorsPortalsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsPortalsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsPortalsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsPortalsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceConnectorsPortalsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPortalsListQuery:
        return ManagementInstanceConnectorsPortalsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPortalsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

