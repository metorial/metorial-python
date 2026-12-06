from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayModelAccessRulesListOutput, DashboardInstanceAiGatewayModelAccessRulesListOutput, mapDashboardInstanceAiGatewayModelAccessRulesListQuery, DashboardInstanceAiGatewayModelAccessRulesListQuery, mapDashboardInstanceAiGatewayModelAccessRulesGetOutput, DashboardInstanceAiGatewayModelAccessRulesGetOutput, mapDashboardInstanceAiGatewayModelAccessRulesCreateOutput, DashboardInstanceAiGatewayModelAccessRulesCreateOutput, mapDashboardInstanceAiGatewayModelAccessRulesCreateBody, DashboardInstanceAiGatewayModelAccessRulesCreateBody, mapDashboardInstanceAiGatewayModelAccessRulesUpdateOutput, DashboardInstanceAiGatewayModelAccessRulesUpdateOutput, mapDashboardInstanceAiGatewayModelAccessRulesUpdateBody, DashboardInstanceAiGatewayModelAccessRulesUpdateBody, mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutput, DashboardInstanceAiGatewayModelAccessRulesDeleteOutput, mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput, DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput, mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyBody, DashboardInstanceAiGatewayModelAccessRulesDeleteManyBody

class MetorialDashboardInstanceAiGatewayModelAccessRulesEndpoint(BaseMetorialEndpoint):
    """Model access decides which models and providers the AI gateway lets requests use. Each ruleset has a policy with defaults for models and providers, and rules that allow or block a lab, model family, model, virtual model or provider. The most specific matching rule decides, and every ruleset that applies to a request has to allow it, unless a closer one overrides it."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, scope: Optional[str] = None, token_id: Optional[str] = None, consumer_id: Optional[str] = None, ruleset_id: Optional[str] = None, target_kind: Optional[Union[str, List[str]]] = None, effect: Optional[Union[str, List[str]]] = None, search: Optional[str] = None, id: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAiGatewayModelAccessRulesListOutput:
        """
    List AI gateway model access rules
    Returns a paginated list of model access rules. Without `scope`, `token_id`, `consumer_id` or `ruleset_id`, the rules of every ruleset are returned.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param scope: Optional[str] (optional)
    :param token_id: Optional[str] (optional)
    :param consumer_id: Optional[str] (optional)
    :param ruleset_id: Optional[str] (optional)
    :param target_kind: Optional[Union[str, List[str]]] (optional)
    :param effect: Optional[Union[str, List[str]]] (optional)
    :param search: Optional[str] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAiGatewayModelAccessRulesListOutput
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
        if scope is not None:
            query_dict["scope"] = scope
        if token_id is not None:
            query_dict["token_id"] = token_id
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id
        if ruleset_id is not None:
            query_dict["ruleset_id"] = ruleset_id
        if target_kind is not None:
            query_dict["target_kind"] = target_kind
        if effect is not None:
            query_dict["effect"] = effect
        if search is not None:
            query_dict["search"] = search
        if id is not None:
            query_dict["id"] = id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'rules'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayModelAccessRulesListOutput.from_dict)

    def get(self, instance_id: str, rule_id: str) -> DashboardInstanceAiGatewayModelAccessRulesGetOutput:
        """
    Get AI gateway model access rule
    Retrieves a model access rule.

    :param instance_id: str
    :param rule_id: str
    :return: DashboardInstanceAiGatewayModelAccessRulesGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'rules', rule_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayModelAccessRulesGetOutput.from_dict)

    def create(self, instance_id: str, *, scope: str, rules: List[Dict[str, Any]], token_id: Optional[str] = None, consumer_id: Optional[str] = None, ruleset_id: Optional[str] = None) -> DashboardInstanceAiGatewayModelAccessRulesCreateOutput:
        """
    Set AI gateway model access rules
    Creates up to 500 rules for one owner at once. A target that already has a rule for the owner gets its effect and note replaced, so sending the same list twice changes nothing. Targets must exist in the model catalog.

    :param instance_id: str
    :param scope: str
    :param token_id: Optional[str] (optional)
    :param consumer_id: Optional[str] (optional)
    :param ruleset_id: Optional[str] (optional)
    :param rules: List[Dict[str, Any]]
    :return: DashboardInstanceAiGatewayModelAccessRulesCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["scope"] = scope
        if token_id is not None:
            body_dict["token_id"] = token_id
        if consumer_id is not None:
            body_dict["consumer_id"] = consumer_id
        if ruleset_id is not None:
            body_dict["ruleset_id"] = ruleset_id
        body_dict["rules"] = rules

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'rules'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayModelAccessRulesCreateOutput.from_dict)

    def update(self, instance_id: str, rule_id: str, *, effect: Optional[str] = None, enforced: Optional[bool] = None, note: Optional[str] = None) -> DashboardInstanceAiGatewayModelAccessRulesUpdateOutput:
        """
    Update AI gateway model access rule
    Updates a rule’s effect, enforcement or note. Omitted fields keep their current value. The owner and target cannot be changed.

    :param instance_id: str
    :param rule_id: str
    :param effect: Optional[str] (optional)
    :param enforced: Optional[bool] (optional)
    :param note: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayModelAccessRulesUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if effect is not None:
            body_dict["effect"] = effect
        if enforced is not None:
            body_dict["enforced"] = enforced
        if note is not None:
            body_dict["note"] = note

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'rules', rule_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayModelAccessRulesUpdateOutput.from_dict)

    def delete(self, instance_id: str, rule_id: str) -> DashboardInstanceAiGatewayModelAccessRulesDeleteOutput:
        """
    Delete AI gateway model access rule
    Permanently deletes a rule. Requests it matched fall back to a less specific rule or the owner’s default.

    :param instance_id: str
    :param rule_id: str
    :return: DashboardInstanceAiGatewayModelAccessRulesDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'rules', rule_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayModelAccessRulesDeleteOutput.from_dict)

    def delete_many(self, instance_id: str, *, rule_ids: List[str]) -> DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput:
        """
    Delete AI gateway model access rules
    Permanently deletes up to 500 rules at once. Fails without deleting anything when one of the IDs does not exist.

    :param instance_id: str
    :param rule_ids: List[str]
    :return: DashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["rule_ids"] = rule_ids

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'rules', 'delete'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayModelAccessRulesDeleteManyOutput.from_dict)