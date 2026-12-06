from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLimitAlertsTestOutputToken:
    id: str
    name: str
@dataclass
class AiGatewayLimitAlertsTestOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayLimitAlertsTestOutputLimit:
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
class AiGatewayLimitAlertsTestOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class AiGatewayLimitAlertsTestOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class AiGatewayLimitAlertsTestOutput:
    object: str
    id: str
    scope: str
    limit: AiGatewayLimitAlertsTestOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[AiGatewayLimitAlertsTestOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[AiGatewayLimitAlertsTestOutputToken] = None
    consumer: Optional[AiGatewayLimitAlertsTestOutputConsumer] = None
    last_trigger: Optional[AiGatewayLimitAlertsTestOutputLastTrigger] = None


class mapAiGatewayLimitAlertsTestOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsTestOutputToken:
        return AiGatewayLimitAlertsTestOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsTestOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsTestOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsTestOutputConsumer:
        return AiGatewayLimitAlertsTestOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsTestOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsTestOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsTestOutputLimit:
        return AiGatewayLimitAlertsTestOutputLimit(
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
    def to_dict(value: Union[AiGatewayLimitAlertsTestOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsTestOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsTestOutputRecipients:
        return AiGatewayLimitAlertsTestOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsTestOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsTestOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsTestOutputLastTrigger:
        return AiGatewayLimitAlertsTestOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsTestOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsTestOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsTestOutput:
        return AiGatewayLimitAlertsTestOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapAiGatewayLimitAlertsTestOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayLimitAlertsTestOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapAiGatewayLimitAlertsTestOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapAiGatewayLimitAlertsTestOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapAiGatewayLimitAlertsTestOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsTestOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

