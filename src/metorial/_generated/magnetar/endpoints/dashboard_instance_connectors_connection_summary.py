from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsConnectionSummaryGetOutput, DashboardInstanceConnectorsConnectionSummaryGetOutput

class MetorialDashboardInstanceConnectorsConnectionSummaryEndpoint(BaseMetorialEndpoint):
    """A connector is what you offer consumers: one or more integrations, who can use them, and the flow that shapes their tools. Accounts belong to integrations, so a consumer connects once and every connector that includes the integration uses that account."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, connector_id: str) -> DashboardInstanceConnectorsConnectionSummaryGetOutput:
        """
    Get connector connection summary
    Retrieves how many consumer profiles the connector gives tools, with the connections, accounts and service accounts of each of its integrations. Dashboard only.

    :param instance_id: str
    :param connector_id: str
    :return: DashboardInstanceConnectorsConnectionSummaryGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'connection-summary']
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsConnectionSummaryGetOutput.from_dict)