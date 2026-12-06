from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRules:
    object: str
    id: str
    scope: str
    ruleset: DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset
    target: DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken] = None
    consumer: Optional[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer] = None
    note: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput:
    object: str
    deleted_count: float
    rules: List[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRules]


class mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRules:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRules(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput(
        object=data.get('object'),
        deleted_count=data.get('deleted_count'),
        rules=[mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutputRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayModelAccessRulesDeleteManyBody:
    rule_ids: List[str]


class mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyBody:
        return DashboardInstanceAiGatewayModelAccessRulesDeleteManyBody(
        rule_ids=data.get('rule_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesDeleteManyBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

