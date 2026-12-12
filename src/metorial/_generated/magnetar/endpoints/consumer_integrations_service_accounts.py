from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerIntegrationsServiceAccountsListOutput, ConsumerIntegrationsServiceAccountsListOutput

class MetorialConsumerIntegrationsServiceAccountsEndpoint(BaseMetorialEndpoint):
    """A service account is a shared account an admin connected to an integration. Add one to your connection to use the integration without signing in yourself."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, integration_id: str) -> ConsumerIntegrationsServiceAccountsListOutput:
        """
    List available service accounts
    Returns the service accounts of the integration you can add to your connection, the default first. The list is not paginated.

    :param integration_id: str
    :return: ConsumerIntegrationsServiceAccountsListOutput
    """
        request = MetorialRequest(
            path=['consumer', 'integrations', integration_id, 'service-accounts']
        )
        return self._get(request).transform(mapConsumerIntegrationsServiceAccountsListOutput.from_dict)