from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerConnectionsAccountsToolsGetOutput, ConsumerConnectionsAccountsToolsGetOutput, mapConsumerConnectionsAccountsToolsRefreshOutput, ConsumerConnectionsAccountsToolsRefreshOutput

class MetorialConsumerConnectionsAccountsToolsEndpoint(BaseMetorialEndpoint):
    """A consumer connection holds the accounts you connected to one integration, your own or shared service accounts. Your servers and agents use these accounts to run the integration’s tools."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, consumer_connection_id: str, consumer_connection_account_id: str) -> ConsumerConnectionsAccountsToolsGetOutput:
        """
    Get consumer connection account tools
    Returns the tools a connection account can use. For services whose tools depend on the signed-in account, the first call fetches them from the service, and later calls refresh an outdated list in the background.

    :param consumer_connection_id: str
    :param consumer_connection_account_id: str
    :return: ConsumerConnectionsAccountsToolsGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'accounts', consumer_connection_account_id, 'tools']
        )
        return self._get(request).transform(mapConsumerConnectionsAccountsToolsGetOutput.from_dict)

    def refresh(self, consumer_connection_id: str, consumer_connection_account_id: str) -> ConsumerConnectionsAccountsToolsRefreshOutput:
        """
    Refresh consumer connection account tools
    Fetches the tools of a connection account from the connected service again. Returns right away with `is_refreshing` set; poll `GET connections/:consumerConnectionId/accounts/:consumerConnectionAccountId/tools` for the result. Requests within a minute of the last fetch are ignored.

    :param consumer_connection_id: str
    :param consumer_connection_account_id: str
    :return: ConsumerConnectionsAccountsToolsRefreshOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'accounts', consumer_connection_account_id, 'tools', 'refresh']
        )
        return self._post(request).transform(mapConsumerConnectionsAccountsToolsRefreshOutput.from_dict)