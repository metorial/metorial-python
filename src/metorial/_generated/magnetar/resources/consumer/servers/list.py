from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerServersListOutputItemsAccount:
    id: str
    status: str
    type: str
    label: Optional[str] = None
@dataclass
class ConsumerServersListOutputItemsUrls:
    oauth: Optional[str] = None
    direct: Optional[str] = None
@dataclass
class ConsumerServersListOutputItems:
    object: str
    id: str
    status: str
    account: ConsumerServersListOutputItemsAccount
    credentials: str
    urls: ConsumerServersListOutputItemsUrls
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
@dataclass
class ConsumerServersListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerServersListOutput:
    object: str
    items: List[ConsumerServersListOutputItems]
    pagination: ConsumerServersListOutputPagination


class mapConsumerServersListOutputItemsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersListOutputItemsAccount:
        return ConsumerServersListOutputItemsAccount(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        type=data.get('type')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersListOutputItemsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersListOutputItemsUrls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersListOutputItemsUrls:
        return ConsumerServersListOutputItemsUrls(
        oauth=data.get('oauth'),
        direct=data.get('direct')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersListOutputItemsUrls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersListOutputItems:
        return ConsumerServersListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        account=mapConsumerServersListOutputItemsAccount.from_dict(data.get('account')) if data.get('account') else None,
        credentials=data.get('credentials'),
        urls=mapConsumerServersListOutputItemsUrls.from_dict(data.get('urls')) if data.get('urls') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersListOutputPagination:
        return ConsumerServersListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersListOutput:
        return ConsumerServersListOutput(
        object=data.get('object'),
        items=[mapConsumerServersListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerServersListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerServersListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    connector_id: Optional[Union[str, List[str]]] = None
    integration_id: Optional[Union[str, List[str]]] = None
    account_id: Optional[Union[str, List[str]]] = None


class mapConsumerServersListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersListQuery:
        return ConsumerServersListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        account_id=data.get('account_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

