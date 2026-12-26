from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAuthorizationsListOutput, DashboardInstanceAuthorizationsListOutput, mapDashboardInstanceAuthorizationsListQuery, DashboardInstanceAuthorizationsListQuery, mapDashboardInstanceAuthorizationsGetOutput, DashboardInstanceAuthorizationsGetOutput, mapDashboardInstanceAuthorizationsRevokeOutput, DashboardInstanceAuthorizationsRevokeOutput

class MetorialDashboardInstanceAuthorizationsEndpoint(BaseMetorialEndpoint):
    """A consumer authorization is an app, device install or token a consumer allowed to use their integrations. Revoking it signs the app out."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, consumer_profile_id: Optional[Union[str, List[str]]] = None, consumer_client_id: Optional[Union[str, List[str]]] = None, device_id: Optional[Union[str, List[str]]] = None, endpoint_id: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None, consumer_id: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAuthorizationsListOutput:
        """
    List consumer authorizations
    Returns a paginated list of consumer authorizations in the instance.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param consumer_profile_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_client_id: Optional[Union[str, List[str]]] (optional)
    :param device_id: Optional[Union[str, List[str]]] (optional)
    :param endpoint_id: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :param consumer_id: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAuthorizationsListOutput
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
        if consumer_profile_id is not None:
            query_dict["consumer_profile_id"] = consumer_profile_id
        if consumer_client_id is not None:
            query_dict["consumer_client_id"] = consumer_client_id
        if device_id is not None:
            query_dict["device_id"] = device_id
        if endpoint_id is not None:
            query_dict["endpoint_id"] = endpoint_id
        if status is not None:
            query_dict["status"] = status
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'authorizations'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAuthorizationsListOutput.from_dict)

    def get(self, instance_id: str, consumer_authorization_id: str) -> DashboardInstanceAuthorizationsGetOutput:
        """
    Get consumer authorization
    Retrieves a consumer authorization.

    :param instance_id: str
    :param consumer_authorization_id: str
    :return: DashboardInstanceAuthorizationsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'authorizations', consumer_authorization_id]
        )
        return self._get(request).transform(mapDashboardInstanceAuthorizationsGetOutput.from_dict)

    def revoke(self, instance_id: str, consumer_authorization_id: str) -> DashboardInstanceAuthorizationsRevokeOutput:
        """
    Revoke consumer authorization
    Revokes a consumer authorization. The app is signed out and its token stops working until the consumer connects it again.

    :param instance_id: str
    :param consumer_authorization_id: str
    :return: DashboardInstanceAuthorizationsRevokeOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'authorizations', consumer_authorization_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAuthorizationsRevokeOutput.from_dict)