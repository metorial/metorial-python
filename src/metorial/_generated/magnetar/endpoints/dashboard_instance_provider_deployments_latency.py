from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceProviderDeploymentsLatencyGetOutput, DashboardInstanceProviderDeploymentsLatencyGetOutput, mapDashboardInstanceProviderDeploymentsLatencyGetQuery, DashboardInstanceProviderDeploymentsLatencyGetQuery

class MetorialDashboardInstanceProviderDeploymentsLatencyEndpoint(BaseMetorialEndpoint):
    """Provider deployment metrics are time series of how a provider deployment performs: the latency and errors of its tool calls, and the results of the checks Metorial runs every 15 minutes."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, provider_deployment_id: str, *, from_: Optional[datetime] = None, to: Optional[datetime] = None, provider_version_id: Optional[str] = None) -> DashboardInstanceProviderDeploymentsLatencyGetOutput:
        """
    Get provider deployment latency
    Returns the latency and error rate of the provider deployment's tool calls over time and per tool. The period spans at most 90 days and is cut to your instance's log retention.

    :param instance_id: str
    :param provider_deployment_id: str
    :param from_: Optional[datetime] (optional)
    :param to: Optional[datetime] (optional)
    :param provider_version_id: Optional[str] (optional)
    :return: DashboardInstanceProviderDeploymentsLatencyGetOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if from_ is not None:
            query_dict["from"] = from_
        if to is not None:
            query_dict["to"] = to
        if provider_version_id is not None:
            query_dict["provider_version_id"] = provider_version_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'provider-deployments', provider_deployment_id, 'latency'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceProviderDeploymentsLatencyGetOutput.from_dict)