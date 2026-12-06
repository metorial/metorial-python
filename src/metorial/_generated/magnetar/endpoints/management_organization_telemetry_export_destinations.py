from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardOrganizationsTelemetryExportDestinationsListOutput, DashboardOrganizationsTelemetryExportDestinationsListOutput, mapDashboardOrganizationsTelemetryExportDestinationsGetOutput, DashboardOrganizationsTelemetryExportDestinationsGetOutput, mapDashboardOrganizationsTelemetryExportDestinationsCreateOutput, DashboardOrganizationsTelemetryExportDestinationsCreateOutput, mapDashboardOrganizationsTelemetryExportDestinationsCreateBody, DashboardOrganizationsTelemetryExportDestinationsCreateBody, mapDashboardOrganizationsTelemetryExportDestinationsUpdateOutput, DashboardOrganizationsTelemetryExportDestinationsUpdateOutput, mapDashboardOrganizationsTelemetryExportDestinationsUpdateBody, DashboardOrganizationsTelemetryExportDestinationsUpdateBody, mapDashboardOrganizationsTelemetryExportDestinationsDeleteOutput, DashboardOrganizationsTelemetryExportDestinationsDeleteOutput, mapDashboardOrganizationsTelemetryExportDestinationsResumeOutput, DashboardOrganizationsTelemetryExportDestinationsResumeOutput, mapDashboardOrganizationsTelemetryExportDestinationsTestOutput, DashboardOrganizationsTelemetryExportDestinationsTestOutput

class MetorialManagementOrganizationTelemetryExportDestinationsEndpoint(BaseMetorialEndpoint):
    """A data export destination is an external tool, such as Datadog or Splunk, that receives organization data. Sources choose which destinations they export to."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self) -> DashboardOrganizationsTelemetryExportDestinationsListOutput:
        """
    List data export destinations
    Returns the organization's data export destinations.


    :return: DashboardOrganizationsTelemetryExportDestinationsListOutput
    """
        request = MetorialRequest(
            path=['organization', 'telemetry-export', 'destinations']
        )
        return self._get(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsListOutput.from_dict)

    def get(self, destination_id: str) -> DashboardOrganizationsTelemetryExportDestinationsGetOutput:
        """
    Get data export destination
    Returns a data export destination.

    :param destination_id: str
    :return: DashboardOrganizationsTelemetryExportDestinationsGetOutput
    """
        request = MetorialRequest(
            path=['organization', 'telemetry-export', 'destinations', destination_id]
        )
        return self._get(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsGetOutput.from_dict)

    def create(self, *, provider: str, name: str, config: Dict[str, Any], description: Optional[str] = None, status: Optional[str] = None) -> DashboardOrganizationsTelemetryExportDestinationsCreateOutput:
        """
    Create data export destination
    Creates a data export destination. It receives data once a source exports to it.

    :param provider: str
    :param name: str
    :param description: Optional[str] (optional)
    :param status: Optional[str] (optional)
    :param config: Dict[str, Any]
    :return: DashboardOrganizationsTelemetryExportDestinationsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["provider"] = provider
        body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if status is not None:
            body_dict["status"] = status
        body_dict["config"] = config

        request = MetorialRequest(
            path=['organization', 'telemetry-export', 'destinations'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsCreateOutput.from_dict)

    def update(self, destination_id: str, *, name: Optional[str] = None, description: Optional[str] = None, status: Optional[str] = None, config: Optional[Dict[str, Any]] = None) -> DashboardOrganizationsTelemetryExportDestinationsUpdateOutput:
        """
    Update data export destination
    Updates a data export destination. Config keys you send replace the stored ones; keys you leave out keep their value.

    :param destination_id: str
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :param status: Optional[str] (optional)
    :param config: Optional[Dict[str, Any]] (optional)
    :return: DashboardOrganizationsTelemetryExportDestinationsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if status is not None:
            body_dict["status"] = status
        if config is not None:
            body_dict["config"] = config

        request = MetorialRequest(
            path=['organization', 'telemetry-export', 'destinations', destination_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsUpdateOutput.from_dict)

    def delete(self, destination_id: str) -> DashboardOrganizationsTelemetryExportDestinationsDeleteOutput:
        """
    Delete data export destination
    Deletes a data export destination and removes it from every source. Data that was not delivered yet is dropped.

    :param destination_id: str
    :return: DashboardOrganizationsTelemetryExportDestinationsDeleteOutput
    """
        request = MetorialRequest(
            path=['organization', 'telemetry-export', 'destinations', destination_id]
        )
        return self._delete(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsDeleteOutput.from_dict)

    def resume(self, destination_id: str) -> DashboardOrganizationsTelemetryExportDestinationsResumeOutput:
        """
    Resume data export destination
    Resumes delivery to a destination that was paused after repeated errors. Delivery continues from where it stopped.

    :param destination_id: str
    :return: DashboardOrganizationsTelemetryExportDestinationsResumeOutput
    """
        request = MetorialRequest(
            path=['organization', 'telemetry-export', 'destinations', destination_id, 'resume']
        )
        return self._post(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsResumeOutput.from_dict)

    def test(self, destination_id: str) -> DashboardOrganizationsTelemetryExportDestinationsTestOutput:
        """
    Test data export destination
    Sends a test record to the destination and reports whether the provider accepted it.

    :param destination_id: str
    :return: DashboardOrganizationsTelemetryExportDestinationsTestOutput
    """
        request = MetorialRequest(
            path=['organization', 'telemetry-export', 'destinations', destination_id, 'test']
        )
        return self._post(request).transform(mapDashboardOrganizationsTelemetryExportDestinationsTestOutput.from_dict)