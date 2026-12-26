from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayCustomProvidersListOutput, DashboardInstanceAiGatewayCustomProvidersListOutput, mapDashboardInstanceAiGatewayCustomProvidersListQuery, DashboardInstanceAiGatewayCustomProvidersListQuery, mapDashboardInstanceAiGatewayCustomProvidersGetOutput, DashboardInstanceAiGatewayCustomProvidersGetOutput, mapDashboardInstanceAiGatewayCustomProvidersCreateOutput, DashboardInstanceAiGatewayCustomProvidersCreateOutput, mapDashboardInstanceAiGatewayCustomProvidersCreateBody, DashboardInstanceAiGatewayCustomProvidersCreateBody, mapDashboardInstanceAiGatewayCustomProvidersUpdateOutput, DashboardInstanceAiGatewayCustomProvidersUpdateOutput, mapDashboardInstanceAiGatewayCustomProvidersUpdateBody, DashboardInstanceAiGatewayCustomProvidersUpdateBody, mapDashboardInstanceAiGatewayCustomProvidersDeleteOutput, DashboardInstanceAiGatewayCustomProvidersDeleteOutput, mapDashboardInstanceAiGatewayCustomProvidersRefreshModelsOutput, DashboardInstanceAiGatewayCustomProvidersRefreshModelsOutput, mapDashboardInstanceAiGatewayCustomProvidersDiscoverModelsOutput, DashboardInstanceAiGatewayCustomProvidersDiscoverModelsOutput, mapDashboardInstanceAiGatewayCustomProvidersDiscoverModelsBody, DashboardInstanceAiGatewayCustomProvidersDiscoverModelsBody

class MetorialDashboardInstanceAiGatewayCustomProvidersEndpoint(BaseMetorialEndpoint):
    """An OpenAI or Anthropic compatible endpoint you run or rent, such as vLLM, Ollama or a hosted inference service. Connect it with credentials like any provider; the gateway fetches its model list about every hour."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, id: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAiGatewayCustomProvidersListOutput:
        """
    List AI gateway custom providers
    Returns a paginated list of custom providers. Deleted custom providers are not included.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param id: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAiGatewayCustomProvidersListOutput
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
        if id is not None:
            query_dict["id"] = id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayCustomProvidersListOutput.from_dict)

    def get(self, instance_id: str, custom_provider_id: str) -> DashboardInstanceAiGatewayCustomProvidersGetOutput:
        """
    Get AI gateway custom provider
    Retrieves a custom provider by ID or slug.

    :param instance_id: str
    :param custom_provider_id: str
    :return: DashboardInstanceAiGatewayCustomProvidersGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayCustomProvidersGetOutput.from_dict)

    def create(self, instance_id: str, *, slug: str, name: str, dialect: str, base_url: str, description: Optional[str] = None, allow_undeclared_models: Optional[bool] = None) -> DashboardInstanceAiGatewayCustomProvidersCreateOutput:
        """
    Create AI gateway custom provider
    Adds a custom provider. Create a provider connection with its slug to give the gateway credentials for it; its models are fetched once a connection exists.

    :param instance_id: str
    :param slug: str
    :param name: str
    :param description: Optional[str] (optional)
    :param dialect: str
    :param base_url: str
    :param allow_undeclared_models: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayCustomProvidersCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["slug"] = slug
        body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        body_dict["dialect"] = dialect
        body_dict["base_url"] = base_url
        if allow_undeclared_models is not None:
            body_dict["allow_undeclared_models"] = allow_undeclared_models

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayCustomProvidersCreateOutput.from_dict)

    def update(self, instance_id: str, custom_provider_id: str, *, name: Optional[str] = None, description: Optional[str] = None, dialect: Optional[str] = None, base_url: Optional[str] = None, allow_undeclared_models: Optional[bool] = None) -> DashboardInstanceAiGatewayCustomProvidersUpdateOutput:
        """
    Update AI gateway custom provider
    Updates a custom provider. Changing the dialect or base URL re-checks its connections and fetches its model list again.

    :param instance_id: str
    :param custom_provider_id: str
    :param name: Optional[str] (optional)
    :param description: Optional[str] (optional)
    :param dialect: Optional[str] (optional)
    :param base_url: Optional[str] (optional)
    :param allow_undeclared_models: Optional[bool] (optional)
    :return: DashboardInstanceAiGatewayCustomProvidersUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if description is not None:
            body_dict["description"] = description
        if dialect is not None:
            body_dict["dialect"] = dialect
        if base_url is not None:
            body_dict["base_url"] = base_url
        if allow_undeclared_models is not None:
            body_dict["allow_undeclared_models"] = allow_undeclared_models

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayCustomProvidersUpdateOutput.from_dict)

    def delete(self, instance_id: str, custom_provider_id: str) -> DashboardInstanceAiGatewayCustomProvidersDeleteOutput:
        """
    Delete AI gateway custom provider
    Deletes a custom provider and its connections. Requests are no longer routed to it.

    :param instance_id: str
    :param custom_provider_id: str
    :return: DashboardInstanceAiGatewayCustomProvidersDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayCustomProvidersDeleteOutput.from_dict)

    def refresh_models(self, instance_id: str, custom_provider_id: str) -> DashboardInstanceAiGatewayCustomProvidersRefreshModelsOutput:
        """
    Refresh AI gateway custom provider models
    Fetches the provider's model list now instead of waiting for the hourly refresh. The fetch runs in the background; `model_sync` shows its progress.

    :param instance_id: str
    :param custom_provider_id: str
    :return: DashboardInstanceAiGatewayCustomProvidersRefreshModelsOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id, 'refresh-models']
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayCustomProvidersRefreshModelsOutput.from_dict)

    def discover_models(self, instance_id: str, *, dialect: str, base_url: str, credentials: Optional[Dict[str, Union[str, Dict[str, str]]]] = None) -> DashboardInstanceAiGatewayCustomProvidersDiscoverModelsOutput:
        """
    Discover AI gateway custom provider models
    Fetches the first page of an endpoint's model list without saving anything, to test a base URL and credentials before creating a custom provider.

    :param instance_id: str
    :param dialect: str
    :param base_url: str
    :param credentials: Optional[Dict[str, Union[str, Dict[str, str]]]] (optional)
    :return: DashboardInstanceAiGatewayCustomProvidersDiscoverModelsOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["dialect"] = dialect
        body_dict["base_url"] = base_url
        if credentials is not None:
            body_dict["credentials"] = credentials

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', 'discover-models'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayCustomProvidersDiscoverModelsOutput.from_dict)