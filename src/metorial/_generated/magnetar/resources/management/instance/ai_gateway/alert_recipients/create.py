from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayAlertRecipientsCreateOutputMember:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class ManagementInstanceAiGatewayAlertRecipientsCreateOutput:
    object: str
    id: str
    created_at: datetime
    limit_alert_id: Optional[str] = None
    member: Optional[ManagementInstanceAiGatewayAlertRecipientsCreateOutputMember] = None


class mapManagementInstanceAiGatewayAlertRecipientsCreateOutputMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsCreateOutputMember:
        return ManagementInstanceAiGatewayAlertRecipientsCreateOutputMember(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsCreateOutputMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayAlertRecipientsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsCreateOutput:
        return ManagementInstanceAiGatewayAlertRecipientsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        member=mapManagementInstanceAiGatewayAlertRecipientsCreateOutputMember.from_dict(data.get('member')) if data.get('member') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayAlertRecipientsCreateBody:
    member_id: str
    limit_alert_id: Optional[str] = None


class mapManagementInstanceAiGatewayAlertRecipientsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsCreateBody:
        return ManagementInstanceAiGatewayAlertRecipientsCreateBody(
        member_id=data.get('member_id'),
        limit_alert_id=data.get('limit_alert_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

