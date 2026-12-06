from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLimitsCreateOutputRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayLimitsCreateOutputToken:
    id: str
    name: str
@dataclass
class AiGatewayLimitsCreateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayLimitsCreateOutput:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayLimitsCreateOutputRuleset
    metric: str
    amount: float
    interval: str
    mode: str
    pool: str
    enforced: bool
    alert_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[AiGatewayLimitsCreateOutputToken] = None
    consumer: Optional[AiGatewayLimitsCreateOutputConsumer] = None
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None


class mapAiGatewayLimitsCreateOutputRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsCreateOutputRuleset:
        return AiGatewayLimitsCreateOutputRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsCreateOutputRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsCreateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsCreateOutputToken:
        return AiGatewayLimitsCreateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsCreateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsCreateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsCreateOutputConsumer:
        return AiGatewayLimitsCreateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsCreateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsCreateOutput:
        return AiGatewayLimitsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayLimitsCreateOutputRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayLimitsCreateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayLimitsCreateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode'),
        pool=data.get('pool'),
        enforced=data.get('enforced'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None,
        alert_count=data.get('alert_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayLimitsCreateBody:
    scope: str
    metric: str
    amount: float
    interval: str
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    ruleset_id: Optional[str] = None
    name: Optional[str] = None
    mode: Optional[str] = None
    pool: Optional[str] = None
    enforced: Optional[bool] = None


class mapAiGatewayLimitsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsCreateBody:
        return AiGatewayLimitsCreateBody(
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        ruleset_id=data.get('ruleset_id'),
        name=data.get('name'),
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode'),
        pool=data.get('pool'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

