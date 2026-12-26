from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardOrganizationsTelemetryExportSourcesListOutput, DashboardOrganizationsTelemetryExportSourcesListOutput, mapDashboardOrganizationsTelemetryExportSourcesGetOutput, DashboardOrganizationsTelemetryExportSourcesGetOutput, mapDashboardOrganizationsTelemetryExportSourcesUpdateOutput, DashboardOrganizationsTelemetryExportSourcesUpdateOutput, mapDashboardOrganizationsTelemetryExportSourcesUpdateBody, DashboardOrganizationsTelemetryExportSourcesUpdateBody

class MetorialDashboardOrganizationsTelemetryExportSourcesEndpoint(BaseMetorialEndpoint):
    """A data export source is one kind of organization data, such as audit logs, that can be exported. Each organization has one source per kind; turning it on sends its records to the destinations it lists."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, organization_id: str) -> DashboardOrganizationsTelemetryExportSourcesListOutput:
        """
    List data export sources
    Returns every kind of data the organization can export and how each is configured.

    :param organization_id: str
    :return: DashboardOrganizationsTelemetryExportSourcesListOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'organizations', organization_id, 'telemetry-export', 'sources']
        )
        return self._get(request).transform(mapDashboardOrganizationsTelemetryExportSourcesListOutput.from_dict)

    def get(self, organization_id: str, source_kind: str) -> DashboardOrganizationsTelemetryExportSourcesGetOutput:
        """
    Get data export source
    Returns how one kind of data is exported.

    :param organization_id: str
    :param source_kind: str
    :return: DashboardOrganizationsTelemetryExportSourcesGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'organizations', organization_id, 'telemetry-export', 'sources', source_kind]
        )
        return self._get(request).transform(mapDashboardOrganizationsTelemetryExportSourcesGetOutput.from_dict)

    def update(self, organization_id: str, source_kind: str, *, status: Optional[str] = None, filter: Optional[Dict[str, Any]] = None, options: Optional[Dict[str, Any]] = None, destination_ids: Optional[List[str]] = None) -> DashboardOrganizationsTelemetryExportSourcesUpdateOutput:
        """
    Update data export source
    Turns a source on or off, sets its filter and chooses its destinations. A newly added destination receives records from the moment it is added.

    :param organization_id: str
    :param source_kind: str
    :param status: Optional[str] (optional)
    :param filter: Optional[Dict[str, Any]] (optional)
    :param options: Optional[Dict[str, Any]] (optional)
    :param destination_ids: Optional[List[str]] (optional)
    :return: DashboardOrganizationsTelemetryExportSourcesUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if status is not None:
            body_dict["status"] = status
        if filter is not None:
            body_dict["filter"] = filter
        if options is not None:
            body_dict["options"] = options
        if destination_ids is not None:
            body_dict["destination_ids"] = destination_ids

        request = MetorialRequest(
            path=['dashboard', 'organizations', organization_id, 'telemetry-export', 'sources', source_kind],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardOrganizationsTelemetryExportSourcesUpdateOutput.from_dict)