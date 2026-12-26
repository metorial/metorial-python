from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ProviderHealthChecksGetOutputError:
    code: str
    message: str
    hint: Optional[str] = None
@dataclass
class ProviderHealthChecksGetOutput:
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
    error: Optional[ProviderHealthChecksGetOutputError] = None
    tool_count: Optional[float] = None
    provider_config_id: Optional[str] = None
    provider_auth_config_id: Optional[str] = None


class mapProviderHealthChecksGetOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksGetOutputError:
        return ProviderHealthChecksGetOutputError(
        code=data.get('code'),
        message=data.get('message'),
        hint=data.get('hint')
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksGetOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapProviderHealthChecksGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksGetOutput:
        return ProviderHealthChecksGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        trigger=data.get('trigger'),
        status=data.get('status'),
        method=data.get('method'),
        verified=data.get('verified'),
        message=data.get('message'),
        error=mapProviderHealthChecksGetOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_count=data.get('tool_count'),
        duration_ms=data.get('duration_ms'),
        provider_id=data.get('provider_id'),
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_config_id=data.get('provider_config_id'),
        provider_auth_config_id=data.get('provider_auth_config_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

