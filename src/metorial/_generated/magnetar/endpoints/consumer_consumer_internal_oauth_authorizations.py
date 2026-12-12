from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerConsumerInternalOauthAuthorizationsGetOutput, ConsumerConsumerInternalOauthAuthorizationsGetOutput, mapConsumerConsumerInternalOauthAuthorizationsAcceptOutput, ConsumerConsumerInternalOauthAuthorizationsAcceptOutput, mapConsumerConsumerInternalOauthAuthorizationsConnectMagicMcpEndpointOutput, ConsumerConsumerInternalOauthAuthorizationsConnectMagicMcpEndpointOutput, mapConsumerConsumerInternalOauthAuthorizationsConnectMagicMcpEndpointBody, ConsumerConsumerInternalOauthAuthorizationsConnectMagicMcpEndpointBody, mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput, ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput, mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBody, ConsumerConsumerInternalOauthAuthorizationsSelectAccessBody, mapConsumerConsumerInternalOauthAuthorizationsRejectOutput, ConsumerConsumerInternalOauthAuthorizationsRejectOutput

class MetorialConsumerConsumerInternalOauthAuthorizationsEndpoint(BaseMetorialEndpoint):
    """Browse and configure portal providers from the consumer side."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, portal_auth_attempt_id: str) -> ConsumerConsumerInternalOauthAuthorizationsGetOutput:
        """
    Get portal OAuth authorization
    Returns the current portal OAuth authorization request for the active consumer.

    :param portal_auth_attempt_id: str
    :return: ConsumerConsumerInternalOauthAuthorizationsGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'portal-oauth-attempts', portal_auth_attempt_id]
        )
        return self._get(request).transform(mapConsumerConsumerInternalOauthAuthorizationsGetOutput.from_dict)

    def accept(self, portal_auth_attempt_id: str) -> ConsumerConsumerInternalOauthAuthorizationsAcceptOutput:
        """
    Accept portal OAuth authorization
    Approves a pending portal OAuth authorization request and returns the redirect URL.

    :param portal_auth_attempt_id: str
    :return: ConsumerConsumerInternalOauthAuthorizationsAcceptOutput
    """
        request = MetorialRequest(
            path=['consumer', 'portal-oauth-attempts', portal_auth_attempt_id, 'accept']
        )
        return self._post(request).transform(mapConsumerConsumerInternalOauthAuthorizationsAcceptOutput.from_dict)

    def connect_magic_mcp_endpoint(self, portal_auth_attempt_id: str, *, magic_mcp_endpoint_id: str) -> ConsumerConsumerInternalOauthAuthorizationsConnectMagicMcpEndpointOutput:
        """
    Connect portal OAuth authorization to magic MCP endpoint
    Links a pending portal OAuth authorization request to a consumer-owned magic MCP endpoint.

    :param portal_auth_attempt_id: str
    :param magic_mcp_endpoint_id: str
    :return: ConsumerConsumerInternalOauthAuthorizationsConnectMagicMcpEndpointOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["magic_mcp_endpoint_id"] = magic_mcp_endpoint_id

        request = MetorialRequest(
            path=['consumer', 'portal-oauth-attempts', portal_auth_attempt_id, 'connect-magic-mcp-endpoint'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerConsumerInternalOauthAuthorizationsConnectMagicMcpEndpointOutput.from_dict)

    def select_access(self, portal_auth_attempt_id: str, *, accounts: Optional[List[Dict[str, Any]]] = None, service_accounts: Optional[List[Dict[str, Any]]] = None, servers: Optional[List[Dict[str, Any]]] = None, skills: Optional[Dict[str, Any]] = None) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput:
        """
    Select portal OAuth authorization access
    Sets the accounts, servers and skills the app will be able to use, before you accept the pending authorization request. Calling it again replaces the earlier selection. Only available once connections are enabled for the instance.

    :param portal_auth_attempt_id: str
    :param accounts: Optional[List[Dict[str, Any]]] (optional)
    :param service_accounts: Optional[List[Dict[str, Any]]] (optional)
    :param servers: Optional[List[Dict[str, Any]]] (optional)
    :param skills: Optional[Dict[str, Any]] (optional)
    :return: ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if accounts is not None:
            body_dict["accounts"] = accounts
        if service_accounts is not None:
            body_dict["service_accounts"] = service_accounts
        if servers is not None:
            body_dict["servers"] = servers
        if skills is not None:
            body_dict["skills"] = skills

        request = MetorialRequest(
            path=['consumer', 'portal-oauth-attempts', portal_auth_attempt_id, 'select-access'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput.from_dict)

    def reject(self, portal_auth_attempt_id: str) -> ConsumerConsumerInternalOauthAuthorizationsRejectOutput:
        """
    Reject portal OAuth authorization
    Rejects a pending portal OAuth authorization request and returns the redirect URL.

    :param portal_auth_attempt_id: str
    :return: ConsumerConsumerInternalOauthAuthorizationsRejectOutput
    """
        request = MetorialRequest(
            path=['consumer', 'portal-oauth-attempts', portal_auth_attempt_id, 'reject']
        )
        return self._post(request).transform(mapConsumerConsumerInternalOauthAuthorizationsRejectOutput.from_dict)