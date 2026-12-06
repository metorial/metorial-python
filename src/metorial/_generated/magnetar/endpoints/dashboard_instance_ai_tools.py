from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiToolsListOutput, DashboardInstanceAiToolsListOutput, mapDashboardInstanceAiToolsListQuery, DashboardInstanceAiToolsListQuery, mapDashboardInstanceAiToolsGetOutput, DashboardInstanceAiToolsGetOutput

class MetorialDashboardInstanceAiToolsEndpoint(BaseMetorialEndpoint):
    """An AI tool is an assistant, coding agent or local model runner that Metorial Desktop can find on enrolled devices. Each tool is sanctioned, not sanctioned or unreviewed per instance."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, policy_status: Optional[Union[str, List[str]]] = None, detected: Optional[bool] = None) -> DashboardInstanceAiToolsListOutput:
        """
    List AI tools
    Returns every AI tool in the detection catalog with its approval status and how many devices and people have it, most widely found first. The list is not paginated.

    :param instance_id: str
    :param policy_status: Optional[Union[str, List[str]]] (optional)
    :param detected: Optional[bool] (optional)
    :return: DashboardInstanceAiToolsListOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if policy_status is not None:
            query_dict["policy_status"] = policy_status
        if detected is not None:
            query_dict["detected"] = detected

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-tools'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiToolsListOutput.from_dict)

    def get(self, instance_id: str, tool_key: str) -> DashboardInstanceAiToolsGetOutput:
        """
    Get AI tool
    Retrieves an AI tool with its approval status and usage in the instance.

    :param instance_id: str
    :param tool_key: str
    :return: DashboardInstanceAiToolsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-tools', tool_key]
        )
        return self._get(request).transform(mapDashboardInstanceAiToolsGetOutput.from_dict)