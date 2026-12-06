from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayRulesetsListOutput, DashboardInstanceAiGatewayRulesetsListOutput, mapDashboardInstanceAiGatewayRulesetsListQuery, DashboardInstanceAiGatewayRulesetsListQuery, mapDashboardInstanceAiGatewayRulesetsGetOutput, DashboardInstanceAiGatewayRulesetsGetOutput, mapDashboardInstanceAiGatewayRulesetsCreateOutput, DashboardInstanceAiGatewayRulesetsCreateOutput, mapDashboardInstanceAiGatewayRulesetsCreateBody, DashboardInstanceAiGatewayRulesetsCreateBody, mapDashboardInstanceAiGatewayRulesetsUpdateOutput, DashboardInstanceAiGatewayRulesetsUpdateOutput, mapDashboardInstanceAiGatewayRulesetsUpdateBody, DashboardInstanceAiGatewayRulesetsUpdateBody, mapDashboardInstanceAiGatewayRulesetsDeleteOutput, DashboardInstanceAiGatewayRulesetsDeleteOutput, mapDashboardInstanceAiGatewayRulesetsReorderOutput, DashboardInstanceAiGatewayRulesetsReorderOutput, mapDashboardInstanceAiGatewayRulesetsReorderBody, DashboardInstanceAiGatewayRulesetsReorderBody

class MetorialDashboardInstanceAiGatewayRulesetsEndpoint(BaseMetorialEndpoint):
    """A ruleset bundles guardrails, caching, data handling, limits and model access. Shared rulesets are assigned to consumers, consumer groups and tokens. When a request is made, the rules of the token, its consumer, their groups and the global ruleset are combined, with rules closer to the token winning unless a ruleset enforces them."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, id: Optional[Union[str, List[str]]] = None, search: Optional[str] = None) -> DashboardInstanceAiGatewayRulesetsListOutput:
        """
    List AI gateway rulesets
    Returns a paginated list of shared rulesets in priority order, with the global ruleset first if it exists. The custom rules of tokens and consumers are listed with the custom rules endpoints.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :param search: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayRulesetsListOutput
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
        if id is not None:
            query_dict["id"] = id
        if search is not None:
            query_dict["search"] = search

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayRulesetsListOutput.from_dict)

    def get(self, instance_id: str, ruleset_id: str) -> DashboardInstanceAiGatewayRulesetsGetOutput:
        """
    Get AI gateway ruleset
    Retrieves a ruleset with its rules and the number of limits and assignments.

    :param instance_id: str
    :param ruleset_id: str
    :return: DashboardInstanceAiGatewayRulesetsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets', ruleset_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayRulesetsGetOutput.from_dict)

    def create(self, instance_id: str, *, name: str, description: Optional[str] = None, config: Optional[Dict[str, Any]] = None) -> DashboardInstanceAiGatewayRulesetsCreateOutput:
        """
    Create AI gateway ruleset
    Creates a shared ruleset. It does nothing until you assign it to consumers, groups or tokens. Add limits and model access rules with their endpoints, using the ruleset ID.

    :param instance_id: str
    :param name: str
    :param description: Optional[str] (optional)
    :param config: Optional[Dict[str, Any]] (optional)
    :return: DashboardInstanceAiGatewayRulesetsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if config is not None:
            body_dict["config"] = config

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayRulesetsCreateOutput.from_dict)

    def update(self, instance_id: str, ruleset_id: str, *, name: Optional[str] = None, description: Optional[str] = None, config: Optional[Dict[str, Any]] = None) -> DashboardInstanceAiGatewayRulesetsUpdateOutput:
        """
    Update AI gateway ruleset
    Updates the name, description or rules of a ruleset. Each section of `config` you send replaces that section. Changes apply to new requests within seconds.

    :param instance_id: str
    :param ruleset_id: str
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :param config: Optional[Dict[str, Any]] (optional)
    :return: DashboardInstanceAiGatewayRulesetsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if config is not None:
            body_dict["config"] = config

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets', ruleset_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayRulesetsUpdateOutput.from_dict)

    def delete(self, instance_id: str, ruleset_id: str) -> DashboardInstanceAiGatewayRulesetsDeleteOutput:
        """
    Delete AI gateway ruleset
    Deletes a ruleset together with its limits, model access rules and assignments. Requests that relied on it fall back to the remaining rulesets.

    :param instance_id: str
    :param ruleset_id: str
    :return: DashboardInstanceAiGatewayRulesetsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets', ruleset_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayRulesetsDeleteOutput.from_dict)

    def reorder(self, instance_id: str, ruleset_id: str, *, before_ruleset_id: Optional[str] = None, after_ruleset_id: Optional[str] = None) -> DashboardInstanceAiGatewayRulesetsReorderOutput:
        """
    Reorder AI gateway ruleset
    Moves a shared ruleset in the priority order. When two shared rulesets assigned to the same subject disagree, the one listed first wins. Pass the ruleset to place it before or after.

    :param instance_id: str
    :param ruleset_id: str
    :param before_ruleset_id: Optional[str] (optional)
    :param after_ruleset_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayRulesetsReorderOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if before_ruleset_id is not None:
            body_dict["before_ruleset_id"] = before_ruleset_id
        if after_ruleset_id is not None:
            body_dict["after_ruleset_id"] = after_ruleset_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets', ruleset_id, 'reorder'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayRulesetsReorderOutput.from_dict)