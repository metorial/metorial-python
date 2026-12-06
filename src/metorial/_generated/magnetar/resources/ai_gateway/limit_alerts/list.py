from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLimitAlertsListOutputItemsToken:
    id: str
    name: str
@dataclass
class AiGatewayLimitAlertsListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayLimitAlertsListOutputItemsLimit:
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
class AiGatewayLimitAlertsListOutputItemsRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class AiGatewayLimitAlertsListOutputItemsLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class AiGatewayLimitAlertsListOutputItems:
    object: str
    id: str
    scope: str
    limit: AiGatewayLimitAlertsListOutputItemsLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[AiGatewayLimitAlertsListOutputItemsRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[AiGatewayLimitAlertsListOutputItemsToken] = None
    consumer: Optional[AiGatewayLimitAlertsListOutputItemsConsumer] = None
    last_trigger: Optional[AiGatewayLimitAlertsListOutputItemsLastTrigger] = None
@dataclass
class AiGatewayLimitAlertsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayLimitAlertsListOutput:
    object: str
    items: List[AiGatewayLimitAlertsListOutputItems]
    pagination: AiGatewayLimitAlertsListOutputPagination


class mapAiGatewayLimitAlertsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutputItemsToken:
        return AiGatewayLimitAlertsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutputItemsConsumer:
        return AiGatewayLimitAlertsListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsListOutputItemsLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutputItemsLimit:
        return AiGatewayLimitAlertsListOutputItemsLimit(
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
    def to_dict(value: Union[AiGatewayLimitAlertsListOutputItemsLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsListOutputItemsRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutputItemsRecipients:
        return AiGatewayLimitAlertsListOutputItemsRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsListOutputItemsRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsListOutputItemsLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutputItemsLastTrigger:
        return AiGatewayLimitAlertsListOutputItemsLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsListOutputItemsLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutputItems:
        return AiGatewayLimitAlertsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapAiGatewayLimitAlertsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayLimitAlertsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapAiGatewayLimitAlertsListOutputItemsLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapAiGatewayLimitAlertsListOutputItemsRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapAiGatewayLimitAlertsListOutputItemsLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutputPagination:
        return AiGatewayLimitAlertsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListOutput:
        return AiGatewayLimitAlertsListOutput(
        object=data.get('object'),
        items=[mapAiGatewayLimitAlertsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayLimitAlertsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayLimitAlertsListQuery:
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


class mapAiGatewayLimitAlertsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsListQuery:
        return AiGatewayLimitAlertsListQuery(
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
    def to_dict(value: Union[AiGatewayLimitAlertsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

