from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsFlowCodeDescribeOutput, DashboardInstanceConnectorsFlowCodeDescribeOutput, mapDashboardInstanceConnectorsFlowCodeDescribeBody, DashboardInstanceConnectorsFlowCodeDescribeBody

class MetorialDashboardInstanceConnectorsFlowCodeEndpoint(BaseMetorialEndpoint):
    """A connector flow decides which tools, prompts and resources of a connector’s integrations each audience sees, and which checks run on calls. Every connector has one; while it is basic, consumers get every tool of every integration."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def describe(self, instance_id: str, connector_id: str, *, source: str) -> DashboardInstanceConnectorsFlowCodeDescribeOutput:
        """
    Describe connector flow code
    Loads the source of a code block and returns what it registers, or why it fails to load. Nothing is saved; use it to check code before saving it to the draft.

    :param instance_id: str
    :param connector_id: str
    :param source: str
    :return: DashboardInstanceConnectorsFlowCodeDescribeOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["source"] = source

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'code', 'describe'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsFlowCodeDescribeOutput.from_dict)