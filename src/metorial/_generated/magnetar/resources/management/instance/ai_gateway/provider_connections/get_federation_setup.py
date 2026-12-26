from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
    aws: str
    azure: str
    gcp: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutput:
    object: str
    issuer: str
    subject: str
    audiences: ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences
    connection_id: Optional[str] = None


class mapManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
        return ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences(
        aws=data.get('aws'),
        azure=data.get('azure'),
        gcp=data.get('gcp')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutput:
        return ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutput(
        object=data.get('object'),
        connection_id=data.get('connection_id'),
        issuer=data.get('issuer'),
        subject=data.get('subject'),
        audiences=mapManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences.from_dict(data.get('audiences')) if data.get('audiences') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupQuery:
    workload_identity_provider: Optional[str] = None


class mapManagementInstanceAiGatewayProviderConnectionsGetFederationSetupQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupQuery:
        return ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupQuery(
        workload_identity_provider=data.get('workload_identity_provider')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsGetFederationSetupQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

