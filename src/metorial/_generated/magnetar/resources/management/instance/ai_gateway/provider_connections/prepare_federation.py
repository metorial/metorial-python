from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences:
    aws: str
    azure: str
    gcp: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutput:
    object: str
    issuer: str
    subject: str
    audiences: ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences
    connection_id: Optional[str] = None


class mapManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences:
        return ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences(
        aws=data.get('aws'),
        azure=data.get('azure'),
        gcp=data.get('gcp')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutput:
        return ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutput(
        object=data.get('object'),
        connection_id=data.get('connection_id'),
        issuer=data.get('issuer'),
        subject=data.get('subject'),
        audiences=mapManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences.from_dict(data.get('audiences')) if data.get('audiences') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsPrepareFederationOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsPrepareFederationBody:
    workload_identity_provider: Optional[str] = None


class mapManagementInstanceAiGatewayProviderConnectionsPrepareFederationBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsPrepareFederationBody:
        return ManagementInstanceAiGatewayProviderConnectionsPrepareFederationBody(
        workload_identity_provider=data.get('workload_identity_provider')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsPrepareFederationBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

