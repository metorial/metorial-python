from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConsumerDeviceSettingsGetOutput, DashboardInstanceConsumerDeviceSettingsGetOutput, mapDashboardInstanceConsumerDeviceSettingsUpdateOutput, DashboardInstanceConsumerDeviceSettingsUpdateOutput, mapDashboardInstanceConsumerDeviceSettingsUpdateBody, DashboardInstanceConsumerDeviceSettingsUpdateBody

class MetorialDashboardInstanceConsumerDeviceSettingsEndpoint(BaseMetorialEndpoint):
    """Consumer device settings decide what Metorial Desktop monitors on enrolled devices in an instance and how it connects their AI tools. AI tool detection is off by default."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str) -> DashboardInstanceConsumerDeviceSettingsGetOutput:
        """
    Get consumer device settings
    Retrieves the consumer device settings of the instance.

    :param instance_id: str
    :return: DashboardInstanceConsumerDeviceSettingsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'consumer-device-settings']
        )
        return self._get(request).transform(mapDashboardInstanceConsumerDeviceSettingsGetOutput.from_dict)

    def update(self, instance_id: str, *, ai_tool_detection_enabled: Optional[bool] = None, privacy_notice_accepted: Optional[bool] = None, connection_mode: Optional[str] = None) -> DashboardInstanceConsumerDeviceSettingsUpdateOutput:
        """
    Update consumer device settings
    Updates the consumer device settings of the instance. Omitted fields keep their current value. Devices pick up the change at their next check-in. Setting `connection_mode` to `direct` requires a user signed in to the dashboard; API keys get 403.

    :param instance_id: str
    :param ai_tool_detection_enabled: Optional[bool] (optional)
    :param privacy_notice_accepted: Optional[bool] (optional)
    :param connection_mode: Optional[str] (optional)
    :return: DashboardInstanceConsumerDeviceSettingsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if ai_tool_detection_enabled is not None:
            body_dict["ai_tool_detection_enabled"] = ai_tool_detection_enabled
        if privacy_notice_accepted is not None:
            body_dict["privacy_notice_accepted"] = privacy_notice_accepted
        if connection_mode is not None:
            body_dict["connection_mode"] = connection_mode

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'consumer-device-settings'],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceConsumerDeviceSettingsUpdateOutput.from_dict)