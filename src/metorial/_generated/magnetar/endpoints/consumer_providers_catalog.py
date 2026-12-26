from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerProvidersCatalogListOutput, ConsumerProvidersCatalogListOutput, mapConsumerProvidersCatalogListQuery, ConsumerProvidersCatalogListQuery, mapConsumerProvidersCatalogGetOutput, ConsumerProvidersCatalogGetOutput

class MetorialConsumerProvidersCatalogEndpoint(BaseMetorialEndpoint):
    """Browse and configure portal providers from the consumer side."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, search: Optional[str] = None, provider_group_id: Optional[Union[str, List[str]]] = None, category_id: Optional[Union[str, List[str]]] = None, connection_status: Optional[Union[str, List[str]]] = None) -> ConsumerProvidersCatalogListOutput:
        """
    List consumer provider catalog items
    Returns a paginated list of portal catalog items, with the provider listings and group memberships needed to display them.

    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param search: Optional[str] (optional)
    :param provider_group_id: Optional[Union[str, List[str]]] (optional)
    :param category_id: Optional[Union[str, List[str]]] (optional)
    :param connection_status: Optional[Union[str, List[str]]] (optional)
    :return: ConsumerProvidersCatalogListOutput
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
        if search is not None:
            query_dict["search"] = search
        if provider_group_id is not None:
            query_dict["provider_group_id"] = provider_group_id
        if category_id is not None:
            query_dict["category_id"] = category_id
        if connection_status is not None:
            query_dict["connection_status"] = connection_status

        request = MetorialRequest(
            path=['consumer', 'providers', 'catalog'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerProvidersCatalogListOutput.from_dict)

    def get(self, catalog_item_id: str) -> ConsumerProvidersCatalogGetOutput:
        """
    Get consumer provider catalog item
    Retrieves a portal catalog item, with the provider listings needed to display it.

    :param catalog_item_id: str
    :return: ConsumerProvidersCatalogGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'providers', 'catalog', catalog_item_id]
        )
        return self._get(request).transform(mapConsumerProvidersCatalogGetOutput.from_dict)