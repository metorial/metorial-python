from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayAlertRecipientsDeleteOutputMember:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class ManagementInstanceAiGatewayAlertRecipientsDeleteOutput:
    object: str
    id: str
    created_at: datetime
    limit_alert_id: Optional[str] = None
    member: Optional[ManagementInstanceAiGatewayAlertRecipientsDeleteOutputMember] = None


class mapManagementInstanceAiGatewayAlertRecipientsDeleteOutputMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsDeleteOutputMember:
        return ManagementInstanceAiGatewayAlertRecipientsDeleteOutputMember(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsDeleteOutputMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayAlertRecipientsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsDeleteOutput:
        return ManagementInstanceAiGatewayAlertRecipientsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        member=mapManagementInstanceAiGatewayAlertRecipientsDeleteOutputMember.from_dict(data.get('member')) if data.get('member') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

