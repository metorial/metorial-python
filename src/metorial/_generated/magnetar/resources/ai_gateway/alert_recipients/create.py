from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayAlertRecipientsCreateOutputMember:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class AiGatewayAlertRecipientsCreateOutput:
    object: str
    id: str
    created_at: datetime
    limit_alert_id: Optional[str] = None
    member: Optional[AiGatewayAlertRecipientsCreateOutputMember] = None


class mapAiGatewayAlertRecipientsCreateOutputMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsCreateOutputMember:
        return AiGatewayAlertRecipientsCreateOutputMember(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsCreateOutputMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayAlertRecipientsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsCreateOutput:
        return AiGatewayAlertRecipientsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        member=mapAiGatewayAlertRecipientsCreateOutputMember.from_dict(data.get('member')) if data.get('member') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayAlertRecipientsCreateBody:
    member_id: str
    limit_alert_id: Optional[str] = None


class mapAiGatewayAlertRecipientsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsCreateBody:
        return AiGatewayAlertRecipientsCreateBody(
        member_id=data.get('member_id'),
        limit_alert_id=data.get('limit_alert_id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

