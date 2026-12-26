from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerConnectionsListOutput, ConsumerConnectionsListOutput, mapConsumerConnectionsListQuery, ConsumerConnectionsListQuery, mapConsumerConnectionsGetOutput, ConsumerConnectionsGetOutput, mapConsumerConnectionsCreateOutput, ConsumerConnectionsCreateOutput, mapConsumerConnectionsCreateBody, ConsumerConnectionsCreateBody, mapConsumerConnectionsArchiveOutput, ConsumerConnectionsArchiveOutput

class MetorialConsumerConnectionsEndpoint(BaseMetorialEndpoint):
    """A consumer connection holds the accounts you connected to one integration, your own or shared service accounts. Your servers and agents use these accounts to run the integration’s tools."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, integration_id: Optional[Union[str, List[str]]] = None) -> ConsumerConnectionsListOutput:
        """
    List consumer connections
    Returns a paginated list of your active connections. Fails with `consumer_connections_disabled` while the instance doesn’t use connections yet.

    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param integration_id: Optional[Union[str, List[str]]] (optional)
    :return: ConsumerConnectionsListOutput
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
        if integration_id is not None:
            query_dict["integration_id"] = integration_id

        request = MetorialRequest(
            path=['consumer', 'connections'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerConnectionsListOutput.from_dict)

    def get(self, consumer_connection_id: str) -> ConsumerConnectionsGetOutput:
        """
    Get consumer connection
    Retrieves a consumer connection.

    :param consumer_connection_id: str
    :return: ConsumerConnectionsGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id]
        )
        return self._get(request).transform(mapConsumerConnectionsGetOutput.from_dict)

    def create(self, *, integration_id: str, service_account_id: str) -> ConsumerConnectionsCreateOutput:
        """
    Add service account to connection
    Adds a service account to your connection for the integration, creating the connection on first use. Adding one that is already connected keeps its account. List the ones you can use with `GET integrations/:integrationId/service-accounts`.

    :param integration_id: str
    :param service_account_id: str
    :return: ConsumerConnectionsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["integration_id"] = integration_id
        body_dict["service_account_id"] = service_account_id

        request = MetorialRequest(
            path=['consumer', 'connections'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerConnectionsCreateOutput.from_dict)

    def archive(self, consumer_connection_id: str) -> ConsumerConnectionsArchiveOutput:
        """
    Archive consumer connection
    Archives a consumer connection and all of its accounts, with the same effects as archiving each account. Connect the integration again to start over.

    :param consumer_connection_id: str
    :return: ConsumerConnectionsArchiveOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id]
        )
        return self._delete(request).transform(mapConsumerConnectionsArchiveOutput.from_dict)