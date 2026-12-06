from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayModelAccessRulesListOutputItemsRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesListOutputItemsToken:
    id: str
    name: str
@dataclass
class AiGatewayModelAccessRulesListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayModelAccessRulesListOutputItemsTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessRulesListOutputItems:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayModelAccessRulesListOutputItemsRuleset
    target: AiGatewayModelAccessRulesListOutputItemsTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[AiGatewayModelAccessRulesListOutputItemsToken] = None
    consumer: Optional[AiGatewayModelAccessRulesListOutputItemsConsumer] = None
    note: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesListOutput:
    object: str
    items: List[AiGatewayModelAccessRulesListOutputItems]
    pagination: AiGatewayModelAccessRulesListOutputPagination


class mapAiGatewayModelAccessRulesListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListOutputItemsRuleset:
        return AiGatewayModelAccessRulesListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListOutputItemsToken:
        return AiGatewayModelAccessRulesListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListOutputItemsConsumer:
        return AiGatewayModelAccessRulesListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesListOutputItemsTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListOutputItemsTarget:
        return AiGatewayModelAccessRulesListOutputItemsTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesListOutputItemsTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListOutputItems:
        return AiGatewayModelAccessRulesListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayModelAccessRulesListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayModelAccessRulesListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayModelAccessRulesListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapAiGatewayModelAccessRulesListOutputItemsTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListOutputPagination:
        return AiGatewayModelAccessRulesListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListOutput:
        return AiGatewayModelAccessRulesListOutput(
        object=data.get('object'),
        items=[mapAiGatewayModelAccessRulesListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayModelAccessRulesListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayModelAccessRulesListQuery:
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


class mapAiGatewayModelAccessRulesListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesListQuery:
        return AiGatewayModelAccessRulesListQuery(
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
    def to_dict(value: Union[AiGatewayModelAccessRulesListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

