from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectionsListOutputItemsAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ManagementInstanceConnectionsListOutputItemsAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ManagementInstanceConnectionsListOutputItemsAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ManagementInstanceConnectionsListOutputItemsAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectionsListOutputItemsAccounts:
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
    sources: List[ManagementInstanceConnectionsListOutputItemsAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ManagementInstanceConnectionsListOutputItemsAccountsProfile] = None
    service_account: Optional[ManagementInstanceConnectionsListOutputItemsAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ManagementInstanceConnectionsListOutputItemsAccountsIntegrationInstance] = None
@dataclass
class ManagementInstanceConnectionsListOutputItemsIntegration:
    id: str
    name: str
@dataclass
class ManagementInstanceConnectionsListOutputItemsConsumerOrganizationMember:
    id: str
@dataclass
class ManagementInstanceConnectionsListOutputItemsConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectionsListOutputItemsConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ManagementInstanceConnectionsListOutputItemsConsumerOrganizationMember] = None
    consumer: Optional[ManagementInstanceConnectionsListOutputItemsConsumerConsumer] = None
@dataclass
class ManagementInstanceConnectionsListOutputItemsConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectionsListOutputItems:
    object: str
    id: str
    status: str
    accounts: List[ManagementInstanceConnectionsListOutputItemsAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[ManagementInstanceConnectionsListOutputItemsIntegration] = None
    consumer: Optional[ManagementInstanceConnectionsListOutputItemsConsumer] = None
    consumer_profile: Optional[ManagementInstanceConnectionsListOutputItemsConsumerProfile] = None
@dataclass
class ManagementInstanceConnectionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectionsListOutput:
    object: str
    items: List[ManagementInstanceConnectionsListOutputItems]
    pagination: ManagementInstanceConnectionsListOutputPagination


class mapManagementInstanceConnectionsListOutputItemsAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsAccountsProfile:
        return ManagementInstanceConnectionsListOutputItemsAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsAccountsServiceAccount:
        return ManagementInstanceConnectionsListOutputItemsAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsAccountsIntegrationInstance:
        return ManagementInstanceConnectionsListOutputItemsAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsAccountsSources:
        return ManagementInstanceConnectionsListOutputItemsAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsAccounts:
        return ManagementInstanceConnectionsListOutputItemsAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapManagementInstanceConnectionsListOutputItemsAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapManagementInstanceConnectionsListOutputItemsAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapManagementInstanceConnectionsListOutputItemsAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapManagementInstanceConnectionsListOutputItemsAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsIntegration:
        return ManagementInstanceConnectionsListOutputItemsIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsConsumerOrganizationMember:
        return ManagementInstanceConnectionsListOutputItemsConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsConsumerConsumer:
        return ManagementInstanceConnectionsListOutputItemsConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsConsumer:
        return ManagementInstanceConnectionsListOutputItemsConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapManagementInstanceConnectionsListOutputItemsConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapManagementInstanceConnectionsListOutputItemsConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItemsConsumerProfile:
        return ManagementInstanceConnectionsListOutputItemsConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputItems:
        return ManagementInstanceConnectionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapManagementInstanceConnectionsListOutputItemsAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapManagementInstanceConnectionsListOutputItemsIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapManagementInstanceConnectionsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapManagementInstanceConnectionsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutputPagination:
        return ManagementInstanceConnectionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListOutput:
        return ManagementInstanceConnectionsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectionsListQuery:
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


class mapManagementInstanceConnectionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsListQuery:
        return ManagementInstanceConnectionsListQuery(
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
    def to_dict(value: Union[ManagementInstanceConnectionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

