from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayUsageBreakdownOutput, DashboardInstanceAiGatewayUsageBreakdownOutput, mapDashboardInstanceAiGatewayUsageBreakdownQuery, DashboardInstanceAiGatewayUsageBreakdownQuery, mapDashboardInstanceAiGatewayUsageTimelineOutput, DashboardInstanceAiGatewayUsageTimelineOutput, mapDashboardInstanceAiGatewayUsageTimelineQuery, DashboardInstanceAiGatewayUsageTimelineQuery

class MetorialDashboardInstanceAiGatewayUsageEndpoint(BaseMetorialEndpoint):
    """Requests, tokens, cost and latency of the AI gateway, in total, per group or over time. Built from inference logs, so it covers the configured log retention."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def breakdown(self, instance_id: str, *, from_: datetime, to: datetime, token_id: Optional[Union[str, List[str]]] = None, consumer_id: Optional[Union[str, List[str]]] = None, session_id: Optional[Union[str, List[str]]] = None, conversation_id: Optional[Union[str, List[str]]] = None, request_class: Optional[Union[str, List[str]]] = None, unattributed_background: Optional[bool] = None, model: Optional[Union[str, List[str]]] = None, virtual_model_id: Optional[Union[str, List[str]]] = None, rule_id: Optional[Union[str, List[str]]] = None, provider: Optional[Union[str, List[str]]] = None, provider_connection_id: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None, source: Optional[Union[str, List[str]]] = None, cache_hit: Optional[bool] = None, guardrail_check: Optional[str] = None, guardrail_action: Optional[str] = None, group_by: Optional[str] = None, order_by: Optional[str] = None, limit: Optional[float] = None, compare_to_previous: Optional[bool] = None) -> DashboardInstanceAiGatewayUsageBreakdownOutput:
        """
    Get AI gateway usage breakdown
    Returns usage totals for a range, optionally grouped by a dimension such as model or token. Groups past the limit are summed into other.

    :param instance_id: str
    :param from_: datetime
    :param to: datetime
    :param token_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_id: Optional[Union[str, List[str]]] (optional)
    :param session_id: Optional[Union[str, List[str]]] (optional)
    :param conversation_id: Optional[Union[str, List[str]]] (optional)
    :param request_class: Optional[Union[str, List[str]]] (optional)
    :param unattributed_background: Optional[bool] (optional)
    :param model: Optional[Union[str, List[str]]] (optional)
    :param virtual_model_id: Optional[Union[str, List[str]]] (optional)
    :param rule_id: Optional[Union[str, List[str]]] (optional)
    :param provider: Optional[Union[str, List[str]]] (optional)
    :param provider_connection_id: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :param source: Optional[Union[str, List[str]]] (optional)
    :param cache_hit: Optional[bool] (optional)
    :param guardrail_check: Optional[str] (optional)
    :param guardrail_action: Optional[str] (optional)
    :param group_by: Optional[str] (optional)
    :param order_by: Optional[str] (optional)
    :param limit: Optional[float] (optional)
    :param compare_to_previous: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayUsageBreakdownOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        query_dict["from"] = from_
        query_dict["to"] = to
        if token_id is not None:
            query_dict["token_id"] = token_id
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id
        if session_id is not None:
            query_dict["session_id"] = session_id
        if conversation_id is not None:
            query_dict["conversation_id"] = conversation_id
        if request_class is not None:
            query_dict["request_class"] = request_class
        if unattributed_background is not None:
            query_dict["unattributed_background"] = unattributed_background
        if model is not None:
            query_dict["model"] = model
        if virtual_model_id is not None:
            query_dict["virtual_model_id"] = virtual_model_id
        if rule_id is not None:
            query_dict["rule_id"] = rule_id
        if provider is not None:
            query_dict["provider"] = provider
        if provider_connection_id is not None:
            query_dict["provider_connection_id"] = provider_connection_id
        if status is not None:
            query_dict["status"] = status
        if source is not None:
            query_dict["source"] = source
        if cache_hit is not None:
            query_dict["cache_hit"] = cache_hit
        if guardrail_check is not None:
            query_dict["guardrail_check"] = guardrail_check
        if guardrail_action is not None:
            query_dict["guardrail_action"] = guardrail_action
        if group_by is not None:
            query_dict["group_by"] = group_by
        if order_by is not None:
            query_dict["order_by"] = order_by
        if limit is not None:
            query_dict["limit"] = limit
        if compare_to_previous is not None:
            query_dict["compare_to_previous"] = compare_to_previous

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'usage', 'breakdown'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayUsageBreakdownOutput.from_dict)

    def timeline(self, instance_id: str, *, from_: datetime, to: datetime, token_id: Optional[Union[str, List[str]]] = None, consumer_id: Optional[Union[str, List[str]]] = None, session_id: Optional[Union[str, List[str]]] = None, conversation_id: Optional[Union[str, List[str]]] = None, request_class: Optional[Union[str, List[str]]] = None, unattributed_background: Optional[bool] = None, model: Optional[Union[str, List[str]]] = None, virtual_model_id: Optional[Union[str, List[str]]] = None, rule_id: Optional[Union[str, List[str]]] = None, provider: Optional[Union[str, List[str]]] = None, provider_connection_id: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None, source: Optional[Union[str, List[str]]] = None, cache_hit: Optional[bool] = None, guardrail_check: Optional[str] = None, guardrail_action: Optional[str] = None, interval: Optional[str] = None, group_by: Optional[str] = None) -> DashboardInstanceAiGatewayUsageTimelineOutput:
        """
    Get AI gateway usage timeline
    Returns usage in fixed-width buckets aligned to UTC, oldest first, optionally split into series by a dimension. A range can span at most 1500 buckets.

    :param instance_id: str
    :param from_: datetime
    :param to: datetime
    :param token_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_id: Optional[Union[str, List[str]]] (optional)
    :param session_id: Optional[Union[str, List[str]]] (optional)
    :param conversation_id: Optional[Union[str, List[str]]] (optional)
    :param request_class: Optional[Union[str, List[str]]] (optional)
    :param unattributed_background: Optional[bool] (optional)
    :param model: Optional[Union[str, List[str]]] (optional)
    :param virtual_model_id: Optional[Union[str, List[str]]] (optional)
    :param rule_id: Optional[Union[str, List[str]]] (optional)
    :param provider: Optional[Union[str, List[str]]] (optional)
    :param provider_connection_id: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :param source: Optional[Union[str, List[str]]] (optional)
    :param cache_hit: Optional[bool] (optional)
    :param guardrail_check: Optional[str] (optional)
    :param guardrail_action: Optional[str] (optional)
    :param interval: Optional[str] (optional)
    :param group_by: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayUsageTimelineOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        query_dict["from"] = from_
        query_dict["to"] = to
        if token_id is not None:
            query_dict["token_id"] = token_id
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id
        if session_id is not None:
            query_dict["session_id"] = session_id
        if conversation_id is not None:
            query_dict["conversation_id"] = conversation_id
        if request_class is not None:
            query_dict["request_class"] = request_class
        if unattributed_background is not None:
            query_dict["unattributed_background"] = unattributed_background
        if model is not None:
            query_dict["model"] = model
        if virtual_model_id is not None:
            query_dict["virtual_model_id"] = virtual_model_id
        if rule_id is not None:
            query_dict["rule_id"] = rule_id
        if provider is not None:
            query_dict["provider"] = provider
        if provider_connection_id is not None:
            query_dict["provider_connection_id"] = provider_connection_id
        if status is not None:
            query_dict["status"] = status
        if source is not None:
            query_dict["source"] = source
        if cache_hit is not None:
            query_dict["cache_hit"] = cache_hit
        if guardrail_check is not None:
            query_dict["guardrail_check"] = guardrail_check
        if guardrail_action is not None:
            query_dict["guardrail_action"] = guardrail_action
        if interval is not None:
            query_dict["interval"] = interval
        if group_by is not None:
            query_dict["group_by"] = group_by

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'usage', 'timeline'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayUsageTimelineOutput.from_dict)