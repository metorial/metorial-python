from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsFlowCommitsListOutput, DashboardInstanceConnectorsFlowCommitsListOutput, mapDashboardInstanceConnectorsFlowCommitsListQuery, DashboardInstanceConnectorsFlowCommitsListQuery, mapDashboardInstanceConnectorsFlowCommitsGetOutput, DashboardInstanceConnectorsFlowCommitsGetOutput

class MetorialDashboardInstanceConnectorsFlowCommitsEndpoint(BaseMetorialEndpoint):
    """A connector flow decides which tools, prompts and resources of a connector’s integrations each audience sees, and which checks run on calls. Every connector has one; while it is basic, consumers get every tool of every integration."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, connector_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceConnectorsFlowCommitsListOutput:
        """
    List connector flow commits
    Returns a paginated list of commits of a connector flow, including failed ones.

    :param instance_id: str
    :param connector_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceConnectorsFlowCommitsListOutput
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
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'commits'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsFlowCommitsListOutput.from_dict)

    def get(self, instance_id: str, connector_id: str, flow_commit_id: str) -> DashboardInstanceConnectorsFlowCommitsGetOutput:
        """
    Get connector flow commit
    Retrieves a commit of a connector flow.

    :param instance_id: str
    :param connector_id: str
    :param flow_commit_id: str
    :return: DashboardInstanceConnectorsFlowCommitsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'commits', flow_commit_id]
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsFlowCommitsGetOutput.from_dict)