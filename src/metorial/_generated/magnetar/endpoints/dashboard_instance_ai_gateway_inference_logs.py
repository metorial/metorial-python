from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayInferenceLogsListOutput, DashboardInstanceAiGatewayInferenceLogsListOutput, mapDashboardInstanceAiGatewayInferenceLogsListQuery, DashboardInstanceAiGatewayInferenceLogsListQuery, mapDashboardInstanceAiGatewayInferenceLogsGetOutput, DashboardInstanceAiGatewayInferenceLogsGetOutput, mapDashboardInstanceAiGatewayInferenceLogsGetQuery, DashboardInstanceAiGatewayInferenceLogsGetQuery, mapDashboardInstanceAiGatewayInferenceLogsDeleteOutput, DashboardInstanceAiGatewayInferenceLogsDeleteOutput

class MetorialDashboardInstanceAiGatewayInferenceLogsEndpoint(BaseMetorialEndpoint):
    """A record of every request made through the AI gateway: the model and provider used, tokens, cost, timing and errors. Kept for the configured log retention."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, token_id: Optional[Union[str, List[str]]] = None, consumer_id: Optional[Union[str, List[str]]] = None, session_id: Optional[Union[str, List[str]]] = None, conversation_id: Optional[Union[str, List[str]]] = None, request_class: Optional[Union[str, List[str]]] = None, unattributed_background: Optional[bool] = None, model: Optional[Union[str, List[str]]] = None, virtual_model_id: Optional[Union[str, List[str]]] = None, rule_id: Optional[Union[str, List[str]]] = None, provider: Optional[Union[str, List[str]]] = None, provider_connection_id: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None, source: Optional[Union[str, List[str]]] = None, cache_hit: Optional[bool] = None, guardrail_check: Optional[str] = None, guardrail_action: Optional[str] = None, id: Optional[Union[str, List[str]]] = None, from_: Optional[datetime] = None, to: Optional[datetime] = None, request_id: Optional[str] = None) -> DashboardInstanceAiGatewayInferenceLogsListOutput:
        """
    List AI gateway inference logs
    Returns inference logs, newest first, without request and response content. after pages towards older logs and before towards newer ones.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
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
    :param id: Optional[Union[str, List[str]]] (optional)
    :param from_: Optional[datetime] (optional)
    :param to: Optional[datetime] (optional)
    :param request_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayInferenceLogsListOutput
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
        if id is not None:
            query_dict["id"] = id
        if from_ is not None:
            query_dict["from"] = from_
        if to is not None:
            query_dict["to"] = to
        if request_id is not None:
            query_dict["request_id"] = request_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'inference-logs'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayInferenceLogsListOutput.from_dict)

    def get(self, instance_id: str, inference_log_id: str, *, include_content: Optional[bool] = None) -> DashboardInstanceAiGatewayInferenceLogsGetOutput:
        """
    Get AI gateway inference log
    Retrieves an inference log by ID. Request and response content is only returned when include_content is set.

    :param instance_id: str
    :param inference_log_id: str
    :param include_content: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayInferenceLogsGetOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if include_content is not None:
            query_dict["include_content"] = include_content

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'inference-logs', inference_log_id],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayInferenceLogsGetOutput.from_dict)

    def delete(self, instance_id: str, inference_log_id: str) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutput:
        """
    Delete AI gateway inference log
    Permanently deletes an inference log and its stored request and response content. Usage totals computed from the log change accordingly.

    :param instance_id: str
    :param inference_log_id: str
    :return: DashboardInstanceAiGatewayInferenceLogsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'inference-logs', inference_log_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayInferenceLogsDeleteOutput.from_dict)