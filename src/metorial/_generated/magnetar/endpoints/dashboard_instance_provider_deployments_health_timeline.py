from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutput, DashboardInstanceProviderDeploymentsHealthTimelineGetOutput, mapDashboardInstanceProviderDeploymentsHealthTimelineGetQuery, DashboardInstanceProviderDeploymentsHealthTimelineGetQuery

class MetorialDashboardInstanceProviderDeploymentsHealthTimelineEndpoint(BaseMetorialEndpoint):
    """Provider deployment metrics are time series of how a provider deployment performs: the latency and errors of its tool calls, and the results of the checks Metorial runs every 15 minutes."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, provider_deployment_id: str, *, from_: Optional[datetime] = None, to: Optional[datetime] = None) -> DashboardInstanceProviderDeploymentsHealthTimelineGetOutput:
        """
    Get provider deployment health timeline
    Returns the results of Metorial's checks over time, per provider version the provider deployment uses. The period spans at most 90 days and is cut to your instance's log retention.

    :param instance_id: str
    :param provider_deployment_id: str
    :param from_: Optional[datetime] (optional)
    :param to: Optional[datetime] (optional)
    :return: DashboardInstanceProviderDeploymentsHealthTimelineGetOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if from_ is not None:
            query_dict["from"] = from_
        if to is not None:
            query_dict["to"] = to

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'provider-deployments', provider_deployment_id, 'health-timeline'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutput.from_dict)