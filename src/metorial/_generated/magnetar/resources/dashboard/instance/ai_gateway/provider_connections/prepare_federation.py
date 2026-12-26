from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences:
    aws: str
    azure: str
    gcp: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutput:
    object: str
    issuer: str
    subject: str
    audiences: DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences
    connection_id: Optional[str] = None


class mapDashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences:
        return DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences(
        aws=data.get('aws'),
        azure=data.get('azure'),
        gcp=data.get('gcp')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutput:
        return DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutput(
        object=data.get('object'),
        connection_id=data.get('connection_id'),
        issuer=data.get('issuer'),
        subject=data.get('subject'),
        audiences=mapDashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutputAudiences.from_dict(data.get('audiences')) if data.get('audiences') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsPrepareFederationOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsPrepareFederationBody:
    workload_identity_provider: Optional[str] = None


class mapDashboardInstanceAiGatewayProviderConnectionsPrepareFederationBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsPrepareFederationBody:
        return DashboardInstanceAiGatewayProviderConnectionsPrepareFederationBody(
        workload_identity_provider=data.get('workload_identity_provider')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsPrepareFederationBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

