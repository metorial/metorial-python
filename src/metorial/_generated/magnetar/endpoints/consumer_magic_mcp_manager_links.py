from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerMagicMcpManagerLinksResolveOutput, ConsumerMagicMcpManagerLinksResolveOutput, mapConsumerMagicMcpManagerLinksResolveBody, ConsumerMagicMcpManagerLinksResolveBody

class MetorialConsumerMagicMcpManagerLinksEndpoint(BaseMetorialEndpoint):
    """The magic MCP manager lets you change which integrations and tools an app can use. Apps send you links to it when they need you to connect an account or confirm a change."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def resolve(self, *, token: str) -> ConsumerMagicMcpManagerLinksResolveOutput:
        """
    Resolve manager link
    Returns what a manager link is for and what you can do with it. Fails with `grant_mismatch` when the link was created for someone else.

    :param token: str
    :return: ConsumerMagicMcpManagerLinksResolveOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["token"] = token

        request = MetorialRequest(
            path=['consumer', 'magic-mcp-manager', 'links', 'resolve'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerMagicMcpManagerLinksResolveOutput.from_dict)