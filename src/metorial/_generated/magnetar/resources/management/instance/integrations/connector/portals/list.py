from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListOutputItemsPortal:
    id: str
    name: str
    slug: str
@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListOutputItemsListing:
    id: str
    name: str
    is_discoverable: bool
@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
    id: str
    name: str
@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccess:
    id: str
    consumer_group: ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup
@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListOutputItems:
    object: str
    id: str
    portal: ManagementInstanceIntegrationsConnectorPortalsListOutputItemsPortal
    listing: ManagementInstanceIntegrationsConnectorPortalsListOutputItemsListing
    access: List[ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccess]
    connections_count: float
@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListOutput:
    object: str
    items: List[ManagementInstanceIntegrationsConnectorPortalsListOutputItems]
    pagination: ManagementInstanceIntegrationsConnectorPortalsListOutputPagination


class mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsPortal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListOutputItemsPortal:
        return ManagementInstanceIntegrationsConnectorPortalsListOutputItemsPortal(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListOutputItemsPortal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListOutputItemsListing:
        return ManagementInstanceIntegrationsConnectorPortalsListOutputItemsListing(
        id=data.get('id'),
        name=data.get('name'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListOutputItemsListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
        return ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccess:
        return ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccess(
        id=data.get('id'),
        consumer_group=mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsConnectorPortalsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListOutputItems:
        return ManagementInstanceIntegrationsConnectorPortalsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        portal=mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsPortal.from_dict(data.get('portal')) if data.get('portal') else None,
        listing=mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=[mapManagementInstanceIntegrationsConnectorPortalsListOutputItemsAccess.from_dict(item) for item in data.get('access', []) if item],
        connections_count=data.get('connections_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsConnectorPortalsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListOutputPagination:
        return ManagementInstanceIntegrationsConnectorPortalsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsConnectorPortalsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListOutput:
        return ManagementInstanceIntegrationsConnectorPortalsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceIntegrationsConnectorPortalsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceIntegrationsConnectorPortalsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceIntegrationsConnectorPortalsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceIntegrationsConnectorPortalsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsConnectorPortalsListQuery:
        return ManagementInstanceIntegrationsConnectorPortalsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsConnectorPortalsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

