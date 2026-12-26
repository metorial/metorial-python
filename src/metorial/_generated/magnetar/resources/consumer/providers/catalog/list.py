from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerProvidersCatalogListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerProvidersCatalogListOutput:
    object: str
    items: List[Dict[str, Any]]
    pagination: ConsumerProvidersCatalogListOutputPagination


class mapConsumerProvidersCatalogListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersCatalogListOutputPagination:
        return ConsumerProvidersCatalogListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersCatalogListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerProvidersCatalogListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersCatalogListOutput:
        return ConsumerProvidersCatalogListOutput(
        object=data.get('object'),
        items=data.get('items', []),
        pagination=mapConsumerProvidersCatalogListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersCatalogListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerProvidersCatalogListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    search: Optional[str] = None
    provider_group_id: Optional[Union[str, List[str]]] = None
    category_id: Optional[Union[str, List[str]]] = None
    connection_status: Optional[Union[str, List[str]]] = None


class mapConsumerProvidersCatalogListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersCatalogListQuery:
        return ConsumerProvidersCatalogListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        search=data.get('search'),
        provider_group_id=data.get('provider_group_id'),
        category_id=data.get('category_id'),
        connection_status=data.get('connection_status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersCatalogListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

