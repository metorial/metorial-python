from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLimitAlertsDeleteOutputToken:
    id: str
    name: str
@dataclass
class AiGatewayLimitAlertsDeleteOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayLimitAlertsDeleteOutputLimit:
    id: str
    metric: str
    amount: float
    interval: str
    mode: str
    name: Optional[str] = None
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class AiGatewayLimitAlertsDeleteOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class AiGatewayLimitAlertsDeleteOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class AiGatewayLimitAlertsDeleteOutput:
    object: str
    id: str
    scope: str
    limit: AiGatewayLimitAlertsDeleteOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[AiGatewayLimitAlertsDeleteOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[AiGatewayLimitAlertsDeleteOutputToken] = None
    consumer: Optional[AiGatewayLimitAlertsDeleteOutputConsumer] = None
    last_trigger: Optional[AiGatewayLimitAlertsDeleteOutputLastTrigger] = None


class mapAiGatewayLimitAlertsDeleteOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsDeleteOutputToken:
        return AiGatewayLimitAlertsDeleteOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsDeleteOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsDeleteOutputConsumer:
        return AiGatewayLimitAlertsDeleteOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsDeleteOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsDeleteOutputLimit:
        return AiGatewayLimitAlertsDeleteOutputLimit(
        id=data.get('id'),
        name=data.get('name'),
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsDeleteOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsDeleteOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsDeleteOutputRecipients:
        return AiGatewayLimitAlertsDeleteOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsDeleteOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsDeleteOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsDeleteOutputLastTrigger:
        return AiGatewayLimitAlertsDeleteOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsDeleteOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsDeleteOutput:
        return AiGatewayLimitAlertsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapAiGatewayLimitAlertsDeleteOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayLimitAlertsDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapAiGatewayLimitAlertsDeleteOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapAiGatewayLimitAlertsDeleteOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapAiGatewayLimitAlertsDeleteOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

