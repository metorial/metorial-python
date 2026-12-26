from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionSetupsGetOutputConnectionAccountsProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionSetupsGetOutputConnectionAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionSetupsGetOutputConnectionAccounts:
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
    profile: Optional[ConsumerConnectionSetupsGetOutputConnectionAccountsProfile] = None
    service_account: Optional[ConsumerConnectionSetupsGetOutputConnectionAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionSetupsGetOutputConnectionProvidersServiceAccounts:
    object: str
    id: str
    name: str
    is_default: bool
@dataclass
class ConsumerConnectionSetupsGetOutputConnectionProviders:
    object: str
    id: str
    integration_id: str
    name: str
    status: str
    account_ids: List[str]
    service_accounts: List[ConsumerConnectionSetupsGetOutputConnectionProvidersServiceAccounts]
    personal_allowed: bool
    setup_required: bool
@dataclass
class ConsumerConnectionSetupsGetOutputConnection:
    object: str
    id: str
    status: str
    accounts: List[ConsumerConnectionSetupsGetOutputConnectionAccounts]
    created_at: datetime
    updated_at: datetime
    providers: List[ConsumerConnectionSetupsGetOutputConnectionProviders]
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionSetupsGetOutput:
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
    connection: Optional[ConsumerConnectionSetupsGetOutputConnection] = None
    completed_at: Optional[datetime] = None


class mapConsumerConnectionSetupsGetOutputConnectionAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsGetOutputConnectionAccountsProfile:
        return ConsumerConnectionSetupsGetOutputConnectionAccountsProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsGetOutputConnectionAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsGetOutputConnectionAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsGetOutputConnectionAccountsServiceAccount:
        return ConsumerConnectionSetupsGetOutputConnectionAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsGetOutputConnectionAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsGetOutputConnectionAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsGetOutputConnectionAccounts:
        return ConsumerConnectionSetupsGetOutputConnectionAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionSetupsGetOutputConnectionAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionSetupsGetOutputConnectionAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsGetOutputConnectionAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsGetOutputConnectionProvidersServiceAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsGetOutputConnectionProvidersServiceAccounts:
        return ConsumerConnectionSetupsGetOutputConnectionProvidersServiceAccounts(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsGetOutputConnectionProvidersServiceAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsGetOutputConnectionProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsGetOutputConnectionProviders:
        return ConsumerConnectionSetupsGetOutputConnectionProviders(
        object=data.get('object'),
        id=data.get('id'),
        integration_id=data.get('integration_id'),
        name=data.get('name'),
        status=data.get('status'),
        account_ids=data.get('account_ids', []),
        service_accounts=[mapConsumerConnectionSetupsGetOutputConnectionProvidersServiceAccounts.from_dict(item) for item in data.get('service_accounts', []) if item],
        personal_allowed=data.get('personal_allowed'),
        setup_required=data.get('setup_required')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsGetOutputConnectionProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsGetOutputConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsGetOutputConnection:
        return ConsumerConnectionSetupsGetOutputConnection(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConsumerConnectionSetupsGetOutputConnectionAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        providers=[mapConsumerConnectionSetupsGetOutputConnectionProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsGetOutputConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionSetupsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionSetupsGetOutput:
        return ConsumerConnectionSetupsGetOutput(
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
        connection=mapConsumerConnectionSetupsGetOutputConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        account_ids=data.get('account_ids', []),
        provider_ids=data.get('provider_ids', []),
        unavailable_provider_ids=data.get('unavailable_provider_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionSetupsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

