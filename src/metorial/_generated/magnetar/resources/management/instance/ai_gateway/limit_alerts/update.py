from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayLimitAlertsUpdateOutputToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsUpdateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsUpdateOutputLimit:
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
class ManagementInstanceAiGatewayLimitAlertsUpdateOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsUpdateOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayLimitAlertsUpdateOutput:
    object: str
    id: str
    scope: str
    limit: ManagementInstanceAiGatewayLimitAlertsUpdateOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[ManagementInstanceAiGatewayLimitAlertsUpdateOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[ManagementInstanceAiGatewayLimitAlertsUpdateOutputToken] = None
    consumer: Optional[ManagementInstanceAiGatewayLimitAlertsUpdateOutputConsumer] = None
    last_trigger: Optional[ManagementInstanceAiGatewayLimitAlertsUpdateOutputLastTrigger] = None


class mapManagementInstanceAiGatewayLimitAlertsUpdateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsUpdateOutputToken:
        return ManagementInstanceAiGatewayLimitAlertsUpdateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsUpdateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsUpdateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsUpdateOutputConsumer:
        return ManagementInstanceAiGatewayLimitAlertsUpdateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsUpdateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsUpdateOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsUpdateOutputLimit:
        return ManagementInstanceAiGatewayLimitAlertsUpdateOutputLimit(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsUpdateOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsUpdateOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsUpdateOutputRecipients:
        return ManagementInstanceAiGatewayLimitAlertsUpdateOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsUpdateOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsUpdateOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsUpdateOutputLastTrigger:
        return ManagementInstanceAiGatewayLimitAlertsUpdateOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsUpdateOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsUpdateOutput:
        return ManagementInstanceAiGatewayLimitAlertsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayLimitAlertsUpdateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayLimitAlertsUpdateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapManagementInstanceAiGatewayLimitAlertsUpdateOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapManagementInstanceAiGatewayLimitAlertsUpdateOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapManagementInstanceAiGatewayLimitAlertsUpdateOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayLimitAlertsUpdateBody:
    name: Optional[str] = None
    thresholds: Optional[List[float]] = None
    enabled: Optional[bool] = None


class mapManagementInstanceAiGatewayLimitAlertsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsUpdateBody:
        return ManagementInstanceAiGatewayLimitAlertsUpdateBody(
        name=data.get('name'),
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

