from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateOutputRules:
    object: str
    id: str
    scope: str
    ruleset: ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset
    target: ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget
    effect: str
    enforced: bool
    created_at: datetime
    updated_at: datetime
    token: Optional[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesToken] = None
    consumer: Optional[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer] = None
    note: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateOutput:
    object: str
    created_count: float
    updated_count: float
    rules: List[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRules]


class mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset:
        return ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesToken:
        return ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer:
        return ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget:
        return ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateOutputRules:
        return ManagementInstanceAiGatewayModelAccessRulesCreateOutputRules(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset=mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        target=mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateOutputRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateOutput:
        return ManagementInstanceAiGatewayModelAccessRulesCreateOutput(
        object=data.get('object'),
        created_count=data.get('created_count'),
        updated_count=data.get('updated_count'),
        rules=[mapManagementInstanceAiGatewayModelAccessRulesCreateOutputRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateBodyRules:
    target: ManagementInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget
    effect: str
    enforced: Optional[bool] = None
    note: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessRulesCreateBody:
    scope: str
    rules: List[ManagementInstanceAiGatewayModelAccessRulesCreateBodyRules]
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    ruleset_id: Optional[str] = None


class mapManagementInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget:
        return ManagementInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesCreateBodyRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateBodyRules:
        return ManagementInstanceAiGatewayModelAccessRulesCreateBodyRules(
        target=mapManagementInstanceAiGatewayModelAccessRulesCreateBodyRulesTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced'),
        note=data.get('note')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateBodyRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessRulesCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessRulesCreateBody:
        return ManagementInstanceAiGatewayModelAccessRulesCreateBody(
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        ruleset_id=data.get('ruleset_id'),
        rules=[mapManagementInstanceAiGatewayModelAccessRulesCreateBodyRules.from_dict(item) for item in data.get('rules', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessRulesCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

