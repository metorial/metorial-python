from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayModelAccessRulesCreateOutputRulesRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesCreateOutputRulesToken:
    id: str
    name: str
@dataclass
class AiGatewayModelAccessRulesCreateOutputRulesConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayModelAccessRulesCreateOutputRulesTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessRulesCreateOutputRules:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayModelAccessRulesCreateOutputRulesRuleset
    target: AiGatewayModelAccessRulesCreateOutputRulesTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[AiGatewayModelAccessRulesCreateOutputRulesToken] = None
    consumer: Optional[AiGatewayModelAccessRulesCreateOutputRulesConsumer] = None
    note: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesCreateOutput:
    object: str
    created_count: float
    updated_count: float
    rules: List[AiGatewayModelAccessRulesCreateOutputRules]


class mapAiGatewayModelAccessRulesCreateOutputRulesRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateOutputRulesRuleset:
        return AiGatewayModelAccessRulesCreateOutputRulesRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateOutputRulesRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesCreateOutputRulesToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateOutputRulesToken:
        return AiGatewayModelAccessRulesCreateOutputRulesToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateOutputRulesToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesCreateOutputRulesConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateOutputRulesConsumer:
        return AiGatewayModelAccessRulesCreateOutputRulesConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateOutputRulesConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesCreateOutputRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateOutputRulesTarget:
        return AiGatewayModelAccessRulesCreateOutputRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateOutputRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesCreateOutputRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateOutputRules:
        return AiGatewayModelAccessRulesCreateOutputRules(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayModelAccessRulesCreateOutputRulesRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayModelAccessRulesCreateOutputRulesToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayModelAccessRulesCreateOutputRulesConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapAiGatewayModelAccessRulesCreateOutputRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateOutputRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateOutput:
        return AiGatewayModelAccessRulesCreateOutput(
        object=data.get('object'),
        created_count=data.get('created_count'),
        updated_count=data.get('updated_count'),
        rules=[mapAiGatewayModelAccessRulesCreateOutputRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayModelAccessRulesCreateBodyRulesTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessRulesCreateBodyRules:
    target: AiGatewayModelAccessRulesCreateBodyRulesTarget
    effect: str
    enforced: Optional[bool] = None
    note: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesCreateBody:
    scope: str
    rules: List[AiGatewayModelAccessRulesCreateBodyRules]
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    ruleset_id: Optional[str] = None


class mapAiGatewayModelAccessRulesCreateBodyRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateBodyRulesTarget:
        return AiGatewayModelAccessRulesCreateBodyRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateBodyRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesCreateBodyRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateBodyRules:
        return AiGatewayModelAccessRulesCreateBodyRules(
        target=mapAiGatewayModelAccessRulesCreateBodyRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateBodyRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesCreateBody:
        return AiGatewayModelAccessRulesCreateBody(
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        ruleset_id=data.get('ruleset_id'),
        rules=[mapAiGatewayModelAccessRulesCreateBodyRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

