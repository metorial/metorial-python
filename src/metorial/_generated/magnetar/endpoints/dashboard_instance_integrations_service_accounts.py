from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceIntegrationsServiceAccountsCreateOutput, DashboardInstanceIntegrationsServiceAccountsCreateOutput, mapDashboardInstanceIntegrationsServiceAccountsCreateBody, DashboardInstanceIntegrationsServiceAccountsCreateBody, mapDashboardInstanceIntegrationsServiceAccountsListOutput, DashboardInstanceIntegrationsServiceAccountsListOutput, mapDashboardInstanceIntegrationsServiceAccountsListQuery, DashboardInstanceIntegrationsServiceAccountsListQuery, mapDashboardInstanceIntegrationsServiceAccountsGetOutput, DashboardInstanceIntegrationsServiceAccountsGetOutput, mapDashboardInstanceIntegrationsServiceAccountsUpdateOutput, DashboardInstanceIntegrationsServiceAccountsUpdateOutput, mapDashboardInstanceIntegrationsServiceAccountsUpdateBody, DashboardInstanceIntegrationsServiceAccountsUpdateBody, mapDashboardInstanceIntegrationsServiceAccountsDeleteOutput, DashboardInstanceIntegrationsServiceAccountsDeleteOutput, mapDashboardInstanceIntegrationsServiceAccountsAddProviderOutput, DashboardInstanceIntegrationsServiceAccountsAddProviderOutput, mapDashboardInstanceIntegrationsServiceAccountsAddProviderBody, DashboardInstanceIntegrationsServiceAccountsAddProviderBody, mapDashboardInstanceIntegrationsServiceAccountsReauthenticateOutput, DashboardInstanceIntegrationsServiceAccountsReauthenticateOutput, mapDashboardInstanceIntegrationsServiceAccountsReauthenticateBody, DashboardInstanceIntegrationsServiceAccountsReauthenticateBody

class MetorialDashboardInstanceIntegrationsServiceAccountsEndpoint(BaseMetorialEndpoint):
    """An integration service account is a shared set of credentials for an integration. Portal consumers it is available to can use it instead of connecting their own account."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def create(self, instance_id: str, integration_id: str, *, integration_instance_id: str, name: str, availability: str, description: Optional[str] = None, is_default: Optional[bool] = None) -> DashboardInstanceIntegrationsServiceAccountsCreateOutput:
        """
    Create service account
    Creates a service account from an active integration instance of the integration, whose credentials it shares. Create and configure the instance first. Instances that belong to a consumer connection, a magic MCP server or another service account are rejected.

    :param instance_id: str
    :param integration_id: str
    :param integration_instance_id: str
    :param name: str
    :param description: Optional[str] (optional)
    :param availability: str
    :param is_default: Optional[bool] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["integration_instance_id"] = integration_instance_id
        body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        body_dict["availability"] = availability
        if is_default is not None:
            body_dict["is_default"] = is_default

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceIntegrationsServiceAccountsCreateOutput.from_dict)

    def list(self, instance_id: str, integration_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, status: Optional[Union[str, List[str]]] = None) -> DashboardInstanceIntegrationsServiceAccountsListOutput:
        """
    List service accounts
    Returns a paginated list of the integration’s service accounts.

    :param instance_id: str
    :param integration_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsListOutput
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
        if status is not None:
            query_dict["status"] = status

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceIntegrationsServiceAccountsListOutput.from_dict)

    def get(self, instance_id: str, integration_id: str, service_account_id: str) -> DashboardInstanceIntegrationsServiceAccountsGetOutput:
        """
    Get service account
    Retrieves a service account.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :return: DashboardInstanceIntegrationsServiceAccountsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id]
        )
        return self._get(request).transform(mapDashboardInstanceIntegrationsServiceAccountsGetOutput.from_dict)

    def update(self, instance_id: str, integration_id: str, service_account_id: str, *, name: Optional[str] = None, description: Optional[str] = None, availability: Optional[str] = None, is_default: Optional[bool] = None) -> DashboardInstanceIntegrationsServiceAccountsUpdateOutput:
        """
    Update service account
    Updates a service account. Omitted fields keep their current value.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :param availability: Optional[str] (optional)
    :param is_default: Optional[bool] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if availability is not None:
            body_dict["availability"] = availability
        if is_default is not None:
            body_dict["is_default"] = is_default

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceIntegrationsServiceAccountsUpdateOutput.from_dict)

    def delete(self, instance_id: str, integration_id: str, service_account_id: str) -> DashboardInstanceIntegrationsServiceAccountsDeleteOutput:
        """
    Archive service account
    Archives a service account. Consumers using it lose access to its credentials.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :return: DashboardInstanceIntegrationsServiceAccountsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id]
        )
        return self._delete(request).transform(mapDashboardInstanceIntegrationsServiceAccountsDeleteOutput.from_dict)

    def add_provider(self, instance_id: str, integration_id: str, service_account_id: str, *, integration_provider_id: str, redirect_url: Optional[str] = None) -> DashboardInstanceIntegrationsServiceAccountsAddProviderOutput:
        """
    Add provider to service account
    Creates an integration setup session that adds one integration provider to the service account’s integration instance. Use it when the published flow gives consumers a provider the service account has no credentials for.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :param integration_provider_id: str
    :param redirect_url: Optional[str] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsAddProviderOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["integration_provider_id"] = integration_provider_id
        if redirect_url is not None:
            body_dict["redirect_url"] = redirect_url

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id, 'add-provider'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceIntegrationsServiceAccountsAddProviderOutput.from_dict)

    def reauthenticate(self, instance_id: str, integration_id: str, service_account_id: str, *, integration_instance_provider_id: Optional[str] = None, redirect_url: Optional[str] = None) -> DashboardInstanceIntegrationsServiceAccountsReauthenticateOutput:
        """
    Reauthenticate service account
    Creates an integration setup session that replaces the service account’s credentials. Consumers keep using the service account and get the new credentials once the setup succeeds.

    :param instance_id: str
    :param integration_id: str
    :param service_account_id: str
    :param integration_instance_provider_id: Optional[str] (optional)
    :param redirect_url: Optional[str] (optional)
    :return: DashboardInstanceIntegrationsServiceAccountsReauthenticateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if integration_instance_provider_id is not None:
            body_dict["integration_instance_provider_id"] = integration_instance_provider_id
        if redirect_url is not None:
            body_dict["redirect_url"] = redirect_url

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'integrations', integration_id, 'service-accounts', service_account_id, 'reauthenticate'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceIntegrationsServiceAccountsReauthenticateOutput.from_dict)