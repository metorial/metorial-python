from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ConnectorsPersonalConnectionGrantsListOutputItems:
    object: str
    id: str
    connector_id: str
    consumer_group: ConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile] = None
@dataclass
class ConnectorsPersonalConnectionGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectorsPersonalConnectionGrantsListOutput:
    object: str
    items: List[ConnectorsPersonalConnectionGrantsListOutputItems]
    pagination: ConnectorsPersonalConnectionGrantsListOutputPagination


class mapConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup:
        return ConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile:
        return ConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsListOutputItems:
        return ConnectorsPersonalConnectionGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsListOutputPagination:
        return ConnectorsPersonalConnectionGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsListOutput:
        return ConnectorsPersonalConnectionGrantsListOutput(
        object=data.get('object'),
        items=[mapConnectorsPersonalConnectionGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectorsPersonalConnectionGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsPersonalConnectionGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConnectorsPersonalConnectionGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsListQuery:
        return ConnectorsPersonalConnectionGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

