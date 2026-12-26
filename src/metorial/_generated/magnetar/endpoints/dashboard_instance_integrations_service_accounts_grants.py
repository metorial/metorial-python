from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutput, DashboardInstanceIntegrationsServiceAccountsGrantsListOutput, mapDashboardInstanceIntegrationsServiceAccountsGrantsListQuery, DashboardInstanceIntegrationsServiceAccountsGrantsListQuery, mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput, DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput, mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateBody, DashboardInstanceIntegrationsServiceAccountsGrantsCreateBody, mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput, DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput, mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateBody, DashboardInstanceIntegrationsServiceAccountsGrantsUpdateBody, mapDashboardInstanceIntegrationsServiceAccountsGrantsDeleteOutput, DashboardInstanceIntegrationsServiceAccountsGrantsDeleteOutput

class MetorialDashboardInstanceIntegrationsServiceAccountsGrantsEndpoint(BaseMetorialEndpoint):
    """An integration service account is a shared set of credentials for an integration. Portal consumers it is available to can use it instead of connecting their own account."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, integration_id: str, service_account_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> DashboardInstanceIntegrationsServiceAccountsGrantsListOutput:
        """
    List service account grants
    Returns a paginated list of a service account’s grants.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsGrantsListOutput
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

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id, 'grants'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceIntegrationsServiceAccountsGrantsListOutput.from_dict)

    def create(self, instance_id: str, integration_id: str, service_account_id: str, *, consumer_group_id: Optional[str] = None, consumer_profile_id: Optional[str] = None, is_default: Optional[bool] = None) -> DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput:
        """
    Create service account grant
    Grants a consumer group, or a single consumer, use of a service account. Granting the same target again returns the existing grant.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :param consumer_group_id: Optional[str] (optional)
    :param consumer_profile_id: Optional[str] (optional)
    :param is_default: Optional[bool] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if consumer_group_id is not None:
            body_dict["consumer_group_id"] = consumer_group_id
        if consumer_profile_id is not None:
            body_dict["consumer_profile_id"] = consumer_profile_id
        if is_default is not None:
            body_dict["is_default"] = is_default

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id, 'grants'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput.from_dict)

    def update(self, instance_id: str, integration_id: str, service_account_id: str, grant_id: str, *, is_default: Optional[bool] = None) -> DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput:
        """
    Update service account grant
    Updates a service account grant. Omitted fields keep their current value.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :param grant_id: str
    :param is_default: Optional[bool] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if is_default is not None:
            body_dict["is_default"] = is_default

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id, 'grants', grant_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput.from_dict)

    def delete(self, instance_id: str, integration_id: str, service_account_id: str, grant_id: str) -> DashboardInstanceIntegrationsServiceAccountsGrantsDeleteOutput:
        """
    Delete service account grant
    Deletes a grant. Consumers that only had the service account through it lose access to it.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :param grant_id: str
    :return: DashboardInstanceIntegrationsServiceAccountsGrantsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id, 'grants', grant_id]
        )
        return self._delete(request).transform(mapDashboardInstanceIntegrationsServiceAccountsGrantsDeleteOutput.from_dict)