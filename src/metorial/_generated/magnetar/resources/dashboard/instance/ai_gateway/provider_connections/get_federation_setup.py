from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
    aws: str
    azure: str
    gcp: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutput:
    object: str
    issuer: str
    subject: str
    audiences: DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences
    connection_id: Optional[str] = None


class mapDashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences:
        return DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences(
        aws=data.get('aws'),
        azure=data.get('azure'),
        gcp=data.get('gcp')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutput:
        return DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutput(
        object=data.get('object'),
        connection_id=data.get('connection_id'),
        issuer=data.get('issuer'),
        subject=data.get('subject'),
        audiences=mapDashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutputAudiences.from_dict(data.get('audiences')) if data.get('audiences') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupQuery:
    workload_identity_provider: Optional[str] = None


class mapDashboardInstanceAiGatewayProviderConnectionsGetFederationSetupQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupQuery:
        return DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupQuery(
        workload_identity_provider=data.get('workload_identity_provider')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsGetFederationSetupQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

