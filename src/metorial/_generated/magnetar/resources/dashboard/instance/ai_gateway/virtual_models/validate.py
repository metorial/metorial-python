from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayVirtualModelsValidateOutputErrors:
    path: str
    message: str
@dataclass
class DashboardInstanceAiGatewayVirtualModelsValidateOutputWarnings:
    code: str
    message: str
    path: Optional[str] = None
    model: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayVirtualModelsValidateOutput:
    object: str
    valid: bool
    errors: List[DashboardInstanceAiGatewayVirtualModelsValidateOutputErrors]
    warnings: List[DashboardInstanceAiGatewayVirtualModelsValidateOutputWarnings]


class mapDashboardInstanceAiGatewayVirtualModelsValidateOutputErrors:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayVirtualModelsValidateOutputErrors:
        return DashboardInstanceAiGatewayVirtualModelsValidateOutputErrors(
        path=data.get('path'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayVirtualModelsValidateOutputErrors, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayVirtualModelsValidateOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayVirtualModelsValidateOutputWarnings:
        return DashboardInstanceAiGatewayVirtualModelsValidateOutputWarnings(
        code=data.get('code'),
        message=data.get('message'),
        path=data.get('path'),
        model=data.get('model')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayVirtualModelsValidateOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayVirtualModelsValidateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayVirtualModelsValidateOutput:
        return DashboardInstanceAiGatewayVirtualModelsValidateOutput(
        object=data.get('object'),
        valid=data.get('valid'),
        errors=[mapDashboardInstanceAiGatewayVirtualModelsValidateOutputErrors.from_dict(item) for item in data.get('errors', []) if item],
        warnings=[mapDashboardInstanceAiGatewayVirtualModelsValidateOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayVirtualModelsValidateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayVirtualModelsValidateBody:
    definition: Dict[str, Any]
    slug: Optional[str] = None


class mapDashboardInstanceAiGatewayVirtualModelsValidateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayVirtualModelsValidateBody:
        return DashboardInstanceAiGatewayVirtualModelsValidateBody(
        definition=data.get('definition'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayVirtualModelsValidateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

