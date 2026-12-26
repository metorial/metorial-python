from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsAudienceGrantsListOutputItemsAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ConnectorsAudienceGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsAudienceGrantsListOutputItems:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ConnectorsAudienceGrantsListOutputItemsAudience
    consumer_group: ConnectorsAudienceGrantsListOutputItemsConsumerGroup
    created_at: datetime
@dataclass
class ConnectorsAudienceGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectorsAudienceGrantsListOutput:
    object: str
    items: List[ConnectorsAudienceGrantsListOutputItems]
    pagination: ConnectorsAudienceGrantsListOutputPagination


class mapConnectorsAudienceGrantsListOutputItemsAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsListOutputItemsAudience:
        return ConnectorsAudienceGrantsListOutputItemsAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsListOutputItemsAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsListOutputItemsConsumerGroup:
        return ConnectorsAudienceGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsListOutputItems:
        return ConnectorsAudienceGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapConnectorsAudienceGrantsListOutputItemsAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapConnectorsAudienceGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsListOutputPagination:
        return ConnectorsAudienceGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsListOutput:
        return ConnectorsAudienceGrantsListOutput(
        object=data.get('object'),
        items=[mapConnectorsAudienceGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectorsAudienceGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsAudienceGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    audience_id: Optional[Union[str, List[str]]] = None


class mapConnectorsAudienceGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsListQuery:
        return ConnectorsAudienceGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        audience_id=data.get('audience_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

