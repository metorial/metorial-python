from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayLimitsListOutput, DashboardInstanceAiGatewayLimitsListOutput, mapDashboardInstanceAiGatewayLimitsListQuery, DashboardInstanceAiGatewayLimitsListQuery, mapDashboardInstanceAiGatewayLimitsGetOutput, DashboardInstanceAiGatewayLimitsGetOutput, mapDashboardInstanceAiGatewayLimitsCreateOutput, DashboardInstanceAiGatewayLimitsCreateOutput, mapDashboardInstanceAiGatewayLimitsCreateBody, DashboardInstanceAiGatewayLimitsCreateBody, mapDashboardInstanceAiGatewayLimitsUpdateOutput, DashboardInstanceAiGatewayLimitsUpdateOutput, mapDashboardInstanceAiGatewayLimitsUpdateBody, DashboardInstanceAiGatewayLimitsUpdateBody, mapDashboardInstanceAiGatewayLimitsDeleteOutput, DashboardInstanceAiGatewayLimitsDeleteOutput

class MetorialDashboardInstanceAiGatewayLimitsEndpoint(BaseMetorialEndpoint):
    """A limit caps what the AI gateway lets through per window, counting requests, tokens or spend. It belongs to a ruleset: the global rules, a shared ruleset assigned to consumers and groups, or the custom rules of one consumer or token."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, scope: Optional[str] = None, token_id: Optional[str] = None, consumer_id: Optional[str] = None, ruleset_id: Optional[str] = None, metric: Optional[Union[str, List[str]]] = None, mode: Optional[Union[str, List[str]]] = None, pool: Optional[Union[str, List[str]]] = None, id: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAiGatewayLimitsListOutput:
        """
    List AI gateway limits
    Returns limits with their current usage. The default list contains global limits. Filter by token, consumer, ruleset or limit ID to list other limits.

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
    :param metric: Optional[Union[str, List[str]]] (optional)
    :param mode: Optional[Union[str, List[str]]] (optional)
    :param pool: Optional[Union[str, List[str]]] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAiGatewayLimitsListOutput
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
        if metric is not None:
            query_dict["metric"] = metric
        if mode is not None:
            query_dict["mode"] = mode
        if pool is not None:
            query_dict["pool"] = pool
        if id is not None:
            query_dict["id"] = id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limits'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayLimitsListOutput.from_dict)

    def get(self, instance_id: str, limit_id: str) -> DashboardInstanceAiGatewayLimitsGetOutput:
        """
    Get AI gateway limit
    Retrieves a limit with its current usage.

    :param instance_id: str
    :param limit_id: str
    :return: DashboardInstanceAiGatewayLimitsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limits', limit_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayLimitsGetOutput.from_dict)

    def create(self, instance_id: str, *, scope: str, metric: str, amount: float, interval: str, token_id: Optional[str] = None, consumer_id: Optional[str] = None, ruleset_id: Optional[str] = None, name: Optional[str] = None, mode: Optional[str] = None, pool: Optional[str] = None, enforced: Optional[bool] = None) -> DashboardInstanceAiGatewayLimitsCreateOutput:
        """
    Create AI gateway limit
    Creates a limit in a ruleset. A limit counts independently of the others, and every limit that applies to a request has to have room left.

    :param instance_id: str
    :param scope: str
    :param token_id: Optional[str] (optional)
    :param consumer_id: Optional[str] (optional)
    :param ruleset_id: Optional[str] (optional)
    :param name: Optional[str] (optional)
    :param metric: str
    :param amount: float
    :param interval: str
    :param mode: Optional[str] (optional)
    :param pool: Optional[str] (optional)
    :param enforced: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayLimitsCreateOutput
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
        if name is not None:
            body_dict["name"] = name
        body_dict["metric"] = metric
        body_dict["amount"] = amount
        body_dict["interval"] = interval
        if mode is not None:
            body_dict["mode"] = mode
        if pool is not None:
            body_dict["pool"] = pool
        if enforced is not None:
            body_dict["enforced"] = enforced

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limits'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayLimitsCreateOutput.from_dict)

    def update(self, instance_id: str, limit_id: str, *, name: Optional[str] = None, amount: Optional[float] = None, interval: Optional[str] = None, mode: Optional[str] = None, enforced: Optional[bool] = None) -> DashboardInstanceAiGatewayLimitsUpdateOutput:
        """
    Update AI gateway limit
    Updates a limit. Omitted fields keep their current value. The ruleset, metric and pool cannot be changed.

    :param instance_id: str
    :param limit_id: str
    :param name: Optional[str] (optional)
    :param amount: Optional[float] (optional)
    :param interval: Optional[str] (optional)
    :param mode: Optional[str] (optional)
    :param enforced: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayLimitsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if amount is not None:
            body_dict["amount"] = amount
        if interval is not None:
            body_dict["interval"] = interval
        if mode is not None:
            body_dict["mode"] = mode
        if enforced is not None:
            body_dict["enforced"] = enforced

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limits', limit_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayLimitsUpdateOutput.from_dict)

    def delete(self, instance_id: str, limit_id: str) -> DashboardInstanceAiGatewayLimitsDeleteOutput:
        """
    Delete AI gateway limit
    Permanently deletes a limit and the alerts that watch it. Requests are no longer counted against it.

    :param instance_id: str
    :param limit_id: str
    :return: DashboardInstanceAiGatewayLimitsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limits', limit_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayLimitsDeleteOutput.from_dict)