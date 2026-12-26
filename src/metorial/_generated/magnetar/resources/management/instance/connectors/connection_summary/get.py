from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsConnectionSummaryGetOutputIntegrations:
    object: str
    integration_id: str
    connections_count: float
    accounts_count: float
    accounts_needing_reauth_count: float
    service_accounts_count: float
@dataclass
class ManagementInstanceConnectorsConnectionSummaryGetOutput:
    object: str
    connector_id: str
    entitled_profiles_count: float
    connections_count: float
    accounts_count: float
    accounts_needing_reauth_count: float
    service_accounts_count: float
    integrations: List[ManagementInstanceConnectorsConnectionSummaryGetOutputIntegrations]


class mapManagementInstanceConnectorsConnectionSummaryGetOutputIntegrations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsConnectionSummaryGetOutputIntegrations:
        return ManagementInstanceConnectorsConnectionSummaryGetOutputIntegrations(
        object=data.get('object'),
        integration_id=data.get('integration_id'),
        connections_count=data.get('connections_count'),
        accounts_count=data.get('accounts_count'),
        accounts_needing_reauth_count=data.get('accounts_needing_reauth_count'),
        service_accounts_count=data.get('service_accounts_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsConnectionSummaryGetOutputIntegrations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsConnectionSummaryGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsConnectionSummaryGetOutput:
        return ManagementInstanceConnectorsConnectionSummaryGetOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        entitled_profiles_count=data.get('entitled_profiles_count'),
        connections_count=data.get('connections_count'),
        accounts_count=data.get('accounts_count'),
        accounts_needing_reauth_count=data.get('accounts_needing_reauth_count'),
        service_accounts_count=data.get('service_accounts_count'),
        integrations=[mapManagementInstanceConnectorsConnectionSummaryGetOutputIntegrations.from_dict(item) for item in data.get('integrations', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsConnectionSummaryGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

