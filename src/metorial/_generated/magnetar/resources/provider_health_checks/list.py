from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ProviderHealthChecksListOutputItemsError:
    code: str
    message: str
    hint: Optional[str] = None
@dataclass
class ProviderHealthChecksListOutputItems:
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
    error: Optional[ProviderHealthChecksListOutputItemsError] = None
    tool_count: Optional[float] = None
    provider_config_id: Optional[str] = None
    provider_auth_config_id: Optional[str] = None
@dataclass
class ProviderHealthChecksListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ProviderHealthChecksListOutput:
    object: str
    items: List[ProviderHealthChecksListOutputItems]
    pagination: ProviderHealthChecksListOutputPagination


class mapProviderHealthChecksListOutputItemsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksListOutputItemsError:
        return ProviderHealthChecksListOutputItemsError(
        code=data.get('code'),
        message=data.get('message'),
        hint=data.get('hint')
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksListOutputItemsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapProviderHealthChecksListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksListOutputItems:
        return ProviderHealthChecksListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        trigger=data.get('trigger'),
        status=data.get('status'),
        method=data.get('method'),
        verified=data.get('verified'),
        message=data.get('message'),
        error=mapProviderHealthChecksListOutputItemsError.from_dict(data.get('error')) if data.get('error') else None,
        tool_count=data.get('tool_count'),
        duration_ms=data.get('duration_ms'),
        provider_id=data.get('provider_id'),
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_config_id=data.get('provider_config_id'),
        provider_auth_config_id=data.get('provider_auth_config_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapProviderHealthChecksListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksListOutputPagination:
        return ProviderHealthChecksListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapProviderHealthChecksListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksListOutput:
        return ProviderHealthChecksListOutput(
        object=data.get('object'),
        items=[mapProviderHealthChecksListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapProviderHealthChecksListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ProviderHealthChecksListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    provider_deployment_id: Optional[Union[str, List[str]]] = None
    type: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None


class mapProviderHealthChecksListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksListQuery:
        return ProviderHealthChecksListQuery(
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
    def to_dict(value: Union[ProviderHealthChecksListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

