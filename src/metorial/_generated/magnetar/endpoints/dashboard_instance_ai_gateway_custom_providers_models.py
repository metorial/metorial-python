from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayCustomProvidersModelsListOutput, DashboardInstanceAiGatewayCustomProvidersModelsListOutput, mapDashboardInstanceAiGatewayCustomProvidersModelsListQuery, DashboardInstanceAiGatewayCustomProvidersModelsListQuery, mapDashboardInstanceAiGatewayCustomProvidersModelsGetOutput, DashboardInstanceAiGatewayCustomProvidersModelsGetOutput, mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutput, DashboardInstanceAiGatewayCustomProvidersModelsCreateOutput, mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBody, DashboardInstanceAiGatewayCustomProvidersModelsCreateBody, mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput, DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput, mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBody, DashboardInstanceAiGatewayCustomProvidersModelsUpdateBody, mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput, DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput

class MetorialDashboardInstanceAiGatewayCustomProvidersModelsEndpoint(BaseMetorialEndpoint):
    """A model a custom provider serves: fetched from its model list or added by hand. Request it as `<provider slug>:<model id>`, or link it to a catalog model to serve that model's requests."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, custom_provider_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, availability: Optional[Union[str, List[str]]] = None, search: Optional[str] = None) -> DashboardInstanceAiGatewayCustomProvidersModelsListOutput:
        """
    List AI gateway custom provider models
    Returns a paginated list of a custom provider's models.

    :param instance_id: str
    :param custom_provider_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param availability: Optional[Union[str, List[str]]] (optional)
    :param search: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayCustomProvidersModelsListOutput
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
        if availability is not None:
            query_dict["availability"] = availability
        if search is not None:
            query_dict["search"] = search

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id, 'models'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayCustomProvidersModelsListOutput.from_dict)

    def get(self, instance_id: str, custom_provider_id: str, model_id: str) -> DashboardInstanceAiGatewayCustomProvidersModelsGetOutput:
        """
    Get AI gateway custom provider model
    Retrieves a custom provider model by ID.

    :param instance_id: str
    :param custom_provider_id: str
    :param model_id: str
    :return: DashboardInstanceAiGatewayCustomProvidersModelsGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id, 'models', model_id]
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayCustomProvidersModelsGetOutput.from_dict)

    def create(self, instance_id: str, custom_provider_id: str, *, vendor_model_id: str, name: Optional[str] = None, enabled: Optional[bool] = None, catalog_model: Optional[Union[Any, str]] = None, pricing: Optional[Dict[str, Any]] = None, context_tokens: Optional[float] = None, output_tokens: Optional[float] = None) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutput:
        """
    Create AI gateway custom provider model
    Adds a model by hand, for a provider without a model list endpoint or a model its list leaves out. Models added by hand stay when the provider's list doesn't include them.

    :param instance_id: str
    :param custom_provider_id: str
    :param vendor_model_id: str
    :param name: Optional[str] (optional)
    :param enabled: Optional[bool] (optional)
    :param catalog_model: Optional[Union[Any, str]] (optional)
    :param pricing: Optional[Dict[str, Any]] (optional)
    :param context_tokens: Optional[float] (optional)
    :param output_tokens: Optional[float] (optional)
    :return: DashboardInstanceAiGatewayCustomProvidersModelsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["vendor_model_id"] = vendor_model_id
        if name is not None:
            body_dict["name"] = name
        if enabled is not None:
            body_dict["enabled"] = enabled
        if catalog_model is not None:
            body_dict["catalog_model"] = catalog_model
        if pricing is not None:
            body_dict["pricing"] = pricing
        if context_tokens is not None:
            body_dict["context_tokens"] = context_tokens
        if output_tokens is not None:
            body_dict["output_tokens"] = output_tokens

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id, 'models'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutput.from_dict)

    def update(self, instance_id: str, custom_provider_id: str, model_id: str, *, name: Optional[str] = None, enabled: Optional[bool] = None, catalog_model: Optional[Union[Any, str]] = None, pricing: Optional[Dict[str, Any]] = None, context_tokens: Optional[float] = None, output_tokens: Optional[float] = None) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput:
        """
    Update AI gateway custom provider model
    Updates a custom provider model's name, price, limits or catalog link, or turns it on or off.

    :param instance_id: str
    :param custom_provider_id: str
    :param model_id: str
    :param name: Optional[str] (optional)
    :param enabled: Optional[bool] (optional)
    :param catalog_model: Optional[Union[Any, str]] (optional)
    :param pricing: Optional[Dict[str, Any]] (optional)
    :param context_tokens: Optional[float] (optional)
    :param output_tokens: Optional[float] (optional)
    :return: DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if name is not None:
            body_dict["name"] = name
        if enabled is not None:
            body_dict["enabled"] = enabled
        if catalog_model is not None:
            body_dict["catalog_model"] = catalog_model
        if pricing is not None:
            body_dict["pricing"] = pricing
        if context_tokens is not None:
            body_dict["context_tokens"] = context_tokens
        if output_tokens is not None:
            body_dict["output_tokens"] = output_tokens

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id, 'models', model_id],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput.from_dict)

    def delete(self, instance_id: str, custom_provider_id: str, model_id: str) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput:
        """
    Delete AI gateway custom provider model
    Deletes a model you added by hand, or one the provider's list no longer includes. Turn listed models off instead.

    :param instance_id: str
    :param custom_provider_id: str
    :param model_id: str
    :return: DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'custom-providers', custom_provider_id, 'models', model_id]
        )
        return self._delete(request).transform(mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput.from_dict)