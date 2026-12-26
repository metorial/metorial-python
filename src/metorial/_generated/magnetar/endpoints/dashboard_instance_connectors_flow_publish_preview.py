from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsFlowPublishPreviewGetOutput, DashboardInstanceConnectorsFlowPublishPreviewGetOutput

class MetorialDashboardInstanceConnectorsFlowPublishPreviewEndpoint(BaseMetorialEndpoint):
    """A connector flow decides which tools, prompts and resources of a connector’s integrations each audience sees, and which checks run on calls. Every connector has one; while it is basic, consumers get every tool of every integration."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, connector_id: str) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutput:
        """
    Preview connector flow publish
    Shows what publishing the saved draft would change and which problems would block it, without publishing anything.

    :param instance_id: str
    :param connector_id: str
    :return: DashboardInstanceConnectorsFlowPublishPreviewGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'publish-preview']
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsFlowPublishPreviewGetOutput.from_dict)