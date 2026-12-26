from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceProviderHealthChecksListOutput, DashboardInstanceProviderHealthChecksListOutput, mapDashboardInstanceProviderHealthChecksListQuery, DashboardInstanceProviderHealthChecksListQuery, mapDashboardInstanceProviderHealthChecksGetOutput, DashboardInstanceProviderHealthChecksGetOutput, mapDashboardInstanceProviderHealthChecksCreateOutput, DashboardInstanceProviderHealthChecksCreateOutput, mapDashboardInstanceProviderHealthChecksCreateBody, DashboardInstanceProviderHealthChecksCreateBody

class MetorialDashboardInstanceProviderHealthChecksEndpoint(BaseMetorialEndpoint):
    """A provider health check is the result of testing whether a provider deployment works. It records whether Metorial could reach the provider and whether the provider accepted the connected credentials."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, provider_deployment_id: Optional[Union[str, List[str]]] = None, type: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None) -> DashboardInstanceProviderHealthChecksListOutput:
        """
    List provider health checks
    Returns a paginated list of provider health checks. Health checks are kept for 30 days.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param provider_deployment_id: Optional[Union[str, List[str]]] (optional)
    :param type: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceProviderHealthChecksListOutput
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
        if provider_deployment_id is not None:
            query_dict["provider_deployment_id"] = provider_deployment_id
        if type is not None:
            query_dict["type"] = type
        if status is not None:
            query_dict["status"] = status

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'provider-health-checks'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceProviderHealthChecksListOutput.from_dict)

    def get(self, instance_id: str, provider_health_check_id: str) -> DashboardInstanceProviderHealthChecksGetOutput:
        """
    Get provider health check
    Retrieves a provider health check.

    :param instance_id: str
    :param provider_health_check_id: str
    :return: DashboardInstanceProviderHealthChecksGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'provider-health-checks', provider_health_check_id]
        )
        return self._get(request).transform(mapDashboardInstanceProviderHealthChecksGetOutput.from_dict)

    def create(self, instance_id: str, *, provider_deployment_id: str, provider_config_id: Optional[str] = None, provider_auth_config_id: Optional[str] = None) -> DashboardInstanceProviderHealthChecksCreateOutput:
        """
    Run provider health check
    Connects to the provider with the provider deployment and its connected account, and returns the result. Fails with `health_checks_disabled` when health checks are disabled for the provider deployment.

    :param instance_id: str
    :param provider_deployment_id: str
    :param provider_config_id: Optional[str] (optional)
    :param provider_auth_config_id: Optional[str] (optional)
    :return: DashboardInstanceProviderHealthChecksCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["provider_deployment_id"] = provider_deployment_id
        if provider_config_id is not None:
            body_dict["provider_config_id"] = provider_config_id
        if provider_auth_config_id is not None:
            body_dict["provider_auth_config_id"] = provider_auth_config_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'provider-health-checks'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceProviderHealthChecksCreateOutput.from_dict)