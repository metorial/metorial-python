from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListOutputItemsRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListOutputItemsToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListOutputItemsTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListOutputItems:
    object: str
    id: str
    scope: str
    ruleset: DashboardInstanceAiGatewayModelAccessRulesListOutputItemsRuleset
    target: DashboardInstanceAiGatewayModelAccessRulesListOutputItemsTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[DashboardInstanceAiGatewayModelAccessRulesListOutputItemsToken] = None
    consumer: Optional[DashboardInstanceAiGatewayModelAccessRulesListOutputItemsConsumer] = None
    note: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListOutput:
    object: str
    items: List[DashboardInstanceAiGatewayModelAccessRulesListOutputItems]
    pagination: DashboardInstanceAiGatewayModelAccessRulesListOutputPagination


class mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListOutputItemsRuleset:
        return DashboardInstanceAiGatewayModelAccessRulesListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListOutputItemsToken:
        return DashboardInstanceAiGatewayModelAccessRulesListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListOutputItemsConsumer:
        return DashboardInstanceAiGatewayModelAccessRulesListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListOutputItemsTarget:
        return DashboardInstanceAiGatewayModelAccessRulesListOutputItemsTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListOutputItemsTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListOutputItems:
        return DashboardInstanceAiGatewayModelAccessRulesListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapDashboardInstanceAiGatewayModelAccessRulesListOutputItemsTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListOutputPagination:
        return DashboardInstanceAiGatewayModelAccessRulesListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListOutput:
        return DashboardInstanceAiGatewayModelAccessRulesListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayModelAccessRulesListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayModelAccessRulesListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayModelAccessRulesListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    scope: Optional[str] = None
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    ruleset_id: Optional[str] = None
    target_kind: Optional[Union[str, List[str]]] = None
    effect: Optional[Union[str, List[str]]] = None
    search: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None


class mapDashboardInstanceAiGatewayModelAccessRulesListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesListQuery:
        return DashboardInstanceAiGatewayModelAccessRulesListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        ruleset_id=data.get('ruleset_id'),
        target_kind=data.get('target_kind'),
        effect=data.get('effect'),
        search=data.get('search'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

