from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class IntegrationsConnectorConnectionSummaryGetOutput:
    object: str
    integration_id: str
    connections_count: float
    accounts_count: float
    accounts_needing_reauth_count: float
    service_accounts_count: float


class mapIntegrationsConnectorConnectionSummaryGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorConnectionSummaryGetOutput:
        return IntegrationsConnectorConnectionSummaryGetOutput(
        object=data.get('object'),
        integration_id=data.get('integration_id'),
        connections_count=data.get('connections_count'),
        accounts_count=data.get('accounts_count'),
        accounts_needing_reauth_count=data.get('accounts_needing_reauth_count'),
        service_accounts_count=data.get('service_accounts_count')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorConnectionSummaryGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

