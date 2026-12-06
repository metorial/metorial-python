from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateOutputRules:
    object: str
    id: str
    scope: str
    ruleset: DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset
    target: DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesToken] = None
    consumer: Optional[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer] = None
    note: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateOutput:
    object: str
    created_count: float
    updated_count: float
    rules: List[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRules]


class mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset:
        return DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesToken:
        return DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer:
        return DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget:
        return DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateOutputRules:
        return DashboardInstanceAiGatewayModelAccessRulesCreateOutputRules(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateOutputRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateOutput:
        return DashboardInstanceAiGatewayModelAccessRulesCreateOutput(
        object=data.get('object'),
        created_count=data.get('created_count'),
        updated_count=data.get('updated_count'),
        rules=[mapDashboardInstanceAiGatewayModelAccessRulesCreateOutputRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateBodyRules:
    target: DashboardInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget
    effect: str
    enforced: Optional[bool] = None
    note: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessRulesCreateBody:
    scope: str
    rules: List[DashboardInstanceAiGatewayModelAccessRulesCreateBodyRules]
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    ruleset_id: Optional[str] = None


class mapDashboardInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget:
        return DashboardInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesCreateBodyRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateBodyRules:
        return DashboardInstanceAiGatewayModelAccessRulesCreateBodyRules(
        target=mapDashboardInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateBodyRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessRulesCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessRulesCreateBody:
        return DashboardInstanceAiGatewayModelAccessRulesCreateBody(
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        ruleset_id=data.get('ruleset_id'),
        rules=[mapDashboardInstanceAiGatewayModelAccessRulesCreateBodyRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessRulesCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

