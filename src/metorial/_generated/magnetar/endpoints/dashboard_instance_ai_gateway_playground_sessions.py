from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayPlaygroundSessionsCreateOutput, DashboardInstanceAiGatewayPlaygroundSessionsCreateOutput, mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBody, DashboardInstanceAiGatewayPlaygroundSessionsCreateBody

class MetorialDashboardInstanceAiGatewayPlaygroundSessionsEndpoint(BaseMetorialEndpoint):
    """Short-lived sessions for sending requests to the AI gateway from the dashboard, optionally through an unsaved virtual model draft or with forced signal values."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def create(self, instance_id: str, *, virtual_model_id: Optional[str] = None, version_id: Optional[str] = None, draft_definition: Optional[Dict[str, Any]] = None, forced_signals: Optional[Dict[str, Union[Dict[str, Any], Dict[str, Any], Dict[str, Any]]]] = None, metadata: Optional[Dict[str, str]] = None) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateOutput:
        """
    Create AI gateway playground session
    Creates a token that is valid for 15 minutes and returns it with the inference URL to send requests to. Requests made with it go through limits, routing, billing and logging like any other and are logged with source `playground`. Create a new session to change the virtual model settings.

    :param instance_id: str
    :param virtual_model_id: Optional[str] (optional)
    :param version_id: Optional[str] (optional)
    :param draft_definition: Optional[Dict[str, Any]] (optional)
    :param forced_signals: Optional[Dict[str, Union[Dict[str, Any], Dict[str, Any], Dict[str, Any]]]] (optional)
    :param metadata: Optional[Dict[str, str]] (optional)
    :return: DashboardInstanceAiGatewayPlaygroundSessionsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if virtual_model_id is not None:
            body_dict["virtual_model_id"] = virtual_model_id
        if version_id is not None:
            body_dict["version_id"] = version_id
        if draft_definition is not None:
            body_dict["draft_definition"] = draft_definition
        if forced_signals is not None:
            body_dict["forced_signals"] = forced_signals
        if metadata is not None:
            body_dict["metadata"] = metadata

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'playground', 'sessions'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayPlaygroundSessionsCreateOutput.from_dict)