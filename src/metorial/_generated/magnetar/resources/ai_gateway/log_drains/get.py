from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayLogDrainsGetOutputFilterGuardrail:
    check: Optional[str] = None
    action: Optional[str] = None
@dataclass
class AiGatewayLogDrainsGetOutputFilter:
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
    guardrail: Optional[AiGatewayLogDrainsGetOutputFilterGuardrail] = None
@dataclass
class AiGatewayLogDrainsGetOutput:
    object: str
    id: str
    name: str
    provider: str
    config: Dict[str, Any]
    filter: AiGatewayLogDrainsGetOutputFilter
    include_content: bool
    status: str
    created_at: datetime
    updated_at: datetime
    secret_hint: Optional[str] = None
    signing_secret: Optional[str] = None
    status_message: Optional[str] = None
    last_delivered_at: Optional[datetime] = None
    lag_seconds: Optional[float] = None


class mapAiGatewayLogDrainsGetOutputFilterGuardrail:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsGetOutputFilterGuardrail:
        return AiGatewayLogDrainsGetOutputFilterGuardrail(
        check=data.get('check'),
        action=data.get('action')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsGetOutputFilterGuardrail, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLogDrainsGetOutputFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsGetOutputFilter:
        return AiGatewayLogDrainsGetOutputFilter(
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
        guardrail=mapAiGatewayLogDrainsGetOutputFilterGuardrail.from_dict(data.get('guardrail')) if data.get('guardrail') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsGetOutputFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayLogDrainsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayLogDrainsGetOutput:
        return AiGatewayLogDrainsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        provider=data.get('provider'),
        config=data.get('config'),
        secret_hint=data.get('secret_hint'),
        signing_secret=data.get('signing_secret'),
        filter=mapAiGatewayLogDrainsGetOutputFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        include_content=data.get('include_content'),
        status=data.get('status'),
        status_message=data.get('status_message'),
        last_delivered_at=datetime.fromisoformat(data.get('last_delivered_at').replace('Z', '+00:00')) if data.get('last_delivered_at') else None,
        lag_seconds=data.get('lag_seconds'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayLogDrainsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

