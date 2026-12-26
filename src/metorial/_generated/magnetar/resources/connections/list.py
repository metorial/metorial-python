from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectionsListOutputItemsAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConnectionsListOutputItemsAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConnectionsListOutputItemsAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ConnectionsListOutputItemsAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ConnectionsListOutputItemsAccounts:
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
    sources: List[ConnectionsListOutputItemsAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConnectionsListOutputItemsAccountsProfile] = None
    service_account: Optional[ConnectionsListOutputItemsAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ConnectionsListOutputItemsAccountsIntegrationInstance] = None
@dataclass
class ConnectionsListOutputItemsIntegration:
    id: str
    name: str
@dataclass
class ConnectionsListOutputItemsConsumerOrganizationMember:
    id: str
@dataclass
class ConnectionsListOutputItemsConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConnectionsListOutputItemsConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConnectionsListOutputItemsConsumerOrganizationMember] = None
    consumer: Optional[ConnectionsListOutputItemsConsumerConsumer] = None
@dataclass
class ConnectionsListOutputItemsConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class ConnectionsListOutputItems:
    object: str
    id: str
    status: str
    accounts: List[ConnectionsListOutputItemsAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[ConnectionsListOutputItemsIntegration] = None
    consumer: Optional[ConnectionsListOutputItemsConsumer] = None
    consumer_profile: Optional[ConnectionsListOutputItemsConsumerProfile] = None
@dataclass
class ConnectionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectionsListOutput:
    object: str
    items: List[ConnectionsListOutputItems]
    pagination: ConnectionsListOutputPagination


class mapConnectionsListOutputItemsAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsAccountsProfile:
        return ConnectionsListOutputItemsAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsAccountsServiceAccount:
        return ConnectionsListOutputItemsAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsAccountsIntegrationInstance:
        return ConnectionsListOutputItemsAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsAccountsSources:
        return ConnectionsListOutputItemsAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsAccounts:
        return ConnectionsListOutputItemsAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConnectionsListOutputItemsAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConnectionsListOutputItemsAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapConnectionsListOutputItemsAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapConnectionsListOutputItemsAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsIntegration:
        return ConnectionsListOutputItemsIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsConsumerOrganizationMember:
        return ConnectionsListOutputItemsConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsConsumerConsumer:
        return ConnectionsListOutputItemsConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsConsumer:
        return ConnectionsListOutputItemsConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConnectionsListOutputItemsConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConnectionsListOutputItemsConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItemsConsumerProfile:
        return ConnectionsListOutputItemsConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputItems:
        return ConnectionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConnectionsListOutputItemsAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapConnectionsListOutputItemsIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapConnectionsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapConnectionsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutputPagination:
        return ConnectionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListOutput:
        return ConnectionsListOutput(
        object=data.get('object'),
        items=[mapConnectionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectionsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    status: Optional[Union[str, List[str]]] = None
    integration_id: Optional[Union[str, List[str]]] = None
    portal_id: Optional[Union[str, List[str]]] = None
    consumer_id: Optional[Union[str, List[str]]] = None
    consumer_profile_id: Optional[Union[str, List[str]]] = None
    consumer_group_id: Optional[Union[str, List[str]]] = None
    account_type: Optional[Union[str, List[str]]] = None
    needs_reauth: Optional[bool] = None
    search: Optional[str] = None


class mapConnectionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsListQuery:
        return ConnectionsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        portal_id=data.get('portal_id'),
        consumer_id=data.get('consumer_id'),
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_group_id=data.get('consumer_group_id'),
        account_type=data.get('account_type'),
        needs_reauth=data.get('needs_reauth'),
        search=data.get('search')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

