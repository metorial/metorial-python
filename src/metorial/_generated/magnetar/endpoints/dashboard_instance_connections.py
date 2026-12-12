from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectionsListOutput, DashboardInstanceConnectionsListOutput, mapDashboardInstanceConnectionsListQuery, DashboardInstanceConnectionsListQuery, mapDashboardInstanceConnectionsGetOutput, DashboardInstanceConnectionsGetOutput, mapDashboardInstanceConnectionsDeleteOutput, DashboardInstanceConnectionsDeleteOutput

class MetorialDashboardInstanceConnectionsEndpoint(BaseMetorialEndpoint):
    """A connection holds the accounts one portal consumer connected for an integration. The consumer’s agents use these accounts to run the integration’s tools."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, status: Optional[Union[str, List[str]]] = None, integration_id: Optional[Union[str, List[str]]] = None, portal_id: Optional[Union[str, List[str]]] = None, consumer_id: Optional[Union[str, List[str]]] = None, consumer_profile_id: Optional[Union[str, List[str]]] = None, consumer_group_id: Optional[Union[str, List[str]]] = None, account_type: Optional[Union[str, List[str]]] = None, needs_reauth: Optional[bool] = None, search: Optional[str] = None) -> DashboardInstanceConnectionsListOutput:
        """
    List connections
    Returns a paginated list of connections across all consumers, portals and integrations.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :param integration_id: Optional[Union[str, List[str]]] (optional)
    :param portal_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_profile_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_group_id: Optional[Union[str, List[str]]] (optional)
    :param account_type: Optional[Union[str, List[str]]] (optional)
    :param needs_reauth: Optional[bool] (optional)
    :param search: Optional[str] (optional)
    :return: DashboardInstanceConnectionsListOutput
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
        if status is not None:
            query_dict["status"] = status
        if integration_id is not None:
            query_dict["integration_id"] = integration_id
        if portal_id is not None:
            query_dict["portal_id"] = portal_id
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id
        if consumer_profile_id is not None:
            query_dict["consumer_profile_id"] = consumer_profile_id
        if consumer_group_id is not None:
            query_dict["consumer_group_id"] = consumer_group_id
        if account_type is not None:
            query_dict["account_type"] = account_type
        if needs_reauth is not None:
            query_dict["needs_reauth"] = needs_reauth
        if search is not None:
            query_dict["search"] = search

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connections'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectionsListOutput.from_dict)

    def get(self, instance_id: str, connection_id: str) -> DashboardInstanceConnectionsGetOutput:
        """
    Get connection
    Retrieves a connection, including archived ones.

    :param instance_id: str
    :param connection_id: str
    :return: DashboardInstanceConnectionsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connections', connection_id]
        )
        return self._get(request).transform(mapDashboardInstanceConnectionsGetOutput.from_dict)

    def delete(self, instance_id: str, connection_id: str) -> DashboardInstanceConnectionsDeleteOutput:
        """
    Archive connection
    Archives a connection and all of its accounts, and removes the accounts from the consumer’s agents. The consumer can connect the integration again.

    :param instance_id: str
    :param connection_id: str
    :return: DashboardInstanceConnectionsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connections', connection_id]
        )
        return self._delete(request).transform(mapDashboardInstanceConnectionsDeleteOutput.from_dict)