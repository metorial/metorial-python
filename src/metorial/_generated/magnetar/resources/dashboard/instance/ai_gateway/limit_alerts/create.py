from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayLimitAlertsCreateOutputToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayLimitAlertsCreateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayLimitAlertsCreateOutputLimit:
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
class DashboardInstanceAiGatewayLimitAlertsCreateOutputRecipients:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class DashboardInstanceAiGatewayLimitAlertsCreateOutputLastTrigger:
    threshold: float
    used: float
    created_at: datetime
    delivered_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiGatewayLimitAlertsCreateOutput:
    object: str
    id: str
    scope: str
    limit: DashboardInstanceAiGatewayLimitAlertsCreateOutputLimit
    thresholds: List[float]
    enabled: bool
    status: str
    recipients: List[DashboardInstanceAiGatewayLimitAlertsCreateOutputRecipients]
    recipient_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    token: Optional[DashboardInstanceAiGatewayLimitAlertsCreateOutputToken] = None
    consumer: Optional[DashboardInstanceAiGatewayLimitAlertsCreateOutputConsumer] = None
    last_trigger: Optional[DashboardInstanceAiGatewayLimitAlertsCreateOutputLastTrigger] = None


class mapDashboardInstanceAiGatewayLimitAlertsCreateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsCreateOutputToken:
        return DashboardInstanceAiGatewayLimitAlertsCreateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsCreateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsCreateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsCreateOutputConsumer:
        return DashboardInstanceAiGatewayLimitAlertsCreateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsCreateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsCreateOutputLimit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsCreateOutputLimit:
        return DashboardInstanceAiGatewayLimitAlertsCreateOutputLimit(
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
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsCreateOutputLimit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsCreateOutputRecipients:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsCreateOutputRecipients:
        return DashboardInstanceAiGatewayLimitAlertsCreateOutputRecipients(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsCreateOutputRecipients, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsCreateOutputLastTrigger:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsCreateOutputLastTrigger:
        return DashboardInstanceAiGatewayLimitAlertsCreateOutputLastTrigger(
        threshold=data.get('threshold'),
        used=data.get('used'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        delivered_at=datetime.fromisoformat(data.get('delivered_at').replace('Z', '+00:00')) if data.get('delivered_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsCreateOutputLastTrigger, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayLimitAlertsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsCreateOutput:
        return DashboardInstanceAiGatewayLimitAlertsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        scope=data.get('scope'),
        token=mapDashboardInstanceAiGatewayLimitAlertsCreateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayLimitAlertsCreateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        limit=mapDashboardInstanceAiGatewayLimitAlertsCreateOutputLimit.from_dict(data.get('limit')) if data.get('limit') else None,
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        status=data.get('status'),
        recipients=[mapDashboardInstanceAiGatewayLimitAlertsCreateOutputRecipients.from_dict(item) for item in data.get('recipients', []) if item],
        recipient_count=data.get('recipient_count'),
        last_trigger=mapDashboardInstanceAiGatewayLimitAlertsCreateOutputLastTrigger.from_dict(data.get('last_trigger')) if data.get('last_trigger') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayLimitAlertsCreateBody:
    limit_id: str
    thresholds: List[float]
    name: Optional[str] = None
    enabled: Optional[bool] = None
    member_ids: Optional[List[str]] = None


class mapDashboardInstanceAiGatewayLimitAlertsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayLimitAlertsCreateBody:
        return DashboardInstanceAiGatewayLimitAlertsCreateBody(
        limit_id=data.get('limit_id'),
        name=data.get('name'),
        thresholds=data.get('thresholds', []),
        enabled=data.get('enabled'),
        member_ids=data.get('member_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayLimitAlertsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

