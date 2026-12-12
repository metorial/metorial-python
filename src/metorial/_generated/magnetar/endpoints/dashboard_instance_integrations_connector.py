from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceIntegrationsConnectorGetOutput, DashboardInstanceIntegrationsConnectorGetOutput, mapDashboardInstanceIntegrationsConnectorUpdateOutput, DashboardInstanceIntegrationsConnectorUpdateOutput, mapDashboardInstanceIntegrationsConnectorUpdateBody, DashboardInstanceIntegrationsConnectorUpdateBody

class MetorialDashboardInstanceIntegrationsConnectorEndpoint(BaseMetorialEndpoint):
    """An integration connector holds the settings and usage of an integration that consumers connect to through portals. It exists once the integration is offered in a portal or its settings are changed."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, integration_id: str) -> DashboardInstanceIntegrationsConnectorGetOutput:
        """
    Get integration connector
    Retrieves the connector of an integration. Returns `connector_not_found` until the integration is offered in a portal or its connector settings are updated.

    :param instance_id: str
    :param integration_id: str
    :return: DashboardInstanceIntegrationsConnectorGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'connector']
        )
        return self._get(request).transform(mapDashboardInstanceIntegrationsConnectorGetOutput.from_dict)

    def update(self, instance_id: str, integration_id: str, *, allow_personal_connections: Optional[bool] = None) -> DashboardInstanceIntegrationsConnectorUpdateOutput:
        """
    Update integration connector
    Updates the connector of an integration, creating it if the integration has none yet. Omitted fields keep their current value.

    :param instance_id: str
    :param integration_id: str
    :param allow_personal_connections: Optional[bool] (optional)
    :return: DashboardInstanceIntegrationsConnectorUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if allow_personal_connections is not None:
            body_dict["allow_personal_connections"] = allow_personal_connections

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'connector'],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceIntegrationsConnectorUpdateOutput.from_dict)