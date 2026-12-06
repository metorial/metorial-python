from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutputItemsToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutputItemsLimit:
    id: str
    metric: str
    amount: float
    interval: str
    mode: str
    name: Optional[str] = None
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutputItemsRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutputItemsLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutputItems:
    object: str
    id: str
    scope: str
    limit: DashboardInstanceAiGatewayLimitAlertsListOutputItemsLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[DashboardInstanceAiGatewayLimitAlertsListOutputItemsRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[DashboardInstanceAiGatewayLimitAlertsListOutputItemsToken] = None
    consumer: Optional[DashboardInstanceAiGatewayLimitAlertsListOutputItemsConsumer] = None
    last_trigger: Optional[DashboardInstanceAiGatewayLimitAlertsListOutputItemsLastTrigger] = None
@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayLimitAlertsListOutput:
    object: str
    items: List[DashboardInstanceAiGatewayLimitAlertsListOutputItems]
    pagination: DashboardInstanceAiGatewayLimitAlertsListOutputPagination


class mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutputItemsToken:
        return DashboardInstanceAiGatewayLimitAlertsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutputItemsConsumer:
        return DashboardInstanceAiGatewayLimitAlertsListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutputItemsLimit:
        return DashboardInstanceAiGatewayLimitAlertsListOutputItemsLimit(
        id=data.get('id'),
        name=data.get('name'),
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutputItemsLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutputItemsRecipients:
        return DashboardInstanceAiGatewayLimitAlertsListOutputItemsRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutputItemsRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutputItemsLastTrigger:
        return DashboardInstanceAiGatewayLimitAlertsListOutputItemsLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutputItemsLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutputItems:
        return DashboardInstanceAiGatewayLimitAlertsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapDashboardInstanceAiGatewayLimitAlertsListOutputItemsLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutputPagination:
        return DashboardInstanceAiGatewayLimitAlertsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListOutput:
        return DashboardInstanceAiGatewayLimitAlertsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayLimitAlertsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayLimitAlertsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayLimitAlertsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    limit_id: Optional[Union[str, List[str]]] = None
    token_id: Optional[Union[str, List[str]]] = None
    consumer_id: Optional[Union[str, List[str]]] = None
    enabled: Optional[bool] = None
    member_id: Optional[Union[str, List[str]]] = None
    id: Optional[Union[str, List[str]]] = None


class mapDashboardInstanceAiGatewayLimitAlertsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsListQuery:
        return DashboardInstanceAiGatewayLimitAlertsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        limit_id=data.get('limit_id'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        enabled=data.get('enabled'),
        member_id=data.get('member_id'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

