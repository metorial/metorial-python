from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerNotificationsListOutput, ConsumerNotificationsListOutput, mapConsumerNotificationsListQuery, ConsumerNotificationsListQuery, mapConsumerNotificationsReadAllOutput, ConsumerNotificationsReadAllOutput, mapConsumerNotificationsGetOutput, ConsumerNotificationsGetOutput, mapConsumerNotificationsReadOutput, ConsumerNotificationsReadOutput, mapConsumerNotificationsArchiveOutput, ConsumerNotificationsArchiveOutput

class MetorialConsumerNotificationsEndpoint(BaseMetorialEndpoint):
    """A consumer notification tells the signed-in consumer about something that concerns them, such as an account to reconnect, a change to a skill they own, or a reviewed access request."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, status: Optional[Union[str, List[str]]] = None) -> ConsumerNotificationsListOutput:
        """
    List notifications
    Returns a paginated list of the authenticated consumer profile’s notifications, newest first unless you set `order`.

    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :return: ConsumerNotificationsListOutput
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
        if status is not None:
            query_dict["status"] = status

        request = MetorialRequest(
            path=['consumer', 'notifications'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerNotificationsListOutput.from_dict)

    def read_all(self) -> ConsumerNotificationsReadAllOutput:
        """
    Mark all notifications read
    Marks every unread notification as read and returns the new summary.


    :return: ConsumerNotificationsReadAllOutput
    """
        request = MetorialRequest(
            path=['consumer', 'notifications', 'read-all']
        )
        return self._post(request).transform(mapConsumerNotificationsReadAllOutput.from_dict)

    def get(self, consumer_notification_id: str) -> ConsumerNotificationsGetOutput:
        """
    Get notification
    Retrieves a notification.

    :param consumer_notification_id: str
    :return: ConsumerNotificationsGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'notifications', consumer_notification_id]
        )
        return self._get(request).transform(mapConsumerNotificationsGetOutput.from_dict)

    def read(self, consumer_notification_id: str) -> ConsumerNotificationsReadOutput:
        """
    Mark notification read
    Marks a notification as read. Archived notifications stay archived.

    :param consumer_notification_id: str
    :return: ConsumerNotificationsReadOutput
    """
        request = MetorialRequest(
            path=['consumer', 'notifications', consumer_notification_id, 'read']
        )
        return self._post(request).transform(mapConsumerNotificationsReadOutput.from_dict)

    def archive(self, consumer_notification_id: str) -> ConsumerNotificationsArchiveOutput:
        """
    Archive notification
    Archives a notification, which also marks it read. Archived notifications are left out of lists by default.

    :param consumer_notification_id: str
    :return: ConsumerNotificationsArchiveOutput
    """
        request = MetorialRequest(
            path=['consumer', 'notifications', consumer_notification_id, 'archive']
        )
        return self._post(request).transform(mapConsumerNotificationsArchiveOutput.from_dict)