from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerConnectionsAccountsGetOutput, ConsumerConnectionsAccountsGetOutput, mapConsumerConnectionsAccountsUpdateOutput, ConsumerConnectionsAccountsUpdateOutput, mapConsumerConnectionsAccountsUpdateBody, ConsumerConnectionsAccountsUpdateBody, mapConsumerConnectionsAccountsReauthenticateOutput, ConsumerConnectionsAccountsReauthenticateOutput, mapConsumerConnectionsAccountsArchiveOutput, ConsumerConnectionsAccountsArchiveOutput

class MetorialConsumerConnectionsAccountsEndpoint(BaseMetorialEndpoint):
    """A consumer connection holds the accounts you connected to one integration, your own or shared service accounts. Your servers and agents use these accounts to run the integration’s tools."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, consumer_connection_id: str, consumer_connection_account_id: str) -> ConsumerConnectionsAccountsGetOutput:
        """
    Get consumer connection account
    Retrieves a connection account.

    :param consumer_connection_id: str
    :param consumer_connection_account_id: str
    :return: ConsumerConnectionsAccountsGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'accounts', consumer_connection_account_id]
        )
        return self._get(request).transform(mapConsumerConnectionsAccountsGetOutput.from_dict)

    def update(self, consumer_connection_id: str, consumer_connection_account_id: str, *, label: Optional[str] = None) -> ConsumerConnectionsAccountsUpdateOutput:
        """
    Update consumer connection account
    Updates a connection account. Omitted fields keep their current value.

    :param consumer_connection_id: str
    :param consumer_connection_account_id: str
    :param label: Optional[str] (optional)
    :return: ConsumerConnectionsAccountsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if label is not None:
            body_dict["label"] = label

        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'accounts', consumer_connection_account_id],
            body=body_dict
        )
        return self._patch(request).transform(mapConsumerConnectionsAccountsUpdateOutput.from_dict)

    def reauthenticate(self, consumer_connection_id: str, consumer_connection_account_id: str) -> ConsumerConnectionsAccountsReauthenticateOutput:
        """
    Reauthenticate consumer connection account
    Starts a setup flow that renews the credentials of a connection account. Finish it with `POST providers/:catalogItemId/connect`. Prefer `POST connection-setups` with `intent: reauthenticate`, which covers both steps.

    :param consumer_connection_id: str
    :param consumer_connection_account_id: str
    :return: ConsumerConnectionsAccountsReauthenticateOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'accounts', consumer_connection_account_id, 'reauthenticate']
        )
        return self._post(request).transform(mapConsumerConnectionsAccountsReauthenticateOutput.from_dict)

    def archive(self, consumer_connection_id: str, consumer_connection_account_id: str) -> ConsumerConnectionsAccountsArchiveOutput:
        """
    Archive consumer connection account
    Archives a connection account and removes it from your agents. Servers that only used this account are archived too. Its credentials are revoked once no other account uses them.

    :param consumer_connection_id: str
    :param consumer_connection_account_id: str
    :return: ConsumerConnectionsAccountsArchiveOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'accounts', consumer_connection_account_id]
        )
        return self._delete(request).transform(mapConsumerConnectionsAccountsArchiveOutput.from_dict)