from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceSkillsRecentListOutput, DashboardInstanceSkillsRecentListOutput, mapDashboardInstanceSkillsRecentListQuery, DashboardInstanceSkillsRecentListQuery

class MetorialDashboardInstanceSkillsRecentEndpoint(BaseMetorialEndpoint):
    """A skill is a reusable composition of provider and integration capabilities."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None) -> DashboardInstanceSkillsRecentListOutput:
        """
    List recent skills
    Returns the skills you most recently opened, created, edited or read through MCP, newest first. Requires a member or consumer caller.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :return: DashboardInstanceSkillsRecentListOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if limit is not None:
            query_dict["limit"] = limit

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'skills', 'recent'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceSkillsRecentListOutput.from_dict)