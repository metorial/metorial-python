from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayLimitAlertTriggersListOutputItems:
    object: str
    id: str
    metric: str
    threshold: float
    used: float
    amount: float
    enforced: bool
    window_start: datetime
    window_end: datetime
    notified: bool
    created_at: datetime
    limit_alert_id: Optional[str] = None
    delivered_at: Optional[datetime] = None
    delivery_error: Optional[str] = None
    recipient_count: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayLimitAlertTriggersListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayLimitAlertTriggersListOutput:
    object: str
    items: List[ManagementInstanceAiGatewayLimitAlertTriggersListOutputItems]
    pagination: ManagementInstanceAiGatewayLimitAlertTriggersListOutputPagination


class mapManagementInstanceAiGatewayLimitAlertTriggersListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertTriggersListOutputItems:
        return ManagementInstanceAiGatewayLimitAlertTriggersListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        metric=data.get('metric'),
        threshold=data.get('threshold'),
        used=data.get('used'),
        amount=data.get('amount'),
        enforced=data.get('enforced'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        window_end=datetime.fromisoformat(data.get('window_end').replace('Z', '+00:00')) if data.get('window_end') else None,
        notified=data.get('notified'),
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None,
        delivery_error=data.get('delivery_error'),
        recipient_count=data.get('recipient_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertTriggersListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertTriggersListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertTriggersListOutputPagination:
        return ManagementInstanceAiGatewayLimitAlertTriggersListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertTriggersListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertTriggersListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertTriggersListOutput:
        return ManagementInstanceAiGatewayLimitAlertTriggersListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayLimitAlertTriggersListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayLimitAlertTriggersListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertTriggersListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayLimitAlertTriggersListQueryCreatedAt:
    gt: Optional[datetime] = None
    lt: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayLimitAlertTriggersListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None
    limit_alert_id: Optional[Union[str, List[str]]] = None
    delivered: Optional[bool] = None
    created_at: Optional[ManagementInstanceAiGatewayLimitAlertTriggersListQueryCreatedAt] = None


class mapManagementInstanceAiGatewayLimitAlertTriggersListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertTriggersListQuery:
        return ManagementInstanceAiGatewayLimitAlertTriggersListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        delivered=data.get('delivered'),
        created_at=mapManagementInstanceAiGatewayLimitAlertTriggersListQueryCreatedAt.from_dict(data.get('created_at')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertTriggersListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

