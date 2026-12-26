from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionSetupsCreateOutputConnectionAccountsProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionSetupsCreateOutputConnectionAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionSetupsCreateOutputConnectionAccounts:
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
    profile: Optional[ConsumerConnectionSetupsCreateOutputConnectionAccountsProfile] = None
    service_account: Optional[ConsumerConnectionSetupsCreateOutputConnectionAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionSetupsCreateOutputConnectionProvidersServiceAccounts:
    object: str
    id: str
    name: str
    is_default: bool
@dataclass
class ConsumerConnectionSetupsCreateOutputConnectionProviders:
    object: str
    id: str
    integration_id: str
    name: str
    status: str
    account_ids: List[str]
    service_accounts: List[ConsumerConnectionSetupsCreateOutputConnectionProvidersServiceAccounts]
    personal_allowed: bool
    setup_required: bool
@dataclass
class ConsumerConnectionSetupsCreateOutputConnection:
    object: str
    id: str
    status: str
    accounts: List[ConsumerConnectionSetupsCreateOutputConnectionAccounts]
    created_at: datetime
    updated_at: datetime
    providers: List[ConsumerConnectionSetupsCreateOutputConnectionProviders]
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionSetupsCreateOutput:
    object: str
    id: str
    status: str
    intent: str
    integration_id: str
    connector_id: str
    remaining_integration_ids: List[str]
    url: str
    account_ids: List[str]
    provider_ids: List[str]
    unavailable_provider_ids: List[str]
    created_at: datetime
    expires_at: datetime
    account_id: Optional[str] = None
    redirect_url: Optional[str] = None
    connection: Optional[ConsumerConnectionSetupsCreateOutputConnection] = None
    completed_at: Optional[datetime] = None


class mapConsumerConnectionSetupsCreateOutputConnectionAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateOutputConnectionAccountsProfile:
        return ConsumerConnectionSetupsCreateOutputConnectionAccountsProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateOutputConnectionAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsCreateOutputConnectionAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateOutputConnectionAccountsServiceAccount:
        return ConsumerConnectionSetupsCreateOutputConnectionAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateOutputConnectionAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsCreateOutputConnectionAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateOutputConnectionAccounts:
        return ConsumerConnectionSetupsCreateOutputConnectionAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionSetupsCreateOutputConnectionAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionSetupsCreateOutputConnectionAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateOutputConnectionAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsCreateOutputConnectionProvidersServiceAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateOutputConnectionProvidersServiceAccounts:
        return ConsumerConnectionSetupsCreateOutputConnectionProvidersServiceAccounts(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateOutputConnectionProvidersServiceAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsCreateOutputConnectionProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateOutputConnectionProviders:
        return ConsumerConnectionSetupsCreateOutputConnectionProviders(
        object=data.get('object'),
        id=data.get('id'),
        integration_id=data.get('integration_id'),
        name=data.get('name'),
        status=data.get('status'),
        account_ids=data.get('account_ids', []),
        service_accounts=[mapConsumerConnectionSetupsCreateOutputConnectionProvidersServiceAccounts.from_dict(item) for item in data.get('service_accounts', []) if item],
        personal_allowed=data.get('personal_allowed'),
        setup_required=data.get('setup_required')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateOutputConnectionProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsCreateOutputConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateOutputConnection:
        return ConsumerConnectionSetupsCreateOutputConnection(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConsumerConnectionSetupsCreateOutputConnectionAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        providers=[mapConsumerConnectionSetupsCreateOutputConnectionProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateOutputConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateOutput:
        return ConsumerConnectionSetupsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        intent=data.get('intent'),
        integration_id=data.get('integration_id'),
        connector_id=data.get('connector_id'),
        remaining_integration_ids=data.get('remaining_integration_ids', []),
        account_id=data.get('account_id'),
        url=data.get('url'),
        redirect_url=data.get('redirect_url'),
        connection=mapConsumerConnectionSetupsCreateOutputConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        account_ids=data.get('account_ids', []),
        provider_ids=data.get('provider_ids', []),
        unavailable_provider_ids=data.get('unavailable_provider_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerConnectionSetupsCreateBody:
    intent: str
    integration_id: Optional[str] = None
    catalog_item_id: Optional[str] = None
    connector_id: Optional[str] = None
    account_id: Optional[str] = None
    provider_id: Optional[str] = None
    redirect_url: Optional[str] = None


class mapConsumerConnectionSetupsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsCreateBody:
        return ConsumerConnectionSetupsCreateBody(
        integration_id=data.get('integration_id'),
        catalog_item_id=data.get('catalog_item_id'),
        connector_id=data.get('connector_id'),
        intent=data.get('intent'),
        account_id=data.get('account_id'),
        provider_id=data.get('provider_id'),
        redirect_url=data.get('redirect_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

