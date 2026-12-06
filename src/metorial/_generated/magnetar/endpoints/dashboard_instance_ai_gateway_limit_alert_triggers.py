from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayLimitAlertTriggersListOutput, DashboardInstanceAiGatewayLimitAlertTriggersListOutput, mapDashboardInstanceAiGatewayLimitAlertTriggersListQuery, DashboardInstanceAiGatewayLimitAlertTriggersListQuery

class MetorialDashboardInstanceAiGatewayLimitAlertTriggersEndpoint(BaseMetorialEndpoint):
    """A limit alert trigger records one time a limit alert crossed a threshold, and whether its notification was delivered. Triggers are kept for 90 days."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, id: Optional[Union[str, List[str]]] = None, limit_alert_id: Optional[Union[str, List[str]]] = None, delivered: Optional[bool] = None, created_at: Optional[Dict[str, Any]] = None) -> DashboardInstanceAiGatewayLimitAlertTriggersListOutput:
        """
    List AI gateway limit alert triggers
    Returns a paginated list of limit alert triggers, newest first unless you change the order.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :param limit_alert_id: Optional[Union[str, List[str]]] (optional)
    :param delivered: Optional[bool] (optional)
    :param created_at: Optional[Dict[str, Any]] (optional)
    :return: DashboardInstanceAiGatewayLimitAlertTriggersListOutput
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
        if limit_alert_id is not None:
            query_dict["limit_alert_id"] = limit_alert_id
        if delivered is not None:
            query_dict["delivered"] = delivered
        if created_at is not None:
            query_dict["created_at"] = created_at

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'limit-alert-triggers'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayLimitAlertTriggersListOutput.from_dict)