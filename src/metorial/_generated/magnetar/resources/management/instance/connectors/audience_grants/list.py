from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsAudienceGrantsListOutputItemsAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsAudienceGrantsListOutputItems:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ManagementInstanceConnectorsAudienceGrantsListOutputItemsAudience
    consumer_group: ManagementInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsAudienceGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsAudienceGrantsListOutput:
    object: str
    items: List[ManagementInstanceConnectorsAudienceGrantsListOutputItems]
    pagination: ManagementInstanceConnectorsAudienceGrantsListOutputPagination


class mapManagementInstanceConnectorsAudienceGrantsListOutputItemsAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsListOutputItemsAudience:
        return ManagementInstanceConnectorsAudienceGrantsListOutputItemsAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsListOutputItemsAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup:
        return ManagementInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsListOutputItems:
        return ManagementInstanceConnectorsAudienceGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapManagementInstanceConnectorsAudienceGrantsListOutputItemsAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapManagementInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsListOutputPagination:
        return ManagementInstanceConnectorsAudienceGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsListOutput:
        return ManagementInstanceConnectorsAudienceGrantsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsAudienceGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsAudienceGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsAudienceGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    audience_id: Optional[Union[str, List[str]]] = None


class mapManagementInstanceConnectorsAudienceGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsListQuery:
        return ManagementInstanceConnectorsAudienceGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        audience_id=data.get('audience_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

