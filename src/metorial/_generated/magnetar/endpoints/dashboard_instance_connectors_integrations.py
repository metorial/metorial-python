from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsIntegrationsSetOutput, DashboardInstanceConnectorsIntegrationsSetOutput, mapDashboardInstanceConnectorsIntegrationsSetBody, DashboardInstanceConnectorsIntegrationsSetBody

class MetorialDashboardInstanceConnectorsIntegrationsEndpoint(BaseMetorialEndpoint):
    """A connector is what you offer consumers: one or more integrations, who can use them, and the flow that shapes their tools. Accounts belong to integrations, so a consumer connects once and every connector that includes the integration uses that account."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def set(self, instance_id: str, connector_id: str, *, integration_ids: List[str]) -> DashboardInstanceConnectorsIntegrationsSetOutput:
        """
    Set connector integrations
    Replaces the integrations a connector includes. Consumers keep their accounts: accounts belong to integrations, and those of a removed integration stay usable by other connectors that include it.

    :param instance_id: str
    :param connector_id: str
    :param integration_ids: List[str]
    :return: DashboardInstanceConnectorsIntegrationsSetOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["integration_ids"] = integration_ids

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'integrations'],
            body=body_dict
        )
        return self._put(request).transform(mapDashboardInstanceConnectorsIntegrationsSetOutput.from_dict)