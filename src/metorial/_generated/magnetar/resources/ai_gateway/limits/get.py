from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLimitsGetOutputRuleset:
    id: str
    kind: str
    name: Optional[str] = None
@dataclass
class AiGatewayLimitsGetOutputToken:
    id: str
    name: str
@dataclass
class AiGatewayLimitsGetOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayLimitsGetOutput:
    object: str
    id: str
    scope: str
    ruleset: AiGatewayLimitsGetOutputRuleset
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
    token: Optional[AiGatewayLimitsGetOutputToken] = None
    consumer: Optional[AiGatewayLimitsGetOutputConsumer] = None
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None


class mapAiGatewayLimitsGetOutputRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsGetOutputRuleset:
        return AiGatewayLimitsGetOutputRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsGetOutputRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsGetOutputToken:
        return AiGatewayLimitsGetOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsGetOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsGetOutputConsumer:
        return AiGatewayLimitsGetOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitsGetOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitsGetOutput:
        return AiGatewayLimitsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        ruleset=mapAiGatewayLimitsGetOutputRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        token=mapAiGatewayLimitsGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayLimitsGetOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
    def to_dict(value: Union[AiGatewayLimitsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

