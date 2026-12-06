from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLogDrainsUpdateOutputFilterGuardrail:
    check: Optional[str] = None
    action: Optional[str] = None
@dataclass
class AiGatewayLogDrainsUpdateOutputFilter:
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
    guardrail: Optional[AiGatewayLogDrainsUpdateOutputFilterGuardrail] = None
@dataclass
class AiGatewayLogDrainsUpdateOutput:
    object: str
    id: str
    name: str
    provider: str
    config: Dict[str, Any]
    filter: AiGatewayLogDrainsUpdateOutputFilter
    include_content: bool
    status: str
    created_at: datetime
    updated_at: datetime
    secret_hint: Optional[str] = None
    signing_secret: Optional[str] = None
    status_message: Optional[str] = None
    last_delivered_at: Optional[datetime] = None
    lag_seconds: Optional[float] = None


class mapAiGatewayLogDrainsUpdateOutputFilterGuardrail:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsUpdateOutputFilterGuardrail:
        return AiGatewayLogDrainsUpdateOutputFilterGuardrail(
        check=data.get('check'),
        action=data.get('action')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsUpdateOutputFilterGuardrail, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLogDrainsUpdateOutputFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsUpdateOutputFilter:
        return AiGatewayLogDrainsUpdateOutputFilter(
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
        guardrail=mapAiGatewayLogDrainsUpdateOutputFilterGuardrail.from_dict(data.get('guardrail')) if data.get('guardrail') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsUpdateOutputFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLogDrainsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsUpdateOutput:
        return AiGatewayLogDrainsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        provider=data.get('provider'),
        config=data.get('config'),
        secret_hint=data.get('secret_hint'),
        signing_secret=data.get('signing_secret'),
        filter=mapAiGatewayLogDrainsUpdateOutputFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        include_content=data.get('include_content'),
        status=data.get('status'),
        status_message=data.get('status_message'),
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None,
        lag_seconds=data.get('lag_seconds'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayLogDrainsUpdateBodyFilterGuardrail:
    check: Optional[str] = None
    action: Optional[str] = None
@dataclass
class AiGatewayLogDrainsUpdateBodyFilter:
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
    guardrail: Optional[AiGatewayLogDrainsUpdateBodyFilterGuardrail] = None
@dataclass
class AiGatewayLogDrainsUpdateBody:
    name: Optional[str] = None
    config: Optional[Dict[str, Any]] = None
    secret: Optional[Dict[str, Any]] = None
    filter: Optional[AiGatewayLogDrainsUpdateBodyFilter] = None
    include_content: Optional[bool] = None
    status: Optional[str] = None


class mapAiGatewayLogDrainsUpdateBodyFilterGuardrail:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsUpdateBodyFilterGuardrail:
        return AiGatewayLogDrainsUpdateBodyFilterGuardrail(
        check=data.get('check'),
        action=data.get('action')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsUpdateBodyFilterGuardrail, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLogDrainsUpdateBodyFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsUpdateBodyFilter:
        return AiGatewayLogDrainsUpdateBodyFilter(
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
        guardrail=mapAiGatewayLogDrainsUpdateBodyFilterGuardrail.from_dict(data.get('guardrail')) if data.get('guardrail') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsUpdateBodyFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLogDrainsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsUpdateBody:
        return AiGatewayLogDrainsUpdateBody(
        name=data.get('name'),
        config=data.get('config'),
        secret=data.get('secret'),
        filter=mapAiGatewayLogDrainsUpdateBodyFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        include_content=data.get('include_content'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

