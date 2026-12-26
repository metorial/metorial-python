from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsAudienceConsumerCountGetOutput, DashboardInstanceConnectorsAudienceConsumerCountGetOutput, mapDashboardInstanceConnectorsAudienceConsumerCountGetQuery, DashboardInstanceConnectorsAudienceConsumerCountGetQuery

class MetorialDashboardInstanceConnectorsAudienceConsumerCountEndpoint(BaseMetorialEndpoint):
    """Connector access summarizes who a connector reaches in your portals: how many consumers an audience covers and which groups lack a credential for a provider."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, connector_id: str, *, audience_id: Union[str, List[str]]) -> DashboardInstanceConnectorsAudienceConsumerCountGetOutput:
        """
    Get audience consumer count
    Returns how many active consumers belong to every one of the given audiences through their audience grants.

    :param instance_id: str
    :param connector_id: str
    :param audience_id: Union[str, List[str]]
    :return: DashboardInstanceConnectorsAudienceConsumerCountGetOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        query_dict["audience_id"] = audience_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'audience-consumer-count'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsAudienceConsumerCountGetOutput.from_dict)