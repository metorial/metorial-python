from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsFlowVersionsListOutput, DashboardInstanceConnectorsFlowVersionsListOutput, mapDashboardInstanceConnectorsFlowVersionsListQuery, DashboardInstanceConnectorsFlowVersionsListQuery, mapDashboardInstanceConnectorsFlowVersionsGetOutput, DashboardInstanceConnectorsFlowVersionsGetOutput, mapDashboardInstanceConnectorsFlowVersionsRestoreOutput, DashboardInstanceConnectorsFlowVersionsRestoreOutput

class MetorialDashboardInstanceConnectorsFlowVersionsEndpoint(BaseMetorialEndpoint):
    """A connector flow decides which tools, prompts and resources of a connector’s integrations each audience sees, and which checks run on calls. Every connector has one; while it is basic, consumers get every tool of every integration."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, connector_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceConnectorsFlowVersionsListOutput:
        """
    List connector flow versions
    Returns a paginated list of the versions of a connector flow, including versions still building and ones that failed to publish.

    :param instance_id: str
    :param connector_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceConnectorsFlowVersionsListOutput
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
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'versions'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsFlowVersionsListOutput.from_dict)

    def get(self, instance_id: str, connector_id: str, flow_version_id: str) -> DashboardInstanceConnectorsFlowVersionsGetOutput:
        """
    Get connector flow version
    Retrieves a version of a connector flow, including its flow document and the state of its code builds.

    :param instance_id: str
    :param connector_id: str
    :param flow_version_id: str
    :return: DashboardInstanceConnectorsFlowVersionsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'versions', flow_version_id]
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsFlowVersionsGetOutput.from_dict)

    def restore(self, instance_id: str, connector_id: str, flow_version_id: str) -> DashboardInstanceConnectorsFlowVersionsRestoreOutput:
        """
    Restore connector flow version
    Replaces the draft with the flow document of a published version. Publish the draft afterwards to serve it, or roll back to serve the version unchanged.

    :param instance_id: str
    :param connector_id: str
    :param flow_version_id: str
    :return: DashboardInstanceConnectorsFlowVersionsRestoreOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'versions', flow_version_id, 'restore']
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsFlowVersionsRestoreOutput.from_dict)