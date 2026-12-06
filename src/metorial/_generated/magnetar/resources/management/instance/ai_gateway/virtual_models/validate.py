from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayVirtualModelsValidateOutputErrors:
    path: str
    message: str
@dataclass
class ManagementInstanceAiGatewayVirtualModelsValidateOutputWarnings:
    code: str
    message: str
    path: Optional[str] = None
    model: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayVirtualModelsValidateOutput:
    object: str
    valid: bool
    errors: List[ManagementInstanceAiGatewayVirtualModelsValidateOutputErrors]
    warnings: List[ManagementInstanceAiGatewayVirtualModelsValidateOutputWarnings]


class mapManagementInstanceAiGatewayVirtualModelsValidateOutputErrors:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayVirtualModelsValidateOutputErrors:
        return ManagementInstanceAiGatewayVirtualModelsValidateOutputErrors(
        path=data.get('path'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayVirtualModelsValidateOutputErrors, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayVirtualModelsValidateOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayVirtualModelsValidateOutputWarnings:
        return ManagementInstanceAiGatewayVirtualModelsValidateOutputWarnings(
        code=data.get('code'),
        message=data.get('message'),
        path=data.get('path'),
        model=data.get('model')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayVirtualModelsValidateOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayVirtualModelsValidateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayVirtualModelsValidateOutput:
        return ManagementInstanceAiGatewayVirtualModelsValidateOutput(
        object=data.get('object'),
        valid=data.get('valid'),
        errors=[mapManagementInstanceAiGatewayVirtualModelsValidateOutputErrors.from_dict(item) for item in data.get('errors', []) if item],
        warnings=[mapManagementInstanceAiGatewayVirtualModelsValidateOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayVirtualModelsValidateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayVirtualModelsValidateBody:
    definition: Dict[str, Any]
    slug: Optional[str] = None


class mapManagementInstanceAiGatewayVirtualModelsValidateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayVirtualModelsValidateBody:
        return ManagementInstanceAiGatewayVirtualModelsValidateBody(
        definition=data.get('definition'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayVirtualModelsValidateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

