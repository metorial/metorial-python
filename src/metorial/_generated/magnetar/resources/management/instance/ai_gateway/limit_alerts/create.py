from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayLimitAlertsCreateOutputToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsCreateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsCreateOutputLimit:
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
class ManagementInstanceAiGatewayLimitAlertsCreateOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsCreateOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayLimitAlertsCreateOutput:
    object: str
    id: str
    scope: str
    limit: ManagementInstanceAiGatewayLimitAlertsCreateOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[ManagementInstanceAiGatewayLimitAlertsCreateOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[ManagementInstanceAiGatewayLimitAlertsCreateOutputToken] = None
    consumer: Optional[ManagementInstanceAiGatewayLimitAlertsCreateOutputConsumer] = None
    last_trigger: Optional[ManagementInstanceAiGatewayLimitAlertsCreateOutputLastTrigger] = None


class mapManagementInstanceAiGatewayLimitAlertsCreateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsCreateOutputToken:
        return ManagementInstanceAiGatewayLimitAlertsCreateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsCreateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsCreateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsCreateOutputConsumer:
        return ManagementInstanceAiGatewayLimitAlertsCreateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsCreateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsCreateOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsCreateOutputLimit:
        return ManagementInstanceAiGatewayLimitAlertsCreateOutputLimit(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsCreateOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsCreateOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsCreateOutputRecipients:
        return ManagementInstanceAiGatewayLimitAlertsCreateOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsCreateOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsCreateOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsCreateOutputLastTrigger:
        return ManagementInstanceAiGatewayLimitAlertsCreateOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsCreateOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsCreateOutput:
        return ManagementInstanceAiGatewayLimitAlertsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayLimitAlertsCreateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayLimitAlertsCreateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapManagementInstanceAiGatewayLimitAlertsCreateOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapManagementInstanceAiGatewayLimitAlertsCreateOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapManagementInstanceAiGatewayLimitAlertsCreateOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayLimitAlertsCreateBody:
    limit_id: str
    thresholds: List[float]
    name: Optional[str] = None
    enabled: Optional[bool] = None
    member_ids: Optional[List[str]] = None


class mapManagementInstanceAiGatewayLimitAlertsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsCreateBody:
        return ManagementInstanceAiGatewayLimitAlertsCreateBody(
        limit_id=data.get('limit_id'),
        name=data.get('name'),
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        member_ids=data.get('member_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

