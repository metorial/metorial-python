from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerDevicesDetectionsReportOutput, ConsumerDevicesDetectionsReportOutput, mapConsumerDevicesDetectionsReportBody, ConsumerDevicesDetectionsReportBody

class MetorialConsumerDevicesDetectionsEndpoint(BaseMetorialEndpoint):
    """Enroll Metorial Desktop devices and choose which integrations and skills each AI tool on them receives."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def report(self, consumer_device_id: str, *, seq: float, generated_at: datetime, findings: List[Dict[str, Any]], catalog_version: Optional[str] = None) -> ConsumerDevicesDetectionsReportOutput:
        """
    Report device detections
    Replaces what the device reported before with a full snapshot of the AI tools it found. Tools left out are marked gone. A report whose `seq` is not higher than the last accepted one changes nothing. Only the sign-in the device enrolled with can report; others get 412. Returns 403 `detection_disabled` when AI tool detection is off; the device then stops collecting.

    :param consumer_device_id: str
    :param seq: float
    :param generated_at: datetime
    :param catalog_version: Optional[str] (optional)
    :param findings: List[Dict[str, Any]]
    :return: ConsumerDevicesDetectionsReportOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["seq"] = seq
        body_dict["generated_at"] = generated_at
        if catalog_version is not None:
            body_dict["catalog_version"] = catalog_version
        body_dict["findings"] = findings

        request = MetorialRequest(
            path=['consumer', 'devices', consumer_device_id, 'detections'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerDevicesDetectionsReportOutput.from_dict)