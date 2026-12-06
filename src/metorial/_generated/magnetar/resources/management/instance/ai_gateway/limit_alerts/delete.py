from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayLimitAlertsDeleteOutputToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsDeleteOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsDeleteOutputLimit:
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
class ManagementInstanceAiGatewayLimitAlertsDeleteOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsDeleteOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayLimitAlertsDeleteOutput:
    object: str
    id: str
    scope: str
    limit: ManagementInstanceAiGatewayLimitAlertsDeleteOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[ManagementInstanceAiGatewayLimitAlertsDeleteOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[ManagementInstanceAiGatewayLimitAlertsDeleteOutputToken] = None
    consumer: Optional[ManagementInstanceAiGatewayLimitAlertsDeleteOutputConsumer] = None
    last_trigger: Optional[ManagementInstanceAiGatewayLimitAlertsDeleteOutputLastTrigger] = None


class mapManagementInstanceAiGatewayLimitAlertsDeleteOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsDeleteOutputToken:
        return ManagementInstanceAiGatewayLimitAlertsDeleteOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsDeleteOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsDeleteOutputConsumer:
        return ManagementInstanceAiGatewayLimitAlertsDeleteOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsDeleteOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsDeleteOutputLimit:
        return ManagementInstanceAiGatewayLimitAlertsDeleteOutputLimit(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsDeleteOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsDeleteOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsDeleteOutputRecipients:
        return ManagementInstanceAiGatewayLimitAlertsDeleteOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsDeleteOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsDeleteOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsDeleteOutputLastTrigger:
        return ManagementInstanceAiGatewayLimitAlertsDeleteOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsDeleteOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsDeleteOutput:
        return ManagementInstanceAiGatewayLimitAlertsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayLimitAlertsDeleteOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayLimitAlertsDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapManagementInstanceAiGatewayLimitAlertsDeleteOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapManagementInstanceAiGatewayLimitAlertsDeleteOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapManagementInstanceAiGatewayLimitAlertsDeleteOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

