from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerProvidersCatalogPopularListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerProvidersCatalogPopularListOutput:
    object: str
    items: List[Dict[str, Any]]
    pagination: ConsumerProvidersCatalogPopularListOutputPagination


class mapConsumerProvidersCatalogPopularListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersCatalogPopularListOutputPagination:
        return ConsumerProvidersCatalogPopularListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersCatalogPopularListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerProvidersCatalogPopularListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersCatalogPopularListOutput:
        return ConsumerProvidersCatalogPopularListOutput(
        object=data.get('object'),
        items=data.get('items', []),
        pagination=mapConsumerProvidersCatalogPopularListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersCatalogPopularListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerProvidersCatalogPopularListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConsumerProvidersCatalogPopularListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersCatalogPopularListQuery:
        return ConsumerProvidersCatalogPopularListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersCatalogPopularListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

