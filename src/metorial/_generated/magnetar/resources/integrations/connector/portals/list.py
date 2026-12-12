from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class IntegrationsConnectorPortalsListOutputItemsPortal:
    id: str
    name: str
    slug: str
@dataclass
class IntegrationsConnectorPortalsListOutputItemsListing:
    id: str
    name: str
    is_discoverable: bool
@dataclass
class IntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
    id: str
    name: str
@dataclass
class IntegrationsConnectorPortalsListOutputItemsAccess:
    id: str
    consumer_group: IntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup
@dataclass
class IntegrationsConnectorPortalsListOutputItems:
    object: str
    id: str
    portal: IntegrationsConnectorPortalsListOutputItemsPortal
    listing: IntegrationsConnectorPortalsListOutputItemsListing
    access: List[IntegrationsConnectorPortalsListOutputItemsAccess]
    connections_count: float
@dataclass
class IntegrationsConnectorPortalsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class IntegrationsConnectorPortalsListOutput:
    object: str
    items: List[IntegrationsConnectorPortalsListOutputItems]
    pagination: IntegrationsConnectorPortalsListOutputPagination


class mapIntegrationsConnectorPortalsListOutputItemsPortal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListOutputItemsPortal:
        return IntegrationsConnectorPortalsListOutputItemsPortal(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListOutputItemsPortal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsConnectorPortalsListOutputItemsListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListOutputItemsListing:
        return IntegrationsConnectorPortalsListOutputItemsListing(
        id=data.get('id'),
        name=data.get('name'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListOutputItemsListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup:
        return IntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsConnectorPortalsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListOutputItemsAccess:
        return IntegrationsConnectorPortalsListOutputItemsAccess(
        id=data.get('id'),
        consumer_group=mapIntegrationsConnectorPortalsListOutputItemsAccessConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsConnectorPortalsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListOutputItems:
        return IntegrationsConnectorPortalsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        portal=mapIntegrationsConnectorPortalsListOutputItemsPortal.from_dict(data.get('portal')) if data.get('portal') else None,
        listing=mapIntegrationsConnectorPortalsListOutputItemsListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=[mapIntegrationsConnectorPortalsListOutputItemsAccess.from_dict(item) for item in data.get('access', []) if item],
        connections_count=data.get('connections_count')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsConnectorPortalsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListOutputPagination:
        return IntegrationsConnectorPortalsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsConnectorPortalsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListOutput:
        return IntegrationsConnectorPortalsListOutput(
        object=data.get('object'),
        items=[mapIntegrationsConnectorPortalsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapIntegrationsConnectorPortalsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class IntegrationsConnectorPortalsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapIntegrationsConnectorPortalsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorPortalsListQuery:
        return IntegrationsConnectorPortalsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorPortalsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

