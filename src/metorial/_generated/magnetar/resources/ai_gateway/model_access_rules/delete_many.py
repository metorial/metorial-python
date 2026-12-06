from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesDeleteManyOutputRulesToken:
    id: str
    name: str
@dataclass
class AiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessRulesDeleteManyOutputRules:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayModelAccessRulesDeleteManyOutputRulesRuleset
    target: AiGatewayModelAccessRulesDeleteManyOutputRulesTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[AiGatewayModelAccessRulesDeleteManyOutputRulesToken] = None
    consumer: Optional[AiGatewayModelAccessRulesDeleteManyOutputRulesConsumer] = None
    note: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesDeleteManyOutput:
    object: str
    deleted_count: float
    rules: List[AiGatewayModelAccessRulesDeleteManyOutputRules]


class mapAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
        return AiGatewayModelAccessRulesDeleteManyOutputRulesRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteManyOutputRulesRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteManyOutputRulesToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteManyOutputRulesToken:
        return AiGatewayModelAccessRulesDeleteManyOutputRulesToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteManyOutputRulesToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
        return AiGatewayModelAccessRulesDeleteManyOutputRulesConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteManyOutputRulesConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
        return AiGatewayModelAccessRulesDeleteManyOutputRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteManyOutputRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteManyOutputRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteManyOutputRules:
        return AiGatewayModelAccessRulesDeleteManyOutputRules(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayModelAccessRulesDeleteManyOutputRulesToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapAiGatewayModelAccessRulesDeleteManyOutputRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteManyOutputRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteManyOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteManyOutput:
        return AiGatewayModelAccessRulesDeleteManyOutput(
        object=data.get('object'),
        deleted_count=data.get('deleted_count'),
        rules=[mapAiGatewayModelAccessRulesDeleteManyOutputRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteManyOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayModelAccessRulesDeleteManyBody:
    rule_ids: List[str]


class mapAiGatewayModelAccessRulesDeleteManyBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteManyBody:
        return AiGatewayModelAccessRulesDeleteManyBody(
        rule_ids=data.get('rule_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteManyBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

