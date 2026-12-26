from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerServersListOutput, ConsumerServersListOutput, mapConsumerServersListQuery, ConsumerServersListQuery, mapConsumerServersGetOutput, ConsumerServersGetOutput, mapConsumerServersCreateOutput, ConsumerServersCreateOutput, mapConsumerServersCreateBody, ConsumerServersCreateBody, mapConsumerServersUpdateOutput, ConsumerServersUpdateOutput, mapConsumerServersUpdateBody, ConsumerServersUpdateBody, mapConsumerServersArchiveOutput, ConsumerServersArchiveOutput

class MetorialConsumerServersEndpoint(BaseMetorialEndpoint):
    """A consumer server is an MCP server you created on one of your connection accounts. MCP clients connect to it to use the integration’s tools with that account."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, connector_id: Optional[Union[str, List[str]]] = None, integration_id: Optional[Union[str, List[str]]] = None, account_id: Optional[Union[str, List[str]]] = None) -> ConsumerServersListOutput:
        """
    List consumer servers
    Returns a paginated list of your active servers. Empty while the project doesn’t let you create servers. Fails with `consumer_connections_disabled` while the instance doesn’t use connections yet.

    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param connector_id: Optional[Union[str, List[str]]] (optional)
    :param integration_id: Optional[Union[str, List[str]]] (optional)
    :param account_id: Optional[Union[str, List[str]]] (optional)
    :return: ConsumerServersListOutput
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
        if connector_id is not None:
            query_dict["connector_id"] = connector_id
        if integration_id is not None:
            query_dict["integration_id"] = integration_id
        if account_id is not None:
            query_dict["account_id"] = account_id

        request = MetorialRequest(
            path=['consumer', 'servers'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerServersListOutput.from_dict)

    def get(self, server_id: str) -> ConsumerServersGetOutput:
        """
    Get consumer server
    Retrieves a consumer server.

    :param server_id: str
    :return: ConsumerServersGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'servers', server_id]
        )
        return self._get(request).transform(mapConsumerServersGetOutput.from_dict)

    def create(self, *, account_id: str, connector_id: Optional[str] = None, name: Optional[str] = None, description: Optional[str] = None) -> ConsumerServersCreateOutput:
        """
    Create consumer server
    Creates a server on one of your connection accounts. The server always uses the account’s current credentials. Fails with `consumer_magic_mcp_servers_disabled` when the project doesn’t let you create servers.

    :param account_id: str
    :param connector_id: Optional[str] (optional)
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :return: ConsumerServersCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["account_id"] = account_id
        if connector_id is not None:
            body_dict["connector_id"] = connector_id
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description

        request = MetorialRequest(
            path=['consumer', 'servers'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerServersCreateOutput.from_dict)

    def update(self, server_id: str, *, name: Optional[str] = None, description: Optional[str] = None) -> ConsumerServersUpdateOutput:
        """
    Update consumer server
    Updates a consumer server. Omitted fields keep their current value.

    :param server_id: str
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :return: ConsumerServersUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description

        request = MetorialRequest(
            path=['consumer', 'servers', server_id],
            body=body_dict
        )
        return self._patch(request).transform(mapConsumerServersUpdateOutput.from_dict)

    def archive(self, server_id: str) -> ConsumerServersArchiveOutput:
        """
    Archive consumer server
    Archives a consumer server. MCP clients and tokens limited to it stop working. The connection account stays connected.

    :param server_id: str
    :return: ConsumerServersArchiveOutput
    """
        request = MetorialRequest(
            path=['consumer', 'servers', server_id]
        )
        return self._delete(request).transform(mapConsumerServersArchiveOutput.from_dict)