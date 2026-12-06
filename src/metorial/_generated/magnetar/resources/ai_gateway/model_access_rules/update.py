from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayModelAccessRulesUpdateOutputRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesUpdateOutputToken:
    id: str
    name: str
@dataclass
class AiGatewayModelAccessRulesUpdateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayModelAccessRulesUpdateOutputTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessRulesUpdateOutput:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayModelAccessRulesUpdateOutputRuleset
    target: AiGatewayModelAccessRulesUpdateOutputTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[AiGatewayModelAccessRulesUpdateOutputToken] = None
    consumer: Optional[AiGatewayModelAccessRulesUpdateOutputConsumer] = None
    note: Optional[str] = None


class mapAiGatewayModelAccessRulesUpdateOutputRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesUpdateOutputRuleset:
        return AiGatewayModelAccessRulesUpdateOutputRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesUpdateOutputRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesUpdateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesUpdateOutputToken:
        return AiGatewayModelAccessRulesUpdateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesUpdateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesUpdateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesUpdateOutputConsumer:
        return AiGatewayModelAccessRulesUpdateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesUpdateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesUpdateOutputTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesUpdateOutputTarget:
        return AiGatewayModelAccessRulesUpdateOutputTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesUpdateOutputTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesUpdateOutput:
        return AiGatewayModelAccessRulesUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayModelAccessRulesUpdateOutputRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayModelAccessRulesUpdateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayModelAccessRulesUpdateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapAiGatewayModelAccessRulesUpdateOutputTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayModelAccessRulesUpdateBody:
    effect: Optional[str] = None
    enforced: Optional[bool] = None
    note: Optional[str] = None


class mapAiGatewayModelAccessRulesUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesUpdateBody:
        return AiGatewayModelAccessRulesUpdateBody(
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

