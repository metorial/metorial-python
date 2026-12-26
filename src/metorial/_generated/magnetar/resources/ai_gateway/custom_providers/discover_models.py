from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomProvidersDiscoverModelsOutputModels:
    vendor_model_id: str
    name: Optional[str] = None
    owned_by: Optional[str] = None
    context_tokens: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersDiscoverModelsOutput:
    object: str
    status: str
    has_more: bool
    models: List[AiGatewayCustomProvidersDiscoverModelsOutputModels]
    http_status: Optional[float] = None
    message: Optional[str] = None


class mapAiGatewayCustomProvidersDiscoverModelsOutputModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersDiscoverModelsOutputModels:
        return AiGatewayCustomProvidersDiscoverModelsOutputModels(
        vendor_model_id=data.get('vendor_model_id'),
        name=data.get('name'),
        owned_by=data.get('owned_by'),
        context_tokens=data.get('context_tokens')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersDiscoverModelsOutputModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersDiscoverModelsOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersDiscoverModelsOutput:
        return AiGatewayCustomProvidersDiscoverModelsOutput(
        object=data.get('object'),
        status=data.get('status'),
        http_status=data.get('http_status'),
        message=data.get('message'),
        has_more=data.get('has_more'),
        models=[mapAiGatewayCustomProvidersDiscoverModelsOutputModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersDiscoverModelsOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCustomProvidersDiscoverModelsBody:
    dialect: str
    base_url: str
    credentials: Optional[Dict[str, Union[str, Dict[str, str]]]] = None


class mapAiGatewayCustomProvidersDiscoverModelsBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersDiscoverModelsBody:
        return AiGatewayCustomProvidersDiscoverModelsBody(
        dialect=data.get('dialect'),
        base_url=data.get('base_url'),
        credentials=data.get('credentials')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersDiscoverModelsBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

