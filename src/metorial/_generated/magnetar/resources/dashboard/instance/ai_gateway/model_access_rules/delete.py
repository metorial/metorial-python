from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteOutputRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteOutputToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteOutputTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteOutput:
    object: str
    id: str
    scope: str
    ruleset: DashboardInstanceAiGatewayModelAccessRulesDeleteOutputRuleset
    target: DashboardInstanceAiGatewayModelAccessRulesDeleteOutputTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[DashboardInstanceAiGatewayModelAccessRulesDeleteOutputToken] = None
    consumer: Optional[DashboardInstanceAiGatewayModelAccessRulesDeleteOutputConsumer] = None
    note: Optional[str] = None


class mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteOutputRuleset:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteOutputRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteOutputRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteOutputToken:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteOutputConsumer:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteOutputTarget:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteOutputTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteOutputTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteOutput:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutputTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

