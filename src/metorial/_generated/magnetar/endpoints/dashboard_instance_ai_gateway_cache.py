from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayCachePurgeOutput, DashboardInstanceAiGatewayCachePurgeOutput, mapDashboardInstanceAiGatewayCachePurgeBody, DashboardInstanceAiGatewayCachePurgeBody

class MetorialDashboardInstanceAiGatewayCacheEndpoint(BaseMetorialEndpoint):
    """The response cache holds model responses the AI gateway stored while response caching is enabled. Repeated identical requests are answered from it without calling the model."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def purge(self, instance_id: str, *, token_id: Optional[str] = None) -> DashboardInstanceAiGatewayCachePurgeOutput:
        """
    Purge AI gateway response cache
    Removes stored responses, so the next matching requests call the model again. Removes every stored response in the instance unless a token is given.

    :param instance_id: str
    :param token_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayCachePurgeOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if token_id is not None:
            body_dict["token_id"] = token_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'cache', 'purge'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayCachePurgeOutput.from_dict)