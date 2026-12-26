from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsAudienceGrantsListOutput, DashboardInstanceConnectorsAudienceGrantsListOutput, mapDashboardInstanceConnectorsAudienceGrantsListQuery, DashboardInstanceConnectorsAudienceGrantsListQuery, mapDashboardInstanceConnectorsAudienceGrantsGetOutput, DashboardInstanceConnectorsAudienceGrantsGetOutput, mapDashboardInstanceConnectorsAudienceGrantsCreateOutput, DashboardInstanceConnectorsAudienceGrantsCreateOutput, mapDashboardInstanceConnectorsAudienceGrantsCreateBody, DashboardInstanceConnectorsAudienceGrantsCreateBody, mapDashboardInstanceConnectorsAudienceGrantsDeleteOutput, DashboardInstanceConnectorsAudienceGrantsDeleteOutput

class MetorialDashboardInstanceConnectorsAudienceGrantsEndpoint(BaseMetorialEndpoint):
    """An audience grant puts a consumer group into an audience of a connector’s flow. Members get the providers and tools behind that audience’s Audience blocks."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, connector_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, audience_id: Optional[Union[str, List[str]]] = None) -> DashboardInstanceConnectorsAudienceGrantsListOutput:
        """
    List audience grants
    Returns a paginated list of a connector’s audience grants.

    :param instance_id: str
    :param connector_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param audience_id: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceConnectorsAudienceGrantsListOutput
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
        if audience_id is not None:
            query_dict["audience_id"] = audience_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'audience-grants'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsAudienceGrantsListOutput.from_dict)

    def get(self, instance_id: str, connector_id: str, grant_id: str) -> DashboardInstanceConnectorsAudienceGrantsGetOutput:
        """
    Get audience grant
    Retrieves an audience grant.

    :param instance_id: str
    :param connector_id: str
    :param grant_id: str
    :return: DashboardInstanceConnectorsAudienceGrantsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'audience-grants', grant_id]
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsAudienceGrantsGetOutput.from_dict)

    def create(self, instance_id: str, connector_id: str, *, audience_id: str, consumer_group_id: str) -> DashboardInstanceConnectorsAudienceGrantsCreateOutput:
        """
    Create audience grant
    Grants a consumer group membership in an audience. The audience doesn’t have to be published yet; members get access through the grant once a published version has it. Granting the same group again returns the existing grant.

    :param instance_id: str
    :param connector_id: str
    :param audience_id: str
    :param consumer_group_id: str
    :return: DashboardInstanceConnectorsAudienceGrantsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["audience_id"] = audience_id
        body_dict["consumer_group_id"] = consumer_group_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'audience-grants'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsAudienceGrantsCreateOutput.from_dict)

    def delete(self, instance_id: str, connector_id: str, grant_id: str) -> DashboardInstanceConnectorsAudienceGrantsDeleteOutput:
        """
    Delete audience grant
    Permanently deletes an audience grant. Members that were only in the audience through it lose its providers and tools.

    :param instance_id: str
    :param connector_id: str
    :param grant_id: str
    :return: DashboardInstanceConnectorsAudienceGrantsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'audience-grants', grant_id]
        )
        return self._delete(request).transform(mapDashboardInstanceConnectorsAudienceGrantsDeleteOutput.from_dict)