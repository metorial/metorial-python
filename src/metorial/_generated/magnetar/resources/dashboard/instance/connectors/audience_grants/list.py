from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsAudienceGrantsListOutputItemsAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsAudienceGrantsListOutputItems:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: DashboardInstanceConnectorsAudienceGrantsListOutputItemsAudience
    consumer_group: DashboardInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsAudienceGrantsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsAudienceGrantsListOutput:
    object: str
    items: List[DashboardInstanceConnectorsAudienceGrantsListOutputItems]
    pagination: DashboardInstanceConnectorsAudienceGrantsListOutputPagination


class mapDashboardInstanceConnectorsAudienceGrantsListOutputItemsAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsListOutputItemsAudience:
        return DashboardInstanceConnectorsAudienceGrantsListOutputItemsAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsListOutputItemsAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup:
        return DashboardInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsListOutputItems:
        return DashboardInstanceConnectorsAudienceGrantsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapDashboardInstanceConnectorsAudienceGrantsListOutputItemsAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapDashboardInstanceConnectorsAudienceGrantsListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsListOutputPagination:
        return DashboardInstanceConnectorsAudienceGrantsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsListOutput:
        return DashboardInstanceConnectorsAudienceGrantsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceConnectorsAudienceGrantsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceConnectorsAudienceGrantsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsAudienceGrantsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    audience_id: Optional[Union[str, List[str]]] = None


class mapDashboardInstanceConnectorsAudienceGrantsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsListQuery:
        return DashboardInstanceConnectorsAudienceGrantsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        audience_id=data.get('audience_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

