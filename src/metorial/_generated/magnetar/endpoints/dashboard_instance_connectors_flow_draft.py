from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsFlowDraftSetOutput, DashboardInstanceConnectorsFlowDraftSetOutput, mapDashboardInstanceConnectorsFlowDraftSetBody, DashboardInstanceConnectorsFlowDraftSetBody

class MetorialDashboardInstanceConnectorsFlowDraftEndpoint(BaseMetorialEndpoint):
    """A connector flow decides which tools, prompts and resources of a connector’s integrations each audience sees, and which checks run on calls. Every connector has one; while it is basic, consumers get every tool of every integration."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def set(self, instance_id: str, connector_id: str, *, draft: Dict[str, Any], expected_revision: float) -> DashboardInstanceConnectorsFlowDraftSetOutput:
        """
    Save connector flow draft
    Replaces the draft of a connector flow. Drafts with problems are saved and the problems returned; connections are unaffected until you publish.

    :param instance_id: str
    :param connector_id: str
    :param draft: Dict[str, Any]
    :param expected_revision: float
    :return: DashboardInstanceConnectorsFlowDraftSetOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["draft"] = draft
        body_dict["expected_revision"] = expected_revision

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'draft'],
            body=body_dict
        )
        return self._put(request).transform(mapDashboardInstanceConnectorsFlowDraftSetOutput.from_dict)