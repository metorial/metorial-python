from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayLogDrainsListOutput, DashboardInstanceAiGatewayLogDrainsListOutput, mapDashboardInstanceAiGatewayLogDrainsListQuery, DashboardInstanceAiGatewayLogDrainsListQuery, mapDashboardInstanceAiGatewayLogDrainsGetOutput, DashboardInstanceAiGatewayLogDrainsGetOutput, mapDashboardInstanceAiGatewayLogDrainsCreateOutput, DashboardInstanceAiGatewayLogDrainsCreateOutput, mapDashboardInstanceAiGatewayLogDrainsCreateBody, DashboardInstanceAiGatewayLogDrainsCreateBody, mapDashboardInstanceAiGatewayLogDrainsUpdateOutput, DashboardInstanceAiGatewayLogDrainsUpdateOutput, mapDashboardInstanceAiGatewayLogDrainsUpdateBody, DashboardInstanceAiGatewayLogDrainsUpdateBody, mapDashboardInstanceAiGatewayLogDrainsRotateSecretOutput, DashboardInstanceAiGatewayLogDrainsRotateSecretOutput, mapDashboardInstanceAiGatewayLogDrainsDeleteOutput, DashboardInstanceAiGatewayLogDrainsDeleteOutput

class MetorialDashboardInstanceAiGatewayLogDrainsEndpoint(BaseMetorialEndpoint):
    """Destinations the AI gateway streams inference logs to as requests complete: an HTTPS webhook, an OpenTelemetry collector, Datadog, Splunk or an S3 bucket. A drain receives requests made after it was created; use exports for earlier logs. An instance can have up to 5 drains."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, id: Optional[Union[str, List[str]]] = None, provider: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAiGatewayLogDrainsListOutput:
        """
    List AI gateway log drains
    Returns a paginated list of log drains. Deleted drains are not included.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :param provider: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAiGatewayLogDrainsListOutput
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
        if provider is not None:
            query_dict["provider"] = provider
        if status is not None:
            query_dict["status"] = status

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'log-drains'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayLogDrainsListOutput.from_dict)

    def get(self, instance_id: str, log_drain_id: str) -> DashboardInstanceAiGatewayLogDrainsGetOutput:
        """
    Get AI gateway log drain
    Retrieves a log drain by ID. Its secret is never returned.

    :param instance_id: str
    :param log_drain_id: str
    :return: DashboardInstanceAiGatewayLogDrainsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'log-drains', log_drain_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayLogDrainsGetOutput.from_dict)

    def create(self, instance_id: str, *, name: str, provider: str, config: Dict[str, Any], secret: Optional[Dict[str, Any]] = None, filter: Optional[Dict[str, Any]] = None, include_content: Optional[bool] = None) -> DashboardInstanceAiGatewayLogDrainsCreateOutput:
        """
    Create AI gateway log drain
    Creates a log drain. Webhook drains generate a signing secret, which is only returned in this response.

    :param instance_id: str
    :param name: str
    :param provider: str
    :param config: Dict[str, Any]
    :param secret: Optional[Dict[str, Any]] (optional)
    :param filter: Optional[Dict[str, Any]] (optional)
    :param include_content: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayLogDrainsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["name"] = name
        body_dict["provider"] = provider
        body_dict["config"] = config
        if secret is not None:
            body_dict["secret"] = secret
        if filter is not None:
            body_dict["filter"] = filter
        if include_content is not None:
            body_dict["include_content"] = include_content

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'log-drains'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayLogDrainsCreateOutput.from_dict)

    def update(self, instance_id: str, log_drain_id: str, *, name: Optional[str] = None, config: Optional[Dict[str, Any]] = None, secret: Optional[Dict[str, Any]] = None, filter: Optional[Dict[str, Any]] = None, include_content: Optional[bool] = None, status: Optional[str] = None) -> DashboardInstanceAiGatewayLogDrainsUpdateOutput:
        """
    Update AI gateway log drain
    Updates a log drain, pauses it or resumes it. Resuming also restarts a drain that was paused because delivery kept failing.

    :param instance_id: str
    :param log_drain_id: str
    :param name: Optional[str] (optional)
    :param config: Optional[Dict[str, Any]] (optional)
    :param secret: Optional[Dict[str, Any]] (optional)
    :param filter: Optional[Dict[str, Any]] (optional)
    :param include_content: Optional[bool] (optional)
    :param status: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayLogDrainsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if config is not None:
            body_dict["config"] = config
        if secret is not None:
            body_dict["secret"] = secret
        if filter is not None:
            body_dict["filter"] = filter
        if include_content is not None:
            body_dict["include_content"] = include_content
        if status is not None:
            body_dict["status"] = status

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'log-drains', log_drain_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayLogDrainsUpdateOutput.from_dict)

    def rotate_secret(self, instance_id: str, log_drain_id: str) -> DashboardInstanceAiGatewayLogDrainsRotateSecretOutput:
        """
    Rotate AI gateway log drain signing secret
    Replaces the signing secret of a webhook drain. The new secret is only returned in this response, and the old one stops working immediately.

    :param instance_id: str
    :param log_drain_id: str
    :return: DashboardInstanceAiGatewayLogDrainsRotateSecretOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'log-drains', log_drain_id, 'rotate-secret']
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayLogDrainsRotateSecretOutput.from_dict)

    def delete(self, instance_id: str, log_drain_id: str) -> DashboardInstanceAiGatewayLogDrainsDeleteOutput:
        """
    Delete AI gateway log drain
    Deletes a log drain. Delivery stops and its secret is discarded.

    :param instance_id: str
    :param log_drain_id: str
    :return: DashboardInstanceAiGatewayLogDrainsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'log-drains', log_drain_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayLogDrainsDeleteOutput.from_dict)