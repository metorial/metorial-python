from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayCustomRulesGetOutput, DashboardInstanceAiGatewayCustomRulesGetOutput, mapDashboardInstanceAiGatewayCustomRulesGetQuery, DashboardInstanceAiGatewayCustomRulesGetQuery, mapDashboardInstanceAiGatewayCustomRulesUpdateOutput, DashboardInstanceAiGatewayCustomRulesUpdateOutput, mapDashboardInstanceAiGatewayCustomRulesUpdateBody, DashboardInstanceAiGatewayCustomRulesUpdateBody

class MetorialDashboardInstanceAiGatewayCustomRulesEndpoint(BaseMetorialEndpoint):
    """Every token and consumer can carry custom rules of its own, and the instance has global rules. They are rulesets that are created the first time you set a rule and cannot be assigned to anyone else."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, *, scope: str, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, token_id: Optional[str] = None, consumer_id: Optional[str] = None) -> DashboardInstanceAiGatewayCustomRulesGetOutput:
        """
    List AI gateway custom rules
    Returns the custom ruleset of the global rules, a token or a consumer as a list that is empty until a rule has been set.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param scope: str
    :param token_id: Optional[str] (optional)
    :param consumer_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayCustomRulesGetOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if limit is not None:
            query_dict["limit"] = limit
        if after is not None:
            query_dict["after"] = after
        if before is not None:
            query_dict["before"] = before
        if cursor is not None:
            query_dict["cursor"] = cursor
        if order is not None:
            query_dict["order"] = order
        query_dict["scope"] = scope
        if token_id is not None:
            query_dict["token_id"] = token_id
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-rules'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayCustomRulesGetOutput.from_dict)

    def update(self, instance_id: str, *, scope: str, config: Dict[str, Any], token_id: Optional[str] = None, consumer_id: Optional[str] = None) -> DashboardInstanceAiGatewayCustomRulesUpdateOutput:
        """
    Update AI gateway custom rules
    Sets the rules of the global ruleset, a token or a consumer, creating the ruleset on first use. Each section of `config` you send replaces that section.

    :param instance_id: str
    :param scope: str
    :param token_id: Optional[str] (optional)
    :param consumer_id: Optional[str] (optional)
    :param config: Dict[str, Any]
    :return: DashboardInstanceAiGatewayCustomRulesUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["scope"] = scope
        if token_id is not None:
            body_dict["token_id"] = token_id
        if consumer_id is not None:
            body_dict["consumer_id"] = consumer_id
        body_dict["config"] = config

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-rules'],
            body=body_dict
        )
        return self._put(request).transform(mapDashboardInstanceAiGatewayCustomRulesUpdateOutput.from_dict)