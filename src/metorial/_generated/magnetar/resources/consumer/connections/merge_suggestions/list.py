from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputItemsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputItemsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputItemsAccount:
    object: str
    id: str
    type: str
    status: str
    is_profile_pending: bool
    is_identified: bool
    needs_scope_upgrade: bool
    provider_id: str
    created_at: datetime
    updated_at: datetime
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConsumerConnectionsMergeSuggestionsListOutputItemsAccountProfile] = None
    service_account: Optional[ConsumerConnectionsMergeSuggestionsListOutputItemsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccount:
    object: str
    id: str
    type: str
    status: str
    is_profile_pending: bool
    is_identified: bool
    needs_scope_upgrade: bool
    provider_id: str
    created_at: datetime
    updated_at: datetime
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountProfile] = None
    service_account: Optional[ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputItems:
    object: str
    id: str
    connection_id: str
    account: ConsumerConnectionsMergeSuggestionsListOutputItemsAccount
    duplicate_account: ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccount
    created_at: datetime
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsListOutput:
    object: str
    items: List[ConsumerConnectionsMergeSuggestionsListOutputItems]
    pagination: ConsumerConnectionsMergeSuggestionsListOutputPagination


class mapConsumerConnectionsMergeSuggestionsListOutputItemsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputItemsAccountProfile:
        return ConsumerConnectionsMergeSuggestionsListOutputItemsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputItemsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutputItemsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputItemsAccountServiceAccount:
        return ConsumerConnectionsMergeSuggestionsListOutputItemsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputItemsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutputItemsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputItemsAccount:
        return ConsumerConnectionsMergeSuggestionsListOutputItemsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionsMergeSuggestionsListOutputItemsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionsMergeSuggestionsListOutputItemsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputItemsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountProfile:
        return ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountServiceAccount:
        return ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccount:
        return ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputItems:
        return ConsumerConnectionsMergeSuggestionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        account=mapConsumerConnectionsMergeSuggestionsListOutputItemsAccount.from_dict(data.get('account')) if data.get('account') else None,
        duplicate_account=mapConsumerConnectionsMergeSuggestionsListOutputItemsDuplicateAccount.from_dict(data.get('duplicate_account')) if data.get('duplicate_account') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutputPagination:
        return ConsumerConnectionsMergeSuggestionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListOutput:
        return ConsumerConnectionsMergeSuggestionsListOutput(
        object=data.get('object'),
        items=[mapConsumerConnectionsMergeSuggestionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerConnectionsMergeSuggestionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerConnectionsMergeSuggestionsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConsumerConnectionsMergeSuggestionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsListQuery:
        return ConsumerConnectionsMergeSuggestionsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

