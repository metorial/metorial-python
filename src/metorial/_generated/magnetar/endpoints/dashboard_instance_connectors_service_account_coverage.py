from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsServiceAccountCoverageListOutput, DashboardInstanceConnectorsServiceAccountCoverageListOutput, mapDashboardInstanceConnectorsServiceAccountCoverageListQuery, DashboardInstanceConnectorsServiceAccountCoverageListQuery

class MetorialDashboardInstanceConnectorsServiceAccountCoverageEndpoint(BaseMetorialEndpoint):
    """Connector access summarizes who a connector reaches in your portals: how many consumers an audience covers and which groups lack a credential for a provider."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, connector_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceConnectorsServiceAccountCoverageListOutput:
        """
    List service account coverage
    Returns a paginated list of active service accounts with the providers the published flow gives the consumer groups that can use them, and those the service account has no credentials for.

    :param instance_id: str
    :param connector_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceConnectorsServiceAccountCoverageListOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if limit is not None:
            query_dict["limit"] = limit
        if after is not None:
            query_dict["after"] = after
        if before is not None:
            query_dict["before"] = before
        if cursor is not None:
            query_dict["cursor"] = cursor
        if order is not None:
            query_dict["order"] = order

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'service-account-coverage'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsServiceAccountCoverageListOutput.from_dict)