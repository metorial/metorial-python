from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayAlertRecipientsListOutput, DashboardInstanceAiGatewayAlertRecipientsListOutput, mapDashboardInstanceAiGatewayAlertRecipientsListQuery, DashboardInstanceAiGatewayAlertRecipientsListQuery, mapDashboardInstanceAiGatewayAlertRecipientsCreateOutput, DashboardInstanceAiGatewayAlertRecipientsCreateOutput, mapDashboardInstanceAiGatewayAlertRecipientsCreateBody, DashboardInstanceAiGatewayAlertRecipientsCreateBody, mapDashboardInstanceAiGatewayAlertRecipientsDeleteOutput, DashboardInstanceAiGatewayAlertRecipientsDeleteOutput

class MetorialDashboardInstanceAiGatewayAlertRecipientsEndpoint(BaseMetorialEndpoint):
    """An alert recipient subscribes an organization member to one limit alert, or to every alert of the instance. Members of any role can be recipients."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, id: Optional[Union[str, List[str]]] = None, limit_alert_id: Optional[Union[str, List[str]]] = None, member_id: Optional[Union[str, List[str]]] = None, all_alerts: Optional[bool] = None) -> DashboardInstanceAiGatewayAlertRecipientsListOutput:
        """
    List AI gateway alert recipients
    Returns a paginated list of alert recipients. Without `all_alerts`, only recipients of a single alert are returned.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :param limit_alert_id: Optional[Union[str, List[str]]] (optional)
    :param member_id: Optional[Union[str, List[str]]] (optional)
    :param all_alerts: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayAlertRecipientsListOutput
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
        if member_id is not None:
            query_dict["member_id"] = member_id
        if all_alerts is not None:
            query_dict["all_alerts"] = all_alerts

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'alert-recipients'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayAlertRecipientsListOutput.from_dict)

    def create(self, instance_id: str, *, member_id: str, limit_alert_id: Optional[str] = None) -> DashboardInstanceAiGatewayAlertRecipientsCreateOutput:
        """
    Create AI gateway alert recipient
    Subscribes a member to a limit alert, or to every alert of the instance when `limit_alert_id` is omitted. Fails with a conflict when the member is already subscribed.

    :param instance_id: str
    :param member_id: str
    :param limit_alert_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayAlertRecipientsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["member_id"] = member_id
        if limit_alert_id is not None:
            body_dict["limit_alert_id"] = limit_alert_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'alert-recipients'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayAlertRecipientsCreateOutput.from_dict)

    def delete(self, instance_id: str, alert_recipient_id: str) -> DashboardInstanceAiGatewayAlertRecipientsDeleteOutput:
        """
    Delete AI gateway alert recipient
    Permanently deletes an alert recipient, so the member stops receiving the alert. Members can delete their own recipients with read access.

    :param instance_id: str
    :param alert_recipient_id: str
    :return: DashboardInstanceAiGatewayAlertRecipientsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'alert-recipients', alert_recipient_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayAlertRecipientsDeleteOutput.from_dict)