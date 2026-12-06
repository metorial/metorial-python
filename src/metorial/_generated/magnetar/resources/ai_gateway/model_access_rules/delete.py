from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayModelAccessRulesDeleteOutputRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayModelAccessRulesDeleteOutputToken:
    id: str
    name: str
@dataclass
class AiGatewayModelAccessRulesDeleteOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayModelAccessRulesDeleteOutputTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessRulesDeleteOutput:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayModelAccessRulesDeleteOutputRuleset
    target: AiGatewayModelAccessRulesDeleteOutputTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[AiGatewayModelAccessRulesDeleteOutputToken] = None
    consumer: Optional[AiGatewayModelAccessRulesDeleteOutputConsumer] = None
    note: Optional[str] = None


class mapAiGatewayModelAccessRulesDeleteOutputRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteOutputRuleset:
        return AiGatewayModelAccessRulesDeleteOutputRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteOutputRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteOutputToken:
        return AiGatewayModelAccessRulesDeleteOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteOutputConsumer:
        return AiGatewayModelAccessRulesDeleteOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteOutputTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteOutputTarget:
        return AiGatewayModelAccessRulesDeleteOutputTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteOutputTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessRulesDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessRulesDeleteOutput:
        return AiGatewayModelAccessRulesDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayModelAccessRulesDeleteOutputRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayModelAccessRulesDeleteOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayModelAccessRulesDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapAiGatewayModelAccessRulesDeleteOutputTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessRulesDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

