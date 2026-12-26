from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomProvidersCreateOutputModelSync:
    status: str
    error: Optional[str] = None
    last_synced_at: Optional[datetime] = None
    next_sync_at: Optional[datetime] = None
@dataclass
class AiGatewayCustomProvidersCreateOutput:
    object: str
    id: str
    slug: str
    name: str
    dialect: str
    base_url: str
    allow_undeclared_models: bool
    model_count: float
    model_sync: AiGatewayCustomProvidersCreateOutputModelSync
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    deleted_at: Optional[datetime] = None


class mapAiGatewayCustomProvidersCreateOutputModelSync:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersCreateOutputModelSync:
        return AiGatewayCustomProvidersCreateOutputModelSync(
        status=data.get('status'),
        error=data.get('error'),
        last_synced_at=datetime.fromisoformat(data.get('last_synced_at').replace('Z', '+00:00')) if data.get('last_synced_at') else None,
        next_sync_at=datetime.fromisoformat(data.get('next_sync_at').replace('Z', '+00:00')) if data.get('next_sync_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersCreateOutputModelSync, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersCreateOutput:
        return AiGatewayCustomProvidersCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name'),
        description=data.get('description'),
        dialect=data.get('dialect'),
        base_url=data.get('base_url'),
        allow_undeclared_models=data.get('allow_undeclared_models'),
        model_count=data.get('model_count'),
        model_sync=mapAiGatewayCustomProvidersCreateOutputModelSync.from_dict(data.get('model_sync')) if data.get('model_sync') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCustomProvidersCreateBody:
    slug: str
    name: str
    dialect: str
    base_url: str
    description: Optional[str] = None
    allow_undeclared_models: Optional[bool] = None


class mapAiGatewayCustomProvidersCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersCreateBody:
        return AiGatewayCustomProvidersCreateBody(
        slug=data.get('slug'),
        name=data.get('name'),
        description=data.get('description'),
        dialect=data.get('dialect'),
        base_url=data.get('base_url'),
        allow_undeclared_models=data.get('allow_undeclared_models')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

