from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerConnectionsAccountsCredentialsListOutput, ConsumerConnectionsAccountsCredentialsListOutput, mapConsumerConnectionsAccountsCredentialsListQuery, ConsumerConnectionsAccountsCredentialsListQuery

class MetorialConsumerConnectionsAccountsCredentialsEndpoint(BaseMetorialEndpoint):
    """A consumer connection holds the accounts you connected to one integration, your own or shared service accounts. Your servers and agents use these accounts to run the integration’s tools."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, consumer_connection_id: str, consumer_connection_account_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> ConsumerConnectionsAccountsCredentialsListOutput:
        """
    List consumer connection account credentials
    Returns a paginated list of the credentials of a connection account: the ones it uses now and older ones that servers pinned to them still use. Secrets are never returned.

    :param consumer_connection_id: str
    :param consumer_connection_account_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: ConsumerConnectionsAccountsCredentialsListOutput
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
            path=['consumer', 'connections', consumer_connection_id, 'accounts', consumer_connection_account_id, 'credentials'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerConnectionsAccountsCredentialsListOutput.from_dict)