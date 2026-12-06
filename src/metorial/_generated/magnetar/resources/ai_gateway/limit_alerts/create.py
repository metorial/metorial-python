from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLimitAlertsCreateOutputToken:
    id: str
    name: str
@dataclass
class AiGatewayLimitAlertsCreateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayLimitAlertsCreateOutputLimit:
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
class AiGatewayLimitAlertsCreateOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class AiGatewayLimitAlertsCreateOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class AiGatewayLimitAlertsCreateOutput:
    object: str
    id: str
    scope: str
    limit: AiGatewayLimitAlertsCreateOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[AiGatewayLimitAlertsCreateOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[AiGatewayLimitAlertsCreateOutputToken] = None
    consumer: Optional[AiGatewayLimitAlertsCreateOutputConsumer] = None
    last_trigger: Optional[AiGatewayLimitAlertsCreateOutputLastTrigger] = None


class mapAiGatewayLimitAlertsCreateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsCreateOutputToken:
        return AiGatewayLimitAlertsCreateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsCreateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsCreateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsCreateOutputConsumer:
        return AiGatewayLimitAlertsCreateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsCreateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsCreateOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsCreateOutputLimit:
        return AiGatewayLimitAlertsCreateOutputLimit(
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
    def to_dict(value: Union[AiGatewayLimitAlertsCreateOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsCreateOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsCreateOutputRecipients:
        return AiGatewayLimitAlertsCreateOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsCreateOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsCreateOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsCreateOutputLastTrigger:
        return AiGatewayLimitAlertsCreateOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsCreateOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLimitAlertsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsCreateOutput:
        return AiGatewayLimitAlertsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapAiGatewayLimitAlertsCreateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayLimitAlertsCreateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapAiGatewayLimitAlertsCreateOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapAiGatewayLimitAlertsCreateOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapAiGatewayLimitAlertsCreateOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayLimitAlertsCreateBody:
    limit_id: str
    thresholds: List[float]
    name: Optional[str] = None
    enabled: Optional[bool] = None
    member_ids: Optional[List[str]] = None


class mapAiGatewayLimitAlertsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLimitAlertsCreateBody:
        return AiGatewayLimitAlertsCreateBody(
        limit_id=data.get('limit_id'),
        name=data.get('name'),
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        member_ids=data.get('member_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLimitAlertsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

