from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItems:
    object: str
    id: str
    connector_id: str
    consumer_group: ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile] = None
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsListOutput:
    object: str
    items: List[ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItems]
    pagination: ManagementInstanceConnectorsPersonalConnectionGrantsListOutputPagination


class mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup:
        return ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile:
        return ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItems:
        return ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsListOutputPagination:
        return ManagementInstanceConnectorsPersonalConnectionGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsListOutput:
        return ManagementInstanceConnectorsPersonalConnectionGrantsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsPersonalConnectionGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceConnectorsPersonalConnectionGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsListQuery:
        return ManagementInstanceConnectorsPersonalConnectionGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

