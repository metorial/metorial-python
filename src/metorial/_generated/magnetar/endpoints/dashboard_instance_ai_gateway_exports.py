from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayExportsCreateOutput, DashboardInstanceAiGatewayExportsCreateOutput, mapDashboardInstanceAiGatewayExportsCreateBody, DashboardInstanceAiGatewayExportsCreateBody, mapDashboardInstanceAiGatewayExportsListOutput, DashboardInstanceAiGatewayExportsListOutput, mapDashboardInstanceAiGatewayExportsListQuery, DashboardInstanceAiGatewayExportsListQuery, mapDashboardInstanceAiGatewayExportsGetOutput, DashboardInstanceAiGatewayExportsGetOutput, mapDashboardInstanceAiGatewayExportsCreateDownloadLinkOutput, DashboardInstanceAiGatewayExportsCreateDownloadLinkOutput

class MetorialDashboardInstanceAiGatewayExportsEndpoint(BaseMetorialEndpoint):
    """An AI gateway export is a CSV or JSONL file of inference logs or usage for a fixed time range. The file is written in the background and deleted with the export after 7 days."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def create(self, instance_id: str, *, kind: str, format: str, from_: Optional[datetime] = None, to: Optional[datetime] = None, token_id: Optional[Union[str, List[str]]] = None, consumer_id: Optional[Union[str, List[str]]] = None, session_id: Optional[Union[str, List[str]]] = None, conversation_id: Optional[Union[str, List[str]]] = None, request_class: Optional[Union[str, List[str]]] = None, unattributed_background: Optional[bool] = None, model: Optional[Union[str, List[str]]] = None, virtual_model_id: Optional[Union[str, List[str]]] = None, rule_id: Optional[Union[str, List[str]]] = None, provider: Optional[Union[str, List[str]]] = None, provider_connection_id: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None, source: Optional[Union[str, List[str]]] = None, cache_hit: Optional[bool] = None, guardrail_check: Optional[str] = None, guardrail_action: Optional[str] = None, group_by: Optional[str] = None, interval: Optional[str] = None, include_content: Optional[bool] = None) -> DashboardInstanceAiGatewayExportsCreateOutput:
        """
    Create AI gateway export
    Creates an export and starts writing its file. Poll the export until it is `completed`, then create a download link for it. Log exports need access to inference logs. At most 3 exports per instance can be in progress.

    :param instance_id: str
    :param kind: str
    :param format: str
    :param from_: Optional[datetime] (optional)
    :param to: Optional[datetime] (optional)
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
    :param interval: Optional[str] (optional)
    :param include_content: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayExportsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["kind"] = kind
        body_dict["format"] = format
        if from_ is not None:
            body_dict["from"] = from_
        if to is not None:
            body_dict["to"] = to
        if token_id is not None:
            body_dict["token_id"] = token_id
        if consumer_id is not None:
            body_dict["consumer_id"] = consumer_id
        if session_id is not None:
            body_dict["session_id"] = session_id
        if conversation_id is not None:
            body_dict["conversation_id"] = conversation_id
        if request_class is not None:
            body_dict["request_class"] = request_class
        if unattributed_background is not None:
            body_dict["unattributed_background"] = unattributed_background
        if model is not None:
            body_dict["model"] = model
        if virtual_model_id is not None:
            body_dict["virtual_model_id"] = virtual_model_id
        if rule_id is not None:
            body_dict["rule_id"] = rule_id
        if provider is not None:
            body_dict["provider"] = provider
        if provider_connection_id is not None:
            body_dict["provider_connection_id"] = provider_connection_id
        if status is not None:
            body_dict["status"] = status
        if source is not None:
            body_dict["source"] = source
        if cache_hit is not None:
            body_dict["cache_hit"] = cache_hit
        if guardrail_check is not None:
            body_dict["guardrail_check"] = guardrail_check
        if guardrail_action is not None:
            body_dict["guardrail_action"] = guardrail_action
        if group_by is not None:
            body_dict["group_by"] = group_by
        if interval is not None:
            body_dict["interval"] = interval
        if include_content is not None:
            body_dict["include_content"] = include_content

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'exports'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayExportsCreateOutput.from_dict)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, id: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAiGatewayExportsListOutput:
        """
    List AI gateway exports
    Returns the exports that have not expired yet, newest first.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAiGatewayExportsListOutput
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

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'exports'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayExportsListOutput.from_dict)

    def get(self, instance_id: str, export_id: str) -> DashboardInstanceAiGatewayExportsGetOutput:
        """
    Get AI gateway export
    Retrieves an AI gateway export.

    :param instance_id: str
    :param export_id: str
    :return: DashboardInstanceAiGatewayExportsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'exports', export_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayExportsGetOutput.from_dict)

    def create_download_link(self, instance_id: str, export_id: str) -> DashboardInstanceAiGatewayExportsCreateDownloadLinkOutput:
        """
    Create AI gateway export download link
    Creates a file link that downloads a `completed` export and expires after 1 hour. Log exports need access to inference logs. Each call creates a new link.

    :param instance_id: str
    :param export_id: str
    :return: DashboardInstanceAiGatewayExportsCreateDownloadLinkOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'exports', export_id, 'download-link']
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayExportsCreateDownloadLinkOutput.from_dict)