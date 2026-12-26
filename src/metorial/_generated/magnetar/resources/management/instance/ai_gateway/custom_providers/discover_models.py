from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutputModels:
    vendor_model_id: str
    name: Optional[str] = None
    owned_by: Optional[str] = None
    context_tokens: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutput:
    object: str
    status: str
    has_more: bool
    models: List[ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutputModels]
    http_status: Optional[float] = None
    message: Optional[str] = None


class mapManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutputModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutputModels:
        return ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutputModels(
        vendor_model_id=data.get('vendor_model_id'),
        name=data.get('name'),
        owned_by=data.get('owned_by'),
        context_tokens=data.get('context_tokens')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutputModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutput:
        return ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutput(
        object=data.get('object'),
        status=data.get('status'),
        http_status=data.get('http_status'),
        message=data.get('message'),
        has_more=data.get('has_more'),
        models=[mapManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutputModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersDiscoverModelsOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayCustomProvidersDiscoverModelsBody:
    dialect: str
    base_url: str
    credentials: Optional[Dict[str, Union[str, Dict[str, str]]]] = None


class mapManagementInstanceAiGatewayCustomProvidersDiscoverModelsBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersDiscoverModelsBody:
        return ManagementInstanceAiGatewayCustomProvidersDiscoverModelsBody(
        dialect=data.get('dialect'),
        base_url=data.get('base_url'),
        credentials=data.get('credentials')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersDiscoverModelsBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

