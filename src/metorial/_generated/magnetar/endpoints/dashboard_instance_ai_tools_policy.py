from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiToolsPolicyUpdateOutput, DashboardInstanceAiToolsPolicyUpdateOutput, mapDashboardInstanceAiToolsPolicyUpdateBody, DashboardInstanceAiToolsPolicyUpdateBody

class MetorialDashboardInstanceAiToolsPolicyEndpoint(BaseMetorialEndpoint):
    """An AI tool is an assistant, coding agent or local model runner that Metorial Desktop can find on enrolled devices. Each tool is sanctioned, not sanctioned or unreviewed per instance."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def update(self, instance_id: str, tool_key: str, *, status: Optional[str] = None, note: Optional[str] = None) -> DashboardInstanceAiToolsPolicyUpdateOutput:
        """
    Update AI tool policy
    Sanctions an AI tool for the instance, or marks it not sanctioned or unreviewed. Omitted fields keep their current value. Devices are not changed; the status only labels what they report.

    :param instance_id: str
    :param tool_key: str
    :param status: Optional[str] (optional)
    :param note: Optional[str] (optional)
    :return: DashboardInstanceAiToolsPolicyUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if status is not None:
            body_dict["status"] = status
        if note is not None:
            body_dict["note"] = note

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-tools', tool_key, 'policy'],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiToolsPolicyUpdateOutput.from_dict)