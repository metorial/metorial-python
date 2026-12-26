from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsPortalsListOutput, DashboardInstanceConnectorsPortalsListOutput, mapDashboardInstanceConnectorsPortalsListQuery, DashboardInstanceConnectorsPortalsListQuery

class MetorialDashboardInstanceConnectorsPortalsEndpoint(BaseMetorialEndpoint):
    """A connector is what you offer consumers: one or more integrations, who can use them, and the flow that shapes their tools. Accounts belong to integrations, so a consumer connects once and every connector that includes the integration uses that account."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, connector_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceConnectorsPortalsListOutput:
        """
    List connector portals
    Returns a paginated list of the portals the connector is listed in, with the access rules and connection count of each.

    :param instance_id: str
    :param connector_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceConnectorsPortalsListOutput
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
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'portals'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsPortalsListOutput.from_dict)