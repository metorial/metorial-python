from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesGetOutputRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesGetOutputToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesGetOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesGetOutputTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesGetOutput:
    object: str
    id: str
    scope: str
    ruleset: ManagementInstanceAiGatewayModelAccessRulesGetOutputRuleset
    target: ManagementInstanceAiGatewayModelAccessRulesGetOutputTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[ManagementInstanceAiGatewayModelAccessRulesGetOutputToken] = None
    consumer: Optional[ManagementInstanceAiGatewayModelAccessRulesGetOutputConsumer] = None
    note: Optional[str] = None


class mapManagementInstanceAiGatewayModelAccessRulesGetOutputRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesGetOutputRuleset:
        return ManagementInstanceAiGatewayModelAccessRulesGetOutputRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesGetOutputRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesGetOutputToken:
        return ManagementInstanceAiGatewayModelAccessRulesGetOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesGetOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesGetOutputConsumer:
        return ManagementInstanceAiGatewayModelAccessRulesGetOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesGetOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesGetOutputTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesGetOutputTarget:
        return ManagementInstanceAiGatewayModelAccessRulesGetOutputTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesGetOutputTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesGetOutput:
        return ManagementInstanceAiGatewayModelAccessRulesGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapManagementInstanceAiGatewayModelAccessRulesGetOutputRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapManagementInstanceAiGatewayModelAccessRulesGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayModelAccessRulesGetOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapManagementInstanceAiGatewayModelAccessRulesGetOutputTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

