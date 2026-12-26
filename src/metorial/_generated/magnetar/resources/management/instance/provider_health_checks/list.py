from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceProviderHealthChecksListOutputItemsError:
    code: str
    message: str
    hint: Optional[str] = None
@dataclass
class ManagementInstanceProviderHealthChecksListOutputItems:
    object: str
    id: str
    type: str
    trigger: str
    status: str
    duration_ms: float
    provider_id: str
    provider_deployment_id: str
    created_at: datetime
    method: Optional[str] = None
    verified: Optional[str] = None
    message: Optional[str] = None
    error: Optional[ManagementInstanceProviderHealthChecksListOutputItemsError] = None
    tool_count: Optional[float] = None
    provider_config_id: Optional[str] = None
    provider_auth_config_id: Optional[str] = None
@dataclass
class ManagementInstanceProviderHealthChecksListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceProviderHealthChecksListOutput:
    object: str
    items: List[ManagementInstanceProviderHealthChecksListOutputItems]
    pagination: ManagementInstanceProviderHealthChecksListOutputPagination


class mapManagementInstanceProviderHealthChecksListOutputItemsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksListOutputItemsError:
        return ManagementInstanceProviderHealthChecksListOutputItemsError(
        code=data.get('code'),
        message=data.get('message'),
        hint=data.get('hint')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksListOutputItemsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderHealthChecksListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksListOutputItems:
        return ManagementInstanceProviderHealthChecksListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        trigger=data.get('trigger'),
        status=data.get('status'),
        method=data.get('method'),
        verified=data.get('verified'),
        message=data.get('message'),
        error=mapManagementInstanceProviderHealthChecksListOutputItemsError.from_dict(data.get('error')) if data.get('error') else None,
        tool_count=data.get('tool_count'),
        duration_ms=data.get('duration_ms'),
        provider_id=data.get('provider_id'),
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_config_id=data.get('provider_config_id'),
        provider_auth_config_id=data.get('provider_auth_config_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderHealthChecksListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksListOutputPagination:
        return ManagementInstanceProviderHealthChecksListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderHealthChecksListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksListOutput:
        return ManagementInstanceProviderHealthChecksListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceProviderHealthChecksListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceProviderHealthChecksListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceProviderHealthChecksListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    provider_deployment_id: Optional[Union[str, List[str]]] = None
    type: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None


class mapManagementInstanceProviderHealthChecksListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksListQuery:
        return ManagementInstanceProviderHealthChecksListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        provider_deployment_id=data.get('provider_deployment_id'),
        type=data.get('type'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

