from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsAccountsCredentialsListOutputItemsPinnedServers:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerConnectionsAccountsCredentialsListOutputItemsProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsAccountsCredentialsListOutputItems:
    object: str
    id: str
    status: str
    pinned_servers: List[ConsumerConnectionsAccountsCredentialsListOutputItemsPinnedServers]
    created_at: datetime
    signed_in_at: datetime
    profile: Optional[ConsumerConnectionsAccountsCredentialsListOutputItemsProfile] = None
    superseded_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsAccountsCredentialsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerConnectionsAccountsCredentialsListOutput:
    object: str
    items: List[ConsumerConnectionsAccountsCredentialsListOutputItems]
    pagination: ConsumerConnectionsAccountsCredentialsListOutputPagination


class mapConsumerConnectionsAccountsCredentialsListOutputItemsPinnedServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsCredentialsListOutputItemsPinnedServers:
        return ConsumerConnectionsAccountsCredentialsListOutputItemsPinnedServers(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsCredentialsListOutputItemsPinnedServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsCredentialsListOutputItemsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsCredentialsListOutputItemsProfile:
        return ConsumerConnectionsAccountsCredentialsListOutputItemsProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsCredentialsListOutputItemsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsCredentialsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsCredentialsListOutputItems:
        return ConsumerConnectionsAccountsCredentialsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        pinned_servers=[mapConsumerConnectionsAccountsCredentialsListOutputItemsPinnedServers.from_dict(item) for item in data.get('pinned_servers', []) if item],
        profile=mapConsumerConnectionsAccountsCredentialsListOutputItemsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        signed_in_at=datetime.fromisoformat(data.get('signed_in_at').replace('Z', '+00:00')) if data.get('signed_in_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsCredentialsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsCredentialsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsCredentialsListOutputPagination:
        return ConsumerConnectionsAccountsCredentialsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsCredentialsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsCredentialsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsCredentialsListOutput:
        return ConsumerConnectionsAccountsCredentialsListOutput(
        object=data.get('object'),
        items=[mapConsumerConnectionsAccountsCredentialsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerConnectionsAccountsCredentialsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsCredentialsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerConnectionsAccountsCredentialsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConsumerConnectionsAccountsCredentialsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsCredentialsListQuery:
        return ConsumerConnectionsAccountsCredentialsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsCredentialsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

