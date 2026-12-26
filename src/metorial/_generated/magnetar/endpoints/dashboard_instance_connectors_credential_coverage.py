from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsCredentialCoverageListOutput, DashboardInstanceConnectorsCredentialCoverageListOutput, mapDashboardInstanceConnectorsCredentialCoverageListQuery, DashboardInstanceConnectorsCredentialCoverageListQuery

class MetorialDashboardInstanceConnectorsCredentialCoverageEndpoint(BaseMetorialEndpoint):
    """Connector access summarizes who a connector reaches in your portals: how many consumers an audience covers and which groups lack a credential for a provider."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, connector_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceConnectorsCredentialCoverageListOutput:
        """
    List credential coverage
    Returns a paginated list of consumer groups that can see the connector, with the providers the published flow asks them to connect and those they have no service account or personal connection for.

    :param instance_id: str
    :param connector_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceConnectorsCredentialCoverageListOutput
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
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'credential-coverage'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsCredentialCoverageListOutput.from_dict)