from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
    aws: str
    azure: str
    gcp: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetFederationSetupOutput:
    object: str
    issuer: str
    subject: str
    audiences: AiGatewayProviderConnectionsGetFederationSetupOutputAudiences
    connection_id: Optional[str] = None


class mapAiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
        return AiGatewayProviderConnectionsGetFederationSetupOutputAudiences(
        aws=data.get('aws'),
        azure=data.get('azure'),
        gcp=data.get('gcp')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetFederationSetupOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetFederationSetupOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetFederationSetupOutput:
        return AiGatewayProviderConnectionsGetFederationSetupOutput(
        object=data.get('object'),
        connection_id=data.get('connection_id'),
        issuer=data.get('issuer'),
        subject=data.get('subject'),
        audiences=mapAiGatewayProviderConnectionsGetFederationSetupOutputAudiences.from_dict(data.get('audiences')) if data.get('audiences') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetFederationSetupOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayProviderConnectionsGetFederationSetupQuery:
    workload_identity_provider: Optional[str] = None


class mapAiGatewayProviderConnectionsGetFederationSetupQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetFederationSetupQuery:
        return AiGatewayProviderConnectionsGetFederationSetupQuery(
        workload_identity_provider=data.get('workload_identity_provider')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetFederationSetupQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

