from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayVirtualModelsValidateOutputErrors:
    path: str
    message: str
@dataclass
class AiGatewayVirtualModelsValidateOutputWarnings:
    code: str
    message: str
    path: Optional[str] = None
    model: Optional[str] = None
@dataclass
class AiGatewayVirtualModelsValidateOutput:
    object: str
    valid: bool
    errors: List[AiGatewayVirtualModelsValidateOutputErrors]
    warnings: List[AiGatewayVirtualModelsValidateOutputWarnings]


class mapAiGatewayVirtualModelsValidateOutputErrors:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayVirtualModelsValidateOutputErrors:
        return AiGatewayVirtualModelsValidateOutputErrors(
        path=data.get('path'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayVirtualModelsValidateOutputErrors, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayVirtualModelsValidateOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayVirtualModelsValidateOutputWarnings:
        return AiGatewayVirtualModelsValidateOutputWarnings(
        code=data.get('code'),
        message=data.get('message'),
        path=data.get('path'),
        model=data.get('model')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayVirtualModelsValidateOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayVirtualModelsValidateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayVirtualModelsValidateOutput:
        return AiGatewayVirtualModelsValidateOutput(
        object=data.get('object'),
        valid=data.get('valid'),
        errors=[mapAiGatewayVirtualModelsValidateOutputErrors.from_dict(item) for item in data.get('errors', []) if item],
        warnings=[mapAiGatewayVirtualModelsValidateOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayVirtualModelsValidateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayVirtualModelsValidateBody:
    definition: Dict[str, Any]
    slug: Optional[str] = None


class mapAiGatewayVirtualModelsValidateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayVirtualModelsValidateBody:
        return AiGatewayVirtualModelsValidateBody(
        definition=data.get('definition'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayVirtualModelsValidateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

