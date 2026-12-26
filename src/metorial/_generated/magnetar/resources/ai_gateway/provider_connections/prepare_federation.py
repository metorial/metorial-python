from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayProviderConnectionsPrepareFederationOutputAudiences:
    aws: str
    azure: str
    gcp: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsPrepareFederationOutput:
    object: str
    issuer: str
    subject: str
    audiences: AiGatewayProviderConnectionsPrepareFederationOutputAudiences
    connection_id: Optional[str] = None


class mapAiGatewayProviderConnectionsPrepareFederationOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsPrepareFederationOutputAudiences:
        return AiGatewayProviderConnectionsPrepareFederationOutputAudiences(
        aws=data.get('aws'),
        azure=data.get('azure'),
        gcp=data.get('gcp')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsPrepareFederationOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsPrepareFederationOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsPrepareFederationOutput:
        return AiGatewayProviderConnectionsPrepareFederationOutput(
        object=data.get('object'),
        connection_id=data.get('connection_id'),
        issuer=data.get('issuer'),
        subject=data.get('subject'),
        audiences=mapAiGatewayProviderConnectionsPrepareFederationOutputAudiences.from_dict(data.get('audiences')) if data.get('audiences') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsPrepareFederationOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayProviderConnectionsPrepareFederationBody:
    workload_identity_provider: Optional[str] = None


class mapAiGatewayProviderConnectionsPrepareFederationBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsPrepareFederationBody:
        return AiGatewayProviderConnectionsPrepareFederationBody(
        workload_identity_provider=data.get('workload_identity_provider')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsPrepareFederationBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

