from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerTokensListOutputItems:
    object: str
    id: str
    scope: str
    created_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
    server_id: Optional[str] = None
    secret: Optional[str] = None
    last_used_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None
@dataclass
class ConsumerTokensListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerTokensListOutput:
    object: str
    items: List[ConsumerTokensListOutputItems]
    pagination: ConsumerTokensListOutputPagination


class mapConsumerTokensListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerTokensListOutputItems:
        return ConsumerTokensListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        scope=data.get('scope'),
        server_id=data.get('server_id'),
        secret=data.get('secret'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerTokensListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerTokensListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerTokensListOutputPagination:
        return ConsumerTokensListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerTokensListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerTokensListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerTokensListOutput:
        return ConsumerTokensListOutput(
        object=data.get('object'),
        items=[mapConsumerTokensListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerTokensListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerTokensListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerTokensListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    server_id: Optional[str] = None


class mapConsumerTokensListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerTokensListQuery:
        return ConsumerTokensListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        server_id=data.get('server_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerTokensListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

