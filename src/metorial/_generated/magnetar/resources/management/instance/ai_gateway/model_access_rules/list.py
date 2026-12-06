from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListOutputItemsRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListOutputItemsToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListOutputItemsTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListOutputItems:
    object: str
    id: str
    scope: str
    ruleset: ManagementInstanceAiGatewayModelAccessRulesListOutputItemsRuleset
    target: ManagementInstanceAiGatewayModelAccessRulesListOutputItemsTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[ManagementInstanceAiGatewayModelAccessRulesListOutputItemsToken] = None
    consumer: Optional[ManagementInstanceAiGatewayModelAccessRulesListOutputItemsConsumer] = None
    note: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListOutput:
    object: str
    items: List[ManagementInstanceAiGatewayModelAccessRulesListOutputItems]
    pagination: ManagementInstanceAiGatewayModelAccessRulesListOutputPagination


class mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListOutputItemsRuleset:
        return ManagementInstanceAiGatewayModelAccessRulesListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListOutputItemsToken:
        return ManagementInstanceAiGatewayModelAccessRulesListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListOutputItemsConsumer:
        return ManagementInstanceAiGatewayModelAccessRulesListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListOutputItemsTarget:
        return ManagementInstanceAiGatewayModelAccessRulesListOutputItemsTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListOutputItemsTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListOutputItems:
        return ManagementInstanceAiGatewayModelAccessRulesListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapManagementInstanceAiGatewayModelAccessRulesListOutputItemsTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListOutputPagination:
        return ManagementInstanceAiGatewayModelAccessRulesListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListOutput:
        return ManagementInstanceAiGatewayModelAccessRulesListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayModelAccessRulesListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayModelAccessRulesListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesListQuery:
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


class mapManagementInstanceAiGatewayModelAccessRulesListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesListQuery:
        return ManagementInstanceAiGatewayModelAccessRulesListQuery(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

