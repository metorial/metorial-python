from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerMagicMcpManagerActionsRunOutput, ConsumerMagicMcpManagerActionsRunOutput, mapConsumerMagicMcpManagerActionsRunBody, ConsumerMagicMcpManagerActionsRunBody

class MetorialConsumerMagicMcpManagerActionsEndpoint(BaseMetorialEndpoint):
    """The magic MCP manager lets you change which integrations and tools an app can use. Apps send you links to it when they need you to connect an account or confirm a change."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def run(self, *, token: str, method: str, params: Optional[Dict[str, Any]] = None, idempotency_key: Optional[str] = None) -> ConsumerMagicMcpManagerActionsRunOutput:
        """
    Run manager action
    Runs one action of the manager page, such as changing an integration’s tools. Changes you make here apply right away. Failures come back with `ok` set to `false`.

    :param token: str
    :param method: str
    :param params: Optional[Dict[str, Any]] (optional)
    :param idempotency_key: Optional[str] (optional)
    :return: ConsumerMagicMcpManagerActionsRunOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["token"] = token
        body_dict["method"] = method
        if params is not None:
            body_dict["params"] = params
        if idempotency_key is not None:
            body_dict["idempotency_key"] = idempotency_key

        request = MetorialRequest(
            path=['consumer', 'magic-mcp-manager', 'actions'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerMagicMcpManagerActionsRunOutput.from_dict)