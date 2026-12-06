from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayLimitAlertsListOutput, DashboardInstanceAiGatewayLimitAlertsListOutput, mapDashboardInstanceAiGatewayLimitAlertsListQuery, DashboardInstanceAiGatewayLimitAlertsListQuery, mapDashboardInstanceAiGatewayLimitAlertsGetOutput, DashboardInstanceAiGatewayLimitAlertsGetOutput, mapDashboardInstanceAiGatewayLimitAlertsCreateOutput, DashboardInstanceAiGatewayLimitAlertsCreateOutput, mapDashboardInstanceAiGatewayLimitAlertsCreateBody, DashboardInstanceAiGatewayLimitAlertsCreateBody, mapDashboardInstanceAiGatewayLimitAlertsUpdateOutput, DashboardInstanceAiGatewayLimitAlertsUpdateOutput, mapDashboardInstanceAiGatewayLimitAlertsUpdateBody, DashboardInstanceAiGatewayLimitAlertsUpdateBody, mapDashboardInstanceAiGatewayLimitAlertsDeleteOutput, DashboardInstanceAiGatewayLimitAlertsDeleteOutput, mapDashboardInstanceAiGatewayLimitAlertsTestOutput, DashboardInstanceAiGatewayLimitAlertsTestOutput

class MetorialDashboardInstanceAiGatewayLimitAlertsEndpoint(BaseMetorialEndpoint):
    """A limit alert notifies organization members when usage crosses a share of a limit. It belongs to one limit, and members of any role can receive it."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, limit_id: Optional[Union[str, List[str]]] = None, token_id: Optional[Union[str, List[str]]] = None, consumer_id: Optional[Union[str, List[str]]] = None, enabled: Optional[bool] = None, member_id: Optional[Union[str, List[str]]] = None, id: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAiGatewayLimitAlertsListOutput:
        """
    List AI gateway limit alerts
    Returns a paginated list of limit alerts. Filter by `limit_id`, `token_id` or `consumer_id` to narrow the list to the alerts on those limits.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param limit_id: Optional[Union[str, List[str]]] (optional)
    :param token_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_id: Optional[Union[str, List[str]]] (optional)
    :param enabled: Optional[bool] (optional)
    :param member_id: Optional[Union[str, List[str]]] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAiGatewayLimitAlertsListOutput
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
        if limit_id is not None:
            query_dict["limit_id"] = limit_id
        if token_id is not None:
            query_dict["token_id"] = token_id
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id
        if enabled is not None:
            query_dict["enabled"] = enabled
        if member_id is not None:
            query_dict["member_id"] = member_id
        if id is not None:
            query_dict["id"] = id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limit-alerts'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayLimitAlertsListOutput.from_dict)

    def get(self, instance_id: str, limit_alert_id: str) -> DashboardInstanceAiGatewayLimitAlertsGetOutput:
        """
    Get AI gateway limit alert
    Retrieves a limit alert.

    :param instance_id: str
    :param limit_alert_id: str
    :return: DashboardInstanceAiGatewayLimitAlertsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limit-alerts', limit_alert_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayLimitAlertsGetOutput.from_dict)

    def create(self, instance_id: str, *, limit_id: str, thresholds: List[float], name: Optional[str] = None, enabled: Optional[bool] = None, member_ids: Optional[List[str]] = None) -> DashboardInstanceAiGatewayLimitAlertsCreateOutput:
        """
    Create AI gateway limit alert
    Creates a limit alert on a limit. The ruleset, token and consumer of the alert come from the limit.

    :param instance_id: str
    :param limit_id: str
    :param name: Optional[str] (optional)
    :param thresholds: List[float]
    :param enabled: Optional[bool] (optional)
    :param member_ids: Optional[List[str]] (optional)
    :return: DashboardInstanceAiGatewayLimitAlertsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["limit_id"] = limit_id
        if name is not None:
            body_dict["name"] = name
        body_dict["thresholds"] = thresholds
        if enabled is not None:
            body_dict["enabled"] = enabled
        if member_ids is not None:
            body_dict["member_ids"] = member_ids

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limit-alerts'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayLimitAlertsCreateOutput.from_dict)

    def update(self, instance_id: str, limit_alert_id: str, *, name: Optional[str] = None, thresholds: Optional[List[float]] = None, enabled: Optional[bool] = None) -> DashboardInstanceAiGatewayLimitAlertsUpdateOutput:
        """
    Update AI gateway limit alert
    Updates a limit alert. Omitted fields keep their current value. The limit cannot be changed, and recipients are managed with the alert recipients endpoints.

    :param instance_id: str
    :param limit_alert_id: str
    :param name: Optional[str] (optional)
    :param thresholds: Optional[List[float]] (optional)
    :param enabled: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayLimitAlertsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if thresholds is not None:
            body_dict["thresholds"] = thresholds
        if enabled is not None:
            body_dict["enabled"] = enabled

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limit-alerts', limit_alert_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayLimitAlertsUpdateOutput.from_dict)

    def delete(self, instance_id: str, limit_alert_id: str) -> DashboardInstanceAiGatewayLimitAlertsDeleteOutput:
        """
    Delete AI gateway limit alert
    Permanently deletes a limit alert and its recipients. Notifications already sent are kept.

    :param instance_id: str
    :param limit_alert_id: str
    :return: DashboardInstanceAiGatewayLimitAlertsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limit-alerts', limit_alert_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayLimitAlertsDeleteOutput.from_dict)

    def test(self, instance_id: str, limit_alert_id: str) -> DashboardInstanceAiGatewayLimitAlertsTestOutput:
        """
    Test AI gateway limit alert
    Sends the notification of a limit alert once, marked as a test, to the member making the request only. Calling it again within a minute is rejected.

    :param instance_id: str
    :param limit_alert_id: str
    :return: DashboardInstanceAiGatewayLimitAlertsTestOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limit-alerts', limit_alert_id, 'test']
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayLimitAlertsTestOutput.from_dict)