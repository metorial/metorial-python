from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerAuthorizationsListOutput, ConsumerAuthorizationsListOutput, mapConsumerAuthorizationsListQuery, ConsumerAuthorizationsListQuery, mapConsumerAuthorizationsGetOutput, ConsumerAuthorizationsGetOutput, mapConsumerAuthorizationsUpdateOutput, ConsumerAuthorizationsUpdateOutput, mapConsumerAuthorizationsUpdateBody, ConsumerAuthorizationsUpdateBody, mapConsumerAuthorizationsUpdateAccessOutput, ConsumerAuthorizationsUpdateAccessOutput, mapConsumerAuthorizationsUpdateAccessBody, ConsumerAuthorizationsUpdateAccessBody, mapConsumerAuthorizationsRevokeOutput, ConsumerAuthorizationsRevokeOutput

class MetorialConsumerAuthorizationsEndpoint(BaseMetorialEndpoint):
    """An authorization is an app, device install or token you allowed to use your integrations. Its access lists the accounts, servers and skills the app can use. Revoking it signs the app out."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, device_id: Optional[Union[str, List[str]]] = None, consumer_client_id: Optional[Union[str, List[str]]] = None, endpoint_id: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None) -> ConsumerAuthorizationsListOutput:
        """
    List authorizations
    Returns a paginated list of your authorizations.

    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param device_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_client_id: Optional[Union[str, List[str]]] (optional)
    :param endpoint_id: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :return: ConsumerAuthorizationsListOutput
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
        if device_id is not None:
            query_dict["device_id"] = device_id
        if consumer_client_id is not None:
            query_dict["consumer_client_id"] = consumer_client_id
        if endpoint_id is not None:
            query_dict["endpoint_id"] = endpoint_id
        if status is not None:
            query_dict["status"] = status

        request = MetorialRequest(
            path=['consumer', 'authorizations'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerAuthorizationsListOutput.from_dict)

    def get(self, consumer_authorization_id: str) -> ConsumerAuthorizationsGetOutput:
        """
    Get authorization
    Retrieves one of your authorizations.

    :param consumer_authorization_id: str
    :return: ConsumerAuthorizationsGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'authorizations', consumer_authorization_id]
        )
        return self._get(request).transform(mapConsumerAuthorizationsGetOutput.from_dict)

    def update(self, consumer_authorization_id: str, *, access_change_confirmation: Optional[str] = None) -> ConsumerAuthorizationsUpdateOutput:
        """
    Update authorization
    Updates an authorization. Omitted fields keep their current value. Fails with `forbidden_by_policy` when your organization manages the app.

    :param consumer_authorization_id: str
    :param access_change_confirmation: Optional[str] (optional)
    :return: ConsumerAuthorizationsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if access_change_confirmation is not None:
            body_dict["access_change_confirmation"] = access_change_confirmation

        request = MetorialRequest(
            path=['consumer', 'authorizations', consumer_authorization_id],
            body=body_dict
        )
        return self._patch(request).transform(mapConsumerAuthorizationsUpdateOutput.from_dict)

    def update_access(self, consumer_authorization_id: str, *, add_accounts: Optional[List[Dict[str, Any]]] = None, add_service_accounts: Optional[List[Dict[str, Any]]] = None, remove_account_ids: Optional[List[str]] = None, remove_member_ids: Optional[List[str]] = None, add_servers: Optional[List[Dict[str, Any]]] = None, remove_server_ids: Optional[List[str]] = None, skills: Optional[Dict[str, Any]] = None) -> ConsumerAuthorizationsUpdateAccessOutput:
        """
    Update authorization access
    Adds or removes accounts and servers the app can use and changes its skills. Only works while `access.is_editable` is `true`.

    :param consumer_authorization_id: str
    :param add_accounts: Optional[List[Dict[str, Any]]] (optional)
    :param add_service_accounts: Optional[List[Dict[str, Any]]] (optional)
    :param remove_account_ids: Optional[List[str]] (optional)
    :param remove_member_ids: Optional[List[str]] (optional)
    :param add_servers: Optional[List[Dict[str, Any]]] (optional)
    :param remove_server_ids: Optional[List[str]] (optional)
    :param skills: Optional[Dict[str, Any]] (optional)
    :return: ConsumerAuthorizationsUpdateAccessOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if add_accounts is not None:
            body_dict["add_accounts"] = add_accounts
        if add_service_accounts is not None:
            body_dict["add_service_accounts"] = add_service_accounts
        if remove_account_ids is not None:
            body_dict["remove_account_ids"] = remove_account_ids
        if remove_member_ids is not None:
            body_dict["remove_member_ids"] = remove_member_ids
        if add_servers is not None:
            body_dict["add_servers"] = add_servers
        if remove_server_ids is not None:
            body_dict["remove_server_ids"] = remove_server_ids
        if skills is not None:
            body_dict["skills"] = skills

        request = MetorialRequest(
            path=['consumer', 'authorizations', consumer_authorization_id, 'access'],
            body=body_dict
        )
        return self._patch(request).transform(mapConsumerAuthorizationsUpdateAccessOutput.from_dict)

    def revoke(self, consumer_authorization_id: str) -> ConsumerAuthorizationsRevokeOutput:
        """
    Revoke authorization
    Revokes an authorization. The app is signed out and its token stops working. To restore access, connect the app again.

    :param consumer_authorization_id: str
    :return: ConsumerAuthorizationsRevokeOutput
    """
        request = MetorialRequest(
            path=['consumer', 'authorizations', consumer_authorization_id]
        )
        return self._delete(request).transform(mapConsumerAuthorizationsRevokeOutput.from_dict)