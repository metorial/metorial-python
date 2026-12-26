from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceProviderHealthChecksCreateOutputError:
    code: str
    message: str
    hint: Optional[str] = None
@dataclass
class ManagementInstanceProviderHealthChecksCreateOutput:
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
    error: Optional[ManagementInstanceProviderHealthChecksCreateOutputError] = None
    tool_count: Optional[float] = None
    provider_config_id: Optional[str] = None
    provider_auth_config_id: Optional[str] = None


class mapManagementInstanceProviderHealthChecksCreateOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksCreateOutputError:
        return ManagementInstanceProviderHealthChecksCreateOutputError(
        code=data.get('code'),
        message=data.get('message'),
        hint=data.get('hint')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksCreateOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderHealthChecksCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksCreateOutput:
        return ManagementInstanceProviderHealthChecksCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        trigger=data.get('trigger'),
        status=data.get('status'),
        method=data.get('method'),
        verified=data.get('verified'),
        message=data.get('message'),
        error=mapManagementInstanceProviderHealthChecksCreateOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_count=data.get('tool_count'),
        duration_ms=data.get('duration_ms'),
        provider_id=data.get('provider_id'),
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_config_id=data.get('provider_config_id'),
        provider_auth_config_id=data.get('provider_auth_config_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceProviderHealthChecksCreateBody:
    provider_deployment_id: str
    provider_config_id: Optional[str] = None
    provider_auth_config_id: Optional[str] = None


class mapManagementInstanceProviderHealthChecksCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderHealthChecksCreateBody:
        return ManagementInstanceProviderHealthChecksCreateBody(
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_config_id=data.get('provider_config_id'),
        provider_auth_config_id=data.get('provider_auth_config_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderHealthChecksCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

