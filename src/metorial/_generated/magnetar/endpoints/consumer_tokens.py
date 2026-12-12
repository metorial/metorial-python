from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerTokensListOutput, ConsumerTokensListOutput, mapConsumerTokensListQuery, ConsumerTokensListQuery, mapConsumerTokensGetOutput, ConsumerTokensGetOutput, mapConsumerTokensCreateOutput, ConsumerTokensCreateOutput, mapConsumerTokensCreateBody, ConsumerTokensCreateBody, mapConsumerTokensUpdateOutput, ConsumerTokensUpdateOutput, mapConsumerTokensUpdateBody, ConsumerTokensUpdateBody, mapConsumerTokensRevokeOutput, ConsumerTokensRevokeOutput

class MetorialConsumerTokensEndpoint(BaseMetorialEndpoint):
    """A consumer token is a secret MCP clients send as bearer token to a server’s `urls.direct`. It works on every server you can use, or only on one."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, server_id: Optional[str] = None) -> ConsumerTokensListOutput:
        """
    List consumer tokens
    Returns a paginated list of your active tokens. Tokens issued to MCP clients through OAuth aren’t included; manage those through authorizations.

    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param server_id: Optional[str] (optional)
    :return: ConsumerTokensListOutput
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
        if server_id is not None:
            query_dict["server_id"] = server_id

        request = MetorialRequest(
            path=['consumer', 'tokens'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerTokensListOutput.from_dict)

    def get(self, token_id: str) -> ConsumerTokensGetOutput:
        """
    Get consumer token
    Retrieves a consumer token. The `secret` isn’t returned.

    :param token_id: str
    :return: ConsumerTokensGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'tokens', token_id]
        )
        return self._get(request).transform(mapConsumerTokensGetOutput.from_dict)

    def create(self, *, name: str, description: Optional[str] = None, server_id: Optional[str] = None) -> ConsumerTokensCreateOutput:
        """
    Create consumer token
    Creates a consumer token. The response is the only time the `secret` is returned; store it right away.

    :param name: str
    :param description: Optional[str] (optional)
    :param server_id: Optional[str] (optional)
    :return: ConsumerTokensCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if server_id is not None:
            body_dict["server_id"] = server_id

        request = MetorialRequest(
            path=['consumer', 'tokens'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerTokensCreateOutput.from_dict)

    def update(self, token_id: str, *, name: Optional[str] = None, description: Optional[str] = None) -> ConsumerTokensUpdateOutput:
        """
    Update consumer token
    Updates a consumer token. Omitted fields keep their current value.

    :param token_id: str
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :return: ConsumerTokensUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description

        request = MetorialRequest(
            path=['consumer', 'tokens', token_id],
            body=body_dict
        )
        return self._patch(request).transform(mapConsumerTokensUpdateOutput.from_dict)

    def revoke(self, token_id: str) -> ConsumerTokensRevokeOutput:
        """
    Revoke consumer token
    Revokes a consumer token. MCP clients using it lose access right away. This can’t be undone.

    :param token_id: str
    :return: ConsumerTokensRevokeOutput
    """
        request = MetorialRequest(
            path=['consumer', 'tokens', token_id]
        )
        return self._delete(request).transform(mapConsumerTokensRevokeOutput.from_dict)