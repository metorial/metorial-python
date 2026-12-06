from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayLogDrainsListOutputItemsFilterGuardrail:
    check: Optional[str] = None
    action: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayLogDrainsListOutputItemsFilter:
    token_ids: Optional[List[str]] = None
    consumer_ids: Optional[List[str]] = None
    models: Optional[List[str]] = None
    virtual_model_ids: Optional[List[str]] = None
    rule_ids: Optional[List[str]] = None
    providers: Optional[List[str]] = None
    provider_connection_ids: Optional[List[str]] = None
    connection_owner: Optional[str] = None
    statuses: Optional[List[str]] = None
    sources: Optional[List[str]] = None
    cache_hit: Optional[bool] = None
    guardrail: Optional[ManagementInstanceAiGatewayLogDrainsListOutputItemsFilterGuardrail] = None
@dataclass
class ManagementInstanceAiGatewayLogDrainsListOutputItems:
    object: str
    id: str
    name: str
    provider: str
    config: Dict[str, Any]
    filter: ManagementInstanceAiGatewayLogDrainsListOutputItemsFilter
    include_content: bool
    status: str
    created_at: datetime
    updated_at: datetime
    secret_hint: Optional[str] = None
    signing_secret: Optional[str] = None
    status_message: Optional[str] = None
    last_delivered_at: Optional[datetime] = None
    lag_seconds: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayLogDrainsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayLogDrainsListOutput:
    object: str
    items: List[ManagementInstanceAiGatewayLogDrainsListOutputItems]
    pagination: ManagementInstanceAiGatewayLogDrainsListOutputPagination


class mapManagementInstanceAiGatewayLogDrainsListOutputItemsFilterGuardrail:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLogDrainsListOutputItemsFilterGuardrail:
        return ManagementInstanceAiGatewayLogDrainsListOutputItemsFilterGuardrail(
        check=data.get('check'),
        action=data.get('action')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLogDrainsListOutputItemsFilterGuardrail, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLogDrainsListOutputItemsFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLogDrainsListOutputItemsFilter:
        return ManagementInstanceAiGatewayLogDrainsListOutputItemsFilter(
        token_ids=data.get('token_ids', []),
        consumer_ids=data.get('consumer_ids', []),
        models=data.get('models', []),
        virtual_model_ids=data.get('virtual_model_ids', []),
        rule_ids=data.get('rule_ids', []),
        providers=data.get('providers', []),
        provider_connection_ids=data.get('provider_connection_ids', []),
        connection_owner=data.get('connection_owner'),
        statuses=data.get('statuses', []),
        sources=data.get('sources', []),
        cache_hit=data.get('cache_hit'),
        guardrail=mapManagementInstanceAiGatewayLogDrainsListOutputItemsFilterGuardrail.from_dict(data.get('guardrail')) if data.get('guardrail') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLogDrainsListOutputItemsFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLogDrainsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLogDrainsListOutputItems:
        return ManagementInstanceAiGatewayLogDrainsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        provider=data.get('provider'),
        config=data.get('config'),
        secret_hint=data.get('secret_hint'),
        signing_secret=data.get('signing_secret'),
        filter=mapManagementInstanceAiGatewayLogDrainsListOutputItemsFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        include_content=data.get('include_content'),
        status=data.get('status'),
        status_message=data.get('status_message'),
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None,
        lag_seconds=data.get('lag_seconds'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLogDrainsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLogDrainsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLogDrainsListOutputPagination:
        return ManagementInstanceAiGatewayLogDrainsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLogDrainsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayLogDrainsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLogDrainsListOutput:
        return ManagementInstanceAiGatewayLogDrainsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayLogDrainsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayLogDrainsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLogDrainsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayLogDrainsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None
    provider: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None


class mapManagementInstanceAiGatewayLogDrainsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayLogDrainsListQuery:
        return ManagementInstanceAiGatewayLogDrainsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        id=data.get('id'),
        provider=data.get('provider'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayLogDrainsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

