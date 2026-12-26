from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsListOutput, DashboardInstanceConnectorsListOutput, mapDashboardInstanceConnectorsListQuery, DashboardInstanceConnectorsListQuery, mapDashboardInstanceConnectorsGetOutput, DashboardInstanceConnectorsGetOutput, mapDashboardInstanceConnectorsCreateOutput, DashboardInstanceConnectorsCreateOutput, mapDashboardInstanceConnectorsCreateBody, DashboardInstanceConnectorsCreateBody, mapDashboardInstanceConnectorsUpdateOutput, DashboardInstanceConnectorsUpdateOutput, mapDashboardInstanceConnectorsUpdateBody, DashboardInstanceConnectorsUpdateBody, mapDashboardInstanceConnectorsArchiveOutput, DashboardInstanceConnectorsArchiveOutput

class MetorialDashboardInstanceConnectorsEndpoint(BaseMetorialEndpoint):
    """A connector is what you offer consumers: one or more integrations, who can use them, and the flow that shapes their tools. Accounts belong to integrations, so a consumer connects once and every connector that includes the integration uses that account."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, integration_id: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None, search: Optional[str] = None) -> DashboardInstanceConnectorsListOutput:
        """
    List connectors
    Returns a paginated list of connectors.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param integration_id: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :param search: Optional[str] (optional)
    :return: DashboardInstanceConnectorsListOutput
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
        if integration_id is not None:
            query_dict["integration_id"] = integration_id
        if status is not None:
            query_dict["status"] = status
        if search is not None:
            query_dict["search"] = search

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsListOutput.from_dict)

    def get(self, instance_id: str, connector_id: str) -> DashboardInstanceConnectorsGetOutput:
        """
    Get connector
    Retrieves a connector.

    :param instance_id: str
    :param connector_id: str
    :return: DashboardInstanceConnectorsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id]
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsGetOutput.from_dict)

    def create(self, instance_id: str, *, name: str, integration_ids: List[str], description: Optional[str] = None, metadata: Optional[Dict[str, Any]] = None, allow_personal_connections: Optional[bool] = None, personal_connection_availability: Optional[str] = None) -> DashboardInstanceConnectorsCreateOutput:
        """
    Create connector
    Creates a connector with a basic flow, so consumers get every tool of every integration it includes. Several connectors can include the same integrations.

    :param instance_id: str
    :param name: str
    :param description: Optional[str] (optional)
    :param metadata: Optional[Dict[str, Any]] (optional)
    :param integration_ids: List[str]
    :param allow_personal_connections: Optional[bool] (optional)
    :param personal_connection_availability: Optional[str] (optional)
    :return: DashboardInstanceConnectorsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if metadata is not None:
            body_dict["metadata"] = metadata
        body_dict["integration_ids"] = integration_ids
        if allow_personal_connections is not None:
            body_dict["allow_personal_connections"] = allow_personal_connections
        if personal_connection_availability is not None:
            body_dict["personal_connection_availability"] = personal_connection_availability

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsCreateOutput.from_dict)

    def update(self, instance_id: str, connector_id: str, *, name: Optional[str] = None, description: Optional[str] = None, metadata: Optional[Dict[str, Any]] = None, allow_personal_connections: Optional[bool] = None, personal_connection_availability: Optional[str] = None) -> DashboardInstanceConnectorsUpdateOutput:
        """
    Update connector
    Updates a connector. Omitted fields keep their current value. The integrations it includes keep their own names.

    :param instance_id: str
    :param connector_id: str
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :param metadata: Optional[Dict[str, Any]] (optional)
    :param allow_personal_connections: Optional[bool] (optional)
    :param personal_connection_availability: Optional[str] (optional)
    :return: DashboardInstanceConnectorsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if metadata is not None:
            body_dict["metadata"] = metadata
        if allow_personal_connections is not None:
            body_dict["allow_personal_connections"] = allow_personal_connections
        if personal_connection_availability is not None:
            body_dict["personal_connection_availability"] = personal_connection_availability

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceConnectorsUpdateOutput.from_dict)

    def archive(self, instance_id: str, connector_id: str) -> DashboardInstanceConnectorsArchiveOutput:
        """
    Archive connector
    Archives a connector. Consumers lose its tools. The accounts they connected stay with their integrations, for other connectors that include them.

    :param instance_id: str
    :param connector_id: str
    :return: DashboardInstanceConnectorsArchiveOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id]
        )
        return self._delete(request).transform(mapDashboardInstanceConnectorsArchiveOutput.from_dict)