from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRules:
    object: str
    id: str
    scope: str
    ruleset: ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset
    target: ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken] = None
    consumer: Optional[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer] = None
    note: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutput:
    object: str
    deleted_count: float
    rules: List[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRules]


class mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset:
        return ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken:
        return ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer:
        return ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget:
        return ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRules:
        return ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRules(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutput:
        return ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutput(
        object=data.get('object'),
        deleted_count=data.get('deleted_count'),
        rules=[mapManagementInstanceAiGatewayModelAccessRulesDeleteManyOutputRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesDeleteManyOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesDeleteManyBody:
    rule_ids: List[str]


class mapManagementInstanceAiGatewayModelAccessRulesDeleteManyBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesDeleteManyBody:
        return ManagementInstanceAiGatewayModelAccessRulesDeleteManyBody(
        rule_ids=data.get('rule_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesDeleteManyBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

