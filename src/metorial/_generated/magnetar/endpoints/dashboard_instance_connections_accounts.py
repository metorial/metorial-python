from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectionsAccountsDeleteOutput, DashboardInstanceConnectionsAccountsDeleteOutput

class MetorialDashboardInstanceConnectionsAccountsEndpoint(BaseMetorialEndpoint):
    """A connection holds the accounts one portal consumer connected for an integration. The consumer’s agents use these accounts to run the integration’s tools."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def delete(self, instance_id: str, connection_id: str, account_id: str) -> DashboardInstanceConnectionsAccountsDeleteOutput:
        """
    Archive connection account
    Archives a connection account and removes it from the consumer’s agents. Its credentials are revoked once no other account uses them.

    :param instance_id: str
    :param connection_id: str
    :param account_id: str
    :return: DashboardInstanceConnectionsAccountsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connections', connection_id, 'accounts', account_id]
        )
        return self._delete(request).transform(mapDashboardInstanceConnectionsAccountsDeleteOutput.from_dict)