from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardOrganizationsTelemetryExportDestinationsEventsListOutput, DashboardOrganizationsTelemetryExportDestinationsEventsListOutput, mapDashboardOrganizationsTelemetryExportDestinationsEventsListQuery, DashboardOrganizationsTelemetryExportDestinationsEventsListQuery

class MetorialDashboardOrganizationsTelemetryExportDestinationsEventsEndpoint(BaseMetorialEndpoint):
    """A data export destination is an external tool, such as Datadog or Splunk, that receives organization data. Sources choose which destinations they export to."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, organization_id: str, destination_id: str, *, before: Optional[str] = None) -> DashboardOrganizationsTelemetryExportDestinationsEventsListOutput:
        """
    List data export destination events
    Returns the 100 most recent delivery events of a destination, newest first: deliveries, errors, pauses and configuration changes.

    :param organization_id: str
    :param destination_id: str
    :param before: Optional[str] (optional)
    :return: DashboardOrganizationsTelemetryExportDestinationsEventsListOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if before is not None:
            query_dict["before"] = before

        request = MetorialRequest(
            path=['dashboard', 'organizations', organization_id, 'telemetry-export', 'destinations', destination_id, 'events'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsEventsListOutput.from_dict)