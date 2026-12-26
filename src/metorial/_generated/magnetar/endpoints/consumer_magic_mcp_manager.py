from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerMagicMcpManagerConnectOutput, ConsumerMagicMcpManagerConnectOutput, mapConsumerMagicMcpManagerConnectBody, ConsumerMagicMcpManagerConnectBody

class MetorialConsumerMagicMcpManagerEndpoint(BaseMetorialEndpoint):
    """The magic MCP manager lets you change which integrations and tools an app can use. Apps send you links to it when they need you to connect an account or confirm a change."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def connect(self, *, token: str, connection_account_ids: List[str]) -> ConsumerMagicMcpManagerConnectOutput:
        """
    Save manager accounts
    Sets which of your accounts for the connector in a connect link the app can use. The app gets the accounts you add and loses the ones you leave out. Each link can be saved once; saving it again fails with `conflict`.

    :param token: str
    :param connection_account_ids: List[str]
    :return: ConsumerMagicMcpManagerConnectOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["token"] = token
        body_dict["connection_account_ids"] = connection_account_ids

        request = MetorialRequest(
            path=['consumer', 'magic-mcp-manager', 'connect'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerMagicMcpManagerConnectOutput.from_dict)