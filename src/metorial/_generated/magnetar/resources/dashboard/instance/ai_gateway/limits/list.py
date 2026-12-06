from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayLimitsListOutputItemsRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayLimitsListOutputItemsToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayLimitsListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayLimitsListOutputItems:
    object: str
    id: str
    scope: str
    ruleset: DashboardInstanceAiGatewayLimitsListOutputItemsRuleset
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
    token: Optional[DashboardInstanceAiGatewayLimitsListOutputItemsToken] = None
    consumer: Optional[DashboardInstanceAiGatewayLimitsListOutputItemsConsumer] = None
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiGatewayLimitsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayLimitsListOutput:
    object: str
    items: List[DashboardInstanceAiGatewayLimitsListOutputItems]
    pagination: DashboardInstanceAiGatewayLimitsListOutputPagination


class mapDashboardInstanceAiGatewayLimitsListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitsListOutputItemsRuleset:
        return DashboardInstanceAiGatewayLimitsListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitsListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitsListOutputItemsToken:
        return DashboardInstanceAiGatewayLimitsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitsListOutputItemsConsumer:
        return DashboardInstanceAiGatewayLimitsListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitsListOutputItems:
        return DashboardInstanceAiGatewayLimitsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        ruleset=mapDashboardInstanceAiGatewayLimitsListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapDashboardInstanceAiGatewayLimitsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayLimitsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitsListOutputPagination:
        return DashboardInstanceAiGatewayLimitsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitsListOutput:
        return DashboardInstanceAiGatewayLimitsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayLimitsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayLimitsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayLimitsListQuery:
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


class mapDashboardInstanceAiGatewayLimitsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitsListQuery:
        return DashboardInstanceAiGatewayLimitsListQuery(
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
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

