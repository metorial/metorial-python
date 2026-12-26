from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsFlowCatalogGetOutput, DashboardInstanceConnectorsFlowCatalogGetOutput

class MetorialDashboardInstanceConnectorsFlowCatalogEndpoint(BaseMetorialEndpoint):
    """A connector flow decides which tools, prompts and resources of a connector’s integrations each audience sees, and which checks run on calls. Every connector has one; while it is basic, consumers get every tool of every integration."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, connector_id: str) -> DashboardInstanceConnectorsFlowCatalogGetOutput:
        """
    Get connector flow catalog
    Retrieves the integration providers of the connector’s integrations a flow can use, with the tools, prompts and resource templates each one offers. Flows are compiled against this list.

    :param instance_id: str
    :param connector_id: str
    :return: DashboardInstanceConnectorsFlowCatalogGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'catalog']
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsFlowCatalogGetOutput.from_dict)