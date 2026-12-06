from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayLimitAlertsTestOutputToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsTestOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsTestOutputLimit:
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
class ManagementInstanceAiGatewayLimitAlertsTestOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class ManagementInstanceAiGatewayLimitAlertsTestOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayLimitAlertsTestOutput:
    object: str
    id: str
    scope: str
    limit: ManagementInstanceAiGatewayLimitAlertsTestOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[ManagementInstanceAiGatewayLimitAlertsTestOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[ManagementInstanceAiGatewayLimitAlertsTestOutputToken] = None
    consumer: Optional[ManagementInstanceAiGatewayLimitAlertsTestOutputConsumer] = None
    last_trigger: Optional[ManagementInstanceAiGatewayLimitAlertsTestOutputLastTrigger] = None


class mapManagementInstanceAiGatewayLimitAlertsTestOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsTestOutputToken:
        return ManagementInstanceAiGatewayLimitAlertsTestOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsTestOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsTestOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsTestOutputConsumer:
        return ManagementInstanceAiGatewayLimitAlertsTestOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsTestOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsTestOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsTestOutputLimit:
        return ManagementInstanceAiGatewayLimitAlertsTestOutputLimit(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsTestOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsTestOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsTestOutputRecipients:
        return ManagementInstanceAiGatewayLimitAlertsTestOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsTestOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsTestOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsTestOutputLastTrigger:
        return ManagementInstanceAiGatewayLimitAlertsTestOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsTestOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLimitAlertsTestOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLimitAlertsTestOutput:
        return ManagementInstanceAiGatewayLimitAlertsTestOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayLimitAlertsTestOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayLimitAlertsTestOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapManagementInstanceAiGatewayLimitAlertsTestOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapManagementInstanceAiGatewayLimitAlertsTestOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapManagementInstanceAiGatewayLimitAlertsTestOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLimitAlertsTestOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

