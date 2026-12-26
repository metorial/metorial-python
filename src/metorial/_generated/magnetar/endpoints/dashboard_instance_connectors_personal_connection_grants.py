from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsPersonalConnectionGrantsListOutput, DashboardInstanceConnectorsPersonalConnectionGrantsListOutput, mapDashboardInstanceConnectorsPersonalConnectionGrantsListQuery, DashboardInstanceConnectorsPersonalConnectionGrantsListQuery, mapDashboardInstanceConnectorsPersonalConnectionGrantsGetOutput, DashboardInstanceConnectorsPersonalConnectionGrantsGetOutput, mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput, DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput, mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateBody, DashboardInstanceConnectorsPersonalConnectionGrantsCreateBody, mapDashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput, DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput

class MetorialDashboardInstanceConnectorsPersonalConnectionGrantsEndpoint(BaseMetorialEndpoint):
    """A personal connection grant lets a consumer group connect their own accounts to a connector’s integrations. Grants apply while the connector’s personal connection availability is `granted`."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, connector_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceConnectorsPersonalConnectionGrantsListOutput:
        """
    List personal connection grants
    Returns a paginated list of a connector’s personal connection grants.

    :param instance_id: str
    :param connector_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceConnectorsPersonalConnectionGrantsListOutput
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
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'personal-connection-grants'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsPersonalConnectionGrantsListOutput.from_dict)

    def get(self, instance_id: str, connector_id: str, grant_id: str) -> DashboardInstanceConnectorsPersonalConnectionGrantsGetOutput:
        """
    Get personal connection grant
    Retrieves a personal connection grant.

    :param instance_id: str
    :param connector_id: str
    :param grant_id: str
    :return: DashboardInstanceConnectorsPersonalConnectionGrantsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'personal-connection-grants', grant_id]
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsPersonalConnectionGrantsGetOutput.from_dict)

    def create(self, instance_id: str, connector_id: str, *, consumer_group_id: Optional[str] = None, consumer_profile_id: Optional[str] = None) -> DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput:
        """
    Create personal connection grant
    Lets a consumer group, or a single consumer, connect their own accounts. Granting the same target again returns the existing grant.

    :param instance_id: str
    :param connector_id: str
    :param consumer_group_id: Optional[str] (optional)
    :param consumer_profile_id: Optional[str] (optional)
    :return: DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if consumer_group_id is not None:
            body_dict["consumer_group_id"] = consumer_group_id
        if consumer_profile_id is not None:
            body_dict["consumer_profile_id"] = consumer_profile_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'personal-connection-grants'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput.from_dict)

    def delete(self, instance_id: str, connector_id: str, grant_id: str) -> DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput:
        """
    Delete personal connection grant
    Permanently deletes a personal connection grant. While availability is `granted`, members that only had it through this grant can no longer connect their own accounts.

    :param instance_id: str
    :param connector_id: str
    :param grant_id: str
    :return: DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'personal-connection-grants', grant_id]
        )
        return self._delete(request).transform(mapDashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput.from_dict)