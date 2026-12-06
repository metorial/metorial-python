from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayAlertRecipientsListOutputItemsMember:
    object: str
    id: str
    name: str
    email: str
    role: str
@dataclass
class ManagementInstanceAiGatewayAlertRecipientsListOutputItems:
    object: str
    id: str
    created_at: datetime
    limit_alert_id: Optional[str] = None
    member: Optional[ManagementInstanceAiGatewayAlertRecipientsListOutputItemsMember] = None
@dataclass
class ManagementInstanceAiGatewayAlertRecipientsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayAlertRecipientsListOutput:
    object: str
    items: List[ManagementInstanceAiGatewayAlertRecipientsListOutputItems]
    pagination: ManagementInstanceAiGatewayAlertRecipientsListOutputPagination


class mapManagementInstanceAiGatewayAlertRecipientsListOutputItemsMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsListOutputItemsMember:
        return ManagementInstanceAiGatewayAlertRecipientsListOutputItemsMember(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsListOutputItemsMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayAlertRecipientsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsListOutputItems:
        return ManagementInstanceAiGatewayAlertRecipientsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        limit_alert_id=data.get('limit_alert_id'),
        member=mapManagementInstanceAiGatewayAlertRecipientsListOutputItemsMember.from_dict(data.get('member')) if data.get('member') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayAlertRecipientsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsListOutputPagination:
        return ManagementInstanceAiGatewayAlertRecipientsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayAlertRecipientsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsListOutput:
        return ManagementInstanceAiGatewayAlertRecipientsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayAlertRecipientsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayAlertRecipientsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayAlertRecipientsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None
    limit_alert_id: Optional[Union[str, List[str]]] = None
    member_id: Optional[Union[str, List[str]]] = None
    all_alerts: Optional[bool] = None


class mapManagementInstanceAiGatewayAlertRecipientsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayAlertRecipientsListQuery:
        return ManagementInstanceAiGatewayAlertRecipientsListQuery(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayAlertRecipientsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

