from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesUpdateOutputRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesUpdateOutputToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesUpdateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesUpdateOutputTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesUpdateOutput:
    object: str
    id: str
    scope: str
    ruleset: ManagementInstanceAiGatewayModelAccessRulesUpdateOutputRuleset
    target: ManagementInstanceAiGatewayModelAccessRulesUpdateOutputTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[ManagementInstanceAiGatewayModelAccessRulesUpdateOutputToken] = None
    consumer: Optional[ManagementInstanceAiGatewayModelAccessRulesUpdateOutputConsumer] = None
    note: Optional[str] = None


class mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesUpdateOutputRuleset:
        return ManagementInstanceAiGatewayModelAccessRulesUpdateOutputRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesUpdateOutputRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesUpdateOutputToken:
        return ManagementInstanceAiGatewayModelAccessRulesUpdateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesUpdateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesUpdateOutputConsumer:
        return ManagementInstanceAiGatewayModelAccessRulesUpdateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesUpdateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesUpdateOutputTarget:
        return ManagementInstanceAiGatewayModelAccessRulesUpdateOutputTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesUpdateOutputTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesUpdateOutput:
        return ManagementInstanceAiGatewayModelAccessRulesUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapManagementInstanceAiGatewayModelAccessRulesUpdateOutputTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesUpdateBody:
    effect: Optional[str] = None
    enforced: Optional[bool] = None
    note: Optional[str] = None


class mapManagementInstanceAiGatewayModelAccessRulesUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesUpdateBody:
        return ManagementInstanceAiGatewayModelAccessRulesUpdateBody(
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

