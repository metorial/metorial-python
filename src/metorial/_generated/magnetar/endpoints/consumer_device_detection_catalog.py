from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerDeviceDetectionCatalogGetOutput, ConsumerDeviceDetectionCatalogGetOutput

class MetorialConsumerDeviceDetectionCatalogEndpoint(BaseMetorialEndpoint):
    """Enroll Metorial Desktop devices and choose which integrations and skills each AI tool on them receives."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self) -> ConsumerDeviceDetectionCatalogGetOutput:
        """
    Get device detection catalog
    Returns the signals Metorial Desktop matches to find AI tools on a device. Fetch it again when `monitor.catalog_version` on the device changes. Returns 404 when AI tool detection is not available to the organization.


    :return: ConsumerDeviceDetectionCatalogGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'device-detection-catalog']
        )
        return self._get(request).transform(mapConsumerDeviceDetectionCatalogGetOutput.from_dict)