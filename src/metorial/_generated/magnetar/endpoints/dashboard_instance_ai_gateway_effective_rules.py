from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayEffectiveRulesGetOutput, DashboardInstanceAiGatewayEffectiveRulesGetOutput, mapDashboardInstanceAiGatewayEffectiveRulesGetQuery, DashboardInstanceAiGatewayEffectiveRulesGetQuery

class MetorialDashboardInstanceAiGatewayEffectiveRulesEndpoint(BaseMetorialEndpoint):
    """The effective rules show what a token, a consumer or the whole instance ends up with after every ruleset that applies has been combined, and which ruleset decided each rule."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, *, subject_kind: str, subject_id: Optional[str] = None) -> DashboardInstanceAiGatewayEffectiveRulesGetOutput:
        """
    Get AI gateway effective rules
    Resolves the rulesets that apply to a token, a consumer or the instance, and returns the combined guardrails, caching, data handling and limits with the rulesets that decided them.

    :param instance_id: str
    :param subject_kind: str
    :param subject_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayEffectiveRulesGetOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        query_dict["subject_kind"] = subject_kind
        if subject_id is not None:
            query_dict["subject_id"] = subject_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'effective-rules'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayEffectiveRulesGetOutput.from_dict)