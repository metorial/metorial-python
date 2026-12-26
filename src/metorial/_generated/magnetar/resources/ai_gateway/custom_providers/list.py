from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomProvidersListOutputItemsModelSync:
    status: str
    error: Optional[str] = None
    last_synced_at: Optional[datetime] = None
    next_sync_at: Optional[datetime] = None
@dataclass
class AiGatewayCustomProvidersListOutputItems:
    object: str
    id: str
    slug: str
    name: str
    dialect: str
    base_url: str
    allow_undeclared_models: bool
    model_count: float
    model_sync: AiGatewayCustomProvidersListOutputItemsModelSync
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    deleted_at: Optional[datetime] = None
@dataclass
class AiGatewayCustomProvidersListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersListOutput:
    object: str
    items: List[AiGatewayCustomProvidersListOutputItems]
    pagination: AiGatewayCustomProvidersListOutputPagination


class mapAiGatewayCustomProvidersListOutputItemsModelSync:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersListOutputItemsModelSync:
        return AiGatewayCustomProvidersListOutputItemsModelSync(
        status=data.get('status'),
        error=data.get('error'),
        last_synced_at=datetime.fromisoformat(data.get('last_synced_at').replace('Z', '+00:00')) if data.get('last_synced_at') else None,
        next_sync_at=datetime.fromisoformat(data.get('next_sync_at').replace('Z', '+00:00')) if data.get('next_sync_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersListOutputItemsModelSync, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersListOutputItems:
        return AiGatewayCustomProvidersListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name'),
        description=data.get('description'),
        dialect=data.get('dialect'),
        base_url=data.get('base_url'),
        allow_undeclared_models=data.get('allow_undeclared_models'),
        model_count=data.get('model_count'),
        model_sync=mapAiGatewayCustomProvidersListOutputItemsModelSync.from_dict(data.get('model_sync')) if data.get('model_sync') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersListOutputPagination:
        return AiGatewayCustomProvidersListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersListOutput:
        return AiGatewayCustomProvidersListOutput(
        object=data.get('object'),
        items=[mapAiGatewayCustomProvidersListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayCustomProvidersListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCustomProvidersListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None


class mapAiGatewayCustomProvidersListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersListQuery:
        return AiGatewayCustomProvidersListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

