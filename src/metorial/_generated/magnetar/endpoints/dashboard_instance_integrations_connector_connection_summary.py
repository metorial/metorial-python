from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceIntegrationsConnectorConnectionSummaryGetOutput, DashboardInstanceIntegrationsConnectorConnectionSummaryGetOutput

class MetorialDashboardInstanceIntegrationsConnectorConnectionSummaryEndpoint(BaseMetorialEndpoint):
    """An integration connector holds the settings and usage of an integration that consumers connect to through portals. It exists once the integration is offered in a portal or its settings are changed."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, integration_id: str) -> DashboardInstanceIntegrationsConnectorConnectionSummaryGetOutput:
        """
    Get integration connector connection summary
    Retrieves how consumers use an integration across all portals: active connections, their accounts, accounts needing reauthentication and active service accounts. Dashboard only.

    :param instance_id: str
    :param integration_id: str
    :return: DashboardInstanceIntegrationsConnectorConnectionSummaryGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'connector', 'connection-summary']
        )
        return self._get(request).transform(mapDashboardInstanceIntegrationsConnectorConnectionSummaryGetOutput.from_dict)