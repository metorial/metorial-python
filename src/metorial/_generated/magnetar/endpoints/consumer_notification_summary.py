from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerNotificationSummaryGetOutput, ConsumerNotificationSummaryGetOutput

class MetorialConsumerNotificationSummaryEndpoint(BaseMetorialEndpoint):
    """A consumer notification tells the signed-in consumer about something that concerns them, such as an account to reconnect, a change to a skill they own, or a reviewed access request."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self) -> ConsumerNotificationSummaryGetOutput:
        """
    Get notification summary
    Retrieves the number of unread notifications.


    :return: ConsumerNotificationSummaryGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'notification-summary']
        )
        return self._get(request).transform(mapConsumerNotificationSummaryGetOutput.from_dict)