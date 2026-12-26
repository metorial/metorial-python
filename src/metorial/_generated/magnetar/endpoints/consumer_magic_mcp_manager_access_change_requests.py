from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutput, ConsumerMagicMcpManagerAccessChangeRequestsApplyOutput, mapConsumerMagicMcpManagerAccessChangeRequestsApplyBody, ConsumerMagicMcpManagerAccessChangeRequestsApplyBody, mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutput, ConsumerMagicMcpManagerAccessChangeRequestsRejectOutput, mapConsumerMagicMcpManagerAccessChangeRequestsRejectBody, ConsumerMagicMcpManagerAccessChangeRequestsRejectBody

class MetorialConsumerMagicMcpManagerAccessChangeRequestsEndpoint(BaseMetorialEndpoint):
    """The magic MCP manager lets you change which integrations and tools an app can use. Apps send you links to it when they need you to connect an account or confirm a change."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def apply(self, access_change_request_id: str, *, token: str, skip_future_confirmation: Optional[bool] = None) -> ConsumerMagicMcpManagerAccessChangeRequestsApplyOutput:
        """
    Apply access change request
    Applies a change an app asked you to confirm. The app can use the new access right away.

    :param access_change_request_id: str
    :param token: str
    :param skip_future_confirmation: Optional[bool] (optional)
    :return: ConsumerMagicMcpManagerAccessChangeRequestsApplyOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["token"] = token
        if skip_future_confirmation is not None:
            body_dict["skip_future_confirmation"] = skip_future_confirmation

        request = MetorialRequest(
            path=['consumer', 'magic-mcp-manager', 'access-change-requests', access_change_request_id, 'apply'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutput.from_dict)

    def reject(self, access_change_request_id: str, *, token: str) -> ConsumerMagicMcpManagerAccessChangeRequestsRejectOutput:
        """
    Reject access change request
    Declines a change an app asked you to confirm. The app keeps its current access.

    :param access_change_request_id: str
    :param token: str
    :return: ConsumerMagicMcpManagerAccessChangeRequestsRejectOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["token"] = token

        request = MetorialRequest(
            path=['consumer', 'magic-mcp-manager', 'access-change-requests', access_change_request_id, 'reject'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutput.from_dict)