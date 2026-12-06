from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayAlertRecipientsListOutputItemsMember:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class AiGatewayAlertRecipientsListOutputItems:
    object: str
    id: str
    created_at: datetime
    limit_alert_id: Optional[str] = None
    member: Optional[AiGatewayAlertRecipientsListOutputItemsMember] = None
@dataclass
class AiGatewayAlertRecipientsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayAlertRecipientsListOutput:
    object: str
    items: List[AiGatewayAlertRecipientsListOutputItems]
    pagination: AiGatewayAlertRecipientsListOutputPagination


class mapAiGatewayAlertRecipientsListOutputItemsMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsListOutputItemsMember:
        return AiGatewayAlertRecipientsListOutputItemsMember(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsListOutputItemsMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayAlertRecipientsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsListOutputItems:
        return AiGatewayAlertRecipientsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        member=mapAiGatewayAlertRecipientsListOutputItemsMember.from_dict(data.get('member')) if data.get('member') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayAlertRecipientsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsListOutputPagination:
        return AiGatewayAlertRecipientsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayAlertRecipientsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsListOutput:
        return AiGatewayAlertRecipientsListOutput(
        object=data.get('object'),
        items=[mapAiGatewayAlertRecipientsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayAlertRecipientsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayAlertRecipientsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None
    limit_alert_id: Optional[Union[str, List[str]]] = None
    member_id: Optional[Union[str, List[str]]] = None
    all_alerts: Optional[bool] = None


class mapAiGatewayAlertRecipientsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayAlertRecipientsListQuery:
        return AiGatewayAlertRecipientsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        member_id=data.get('member_id'),
        all_alerts=data.get('all_alerts')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayAlertRecipientsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

