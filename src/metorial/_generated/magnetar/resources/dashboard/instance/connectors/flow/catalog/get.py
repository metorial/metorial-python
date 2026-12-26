from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersToolsAnnotations:
    read_only: Optional[bool] = None
    destructive: Optional[bool] = None
    idempotent: Optional[bool] = None
    open_world: Optional[bool] = None
@dataclass
class DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersTools:
    object: str
    key: str
    exposed_name: str
    kind: str
    categories: List[str]
    annotations: DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersToolsAnnotations
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProviders:
    object: str
    integration_provider_id: str
    integration_id: str
    integration_name: str
    name: str
    status: str
    tools: List[DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersTools]
@dataclass
class DashboardInstanceConnectorsFlowCatalogGetOutput:
    object: str
    connector_id: str
    integration_providers: List[DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProviders]


class mapDashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersToolsAnnotations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersToolsAnnotations:
        return DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersToolsAnnotations(
        read_only=data.get('read_only'),
        destructive=data.get('destructive'),
        idempotent=data.get('idempotent'),
        open_world=data.get('open_world')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersToolsAnnotations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersTools:
        return DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersTools(
        object=data.get('object'),
        key=data.get('key'),
        exposed_name=data.get('exposed_name'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        categories=data.get('categories', []),
        annotations=mapDashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersToolsAnnotations.from_dict(data.get('annotations')) if data.get('annotations') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProviders:
        return DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProviders(
        object=data.get('object'),
        integration_provider_id=data.get('integration_provider_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        name=data.get('name'),
        status=data.get('status'),
        tools=[mapDashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProvidersTools.from_dict(item) for item in data.get('tools', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowCatalogGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCatalogGetOutput:
        return DashboardInstanceConnectorsFlowCatalogGetOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        integration_providers=[mapDashboardInstanceConnectorsFlowCatalogGetOutputIntegrationProviders.from_dict(item) for item in data.get('integration_providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCatalogGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

