from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ProviderHealthChecksCreateOutputError:
    code: str
    message: str
    hint: Optional[str] = None
@dataclass
class ProviderHealthChecksCreateOutput:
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
    error: Optional[ProviderHealthChecksCreateOutputError] = None
    tool_count: Optional[float] = None
    provider_config_id: Optional[str] = None
    provider_auth_config_id: Optional[str] = None


class mapProviderHealthChecksCreateOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksCreateOutputError:
        return ProviderHealthChecksCreateOutputError(
        code=data.get('code'),
        message=data.get('message'),
        hint=data.get('hint')
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksCreateOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapProviderHealthChecksCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksCreateOutput:
        return ProviderHealthChecksCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        trigger=data.get('trigger'),
        status=data.get('status'),
        method=data.get('method'),
        verified=data.get('verified'),
        message=data.get('message'),
        error=mapProviderHealthChecksCreateOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_count=data.get('tool_count'),
        duration_ms=data.get('duration_ms'),
        provider_id=data.get('provider_id'),
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_config_id=data.get('provider_config_id'),
        provider_auth_config_id=data.get('provider_auth_config_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ProviderHealthChecksCreateBody:
    provider_deployment_id: str
    provider_config_id: Optional[str] = None
    provider_auth_config_id: Optional[str] = None


class mapProviderHealthChecksCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ProviderHealthChecksCreateBody:
        return ProviderHealthChecksCreateBody(
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_config_id=data.get('provider_config_id'),
        provider_auth_config_id=data.get('provider_auth_config_id')
        )

    @staticmethod
    def to_dict(value: Union[ProviderHealthChecksCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

