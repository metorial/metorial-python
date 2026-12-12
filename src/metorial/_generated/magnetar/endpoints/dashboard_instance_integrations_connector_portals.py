from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceIntegrationsConnectorPortalsListOutput, DashboardInstanceIntegrationsConnectorPortalsListOutput, mapDashboardInstanceIntegrationsConnectorPortalsListQuery, DashboardInstanceIntegrationsConnectorPortalsListQuery

class MetorialDashboardInstanceIntegrationsConnectorPortalsEndpoint(BaseMetorialEndpoint):
    """An integration connector holds the settings and usage of an integration that consumers connect to through portals. It exists once the integration is offered in a portal or its settings are changed."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, integration_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceIntegrationsConnectorPortalsListOutput:
        """
    List integration connector portals
    Returns a paginated list of the portals the integration is listed in, with the access rules and connection count of each. Empty while the integration has no connector.

    :param instance_id: str
    :param integration_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceIntegrationsConnectorPortalsListOutput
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
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'connector', 'portals'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceIntegrationsConnectorPortalsListOutput.from_dict)