from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLimitsListOutputItemsRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayLimitsListOutputItemsToken:
    id: str
    name: str
@dataclass
class AiGatewayLimitsListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayLimitsListOutputItems:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayLimitsListOutputItemsRuleset
    metric: str
    amount: float
    interval: str
    mode: str
    pool: str
    enforced: bool
    alert_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[AiGatewayLimitsListOutputItemsToken] = None
    consumer: Optional[AiGatewayLimitsListOutputItemsConsumer] = None
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class AiGatewayLimitsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayLimitsListOutput:
    object: str
    items: List[AiGatewayLimitsListOutputItems]
    pagination: AiGatewayLimitsListOutputPagination


class mapAiGatewayLimitsListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsListOutputItemsRuleset:
        return AiGatewayLimitsListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsListOutputItemsToken:
        return AiGatewayLimitsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsListOutputItemsConsumer:
        return AiGatewayLimitsListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsListOutputItems:
        return AiGatewayLimitsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayLimitsListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayLimitsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayLimitsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode'),
        pool=data.get('pool'),
        enforced=data.get('enforced'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None,
        alert_count=data.get('alert_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsListOutputPagination:
        return AiGatewayLimitsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsListOutput:
        return AiGatewayLimitsListOutput(
        object=data.get('object'),
        items=[mapAiGatewayLimitsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayLimitsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayLimitsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    scope: Optional[str] = None
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    ruleset_id: Optional[str] = None
    metric: Optional[Union[str, List[str]]] = None
    mode: Optional[Union[str, List[str]]] = None
    pool: Optional[Union[str, List[str]]] = None
    id: Optional[Union[str, List[str]]] = None


class mapAiGatewayLimitsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsListQuery:
        return AiGatewayLimitsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        ruleset_id=data.get('ruleset_id'),
        metric=data.get('metric'),
        mode=data.get('mode'),
        pool=data.get('pool'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

