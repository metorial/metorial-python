from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectionsListOutputItemsAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class DashboardInstanceConnectionsListOutputItemsAccountsServiceAccount:
    id: str
    name: str
@dataclass
class DashboardInstanceConnectionsListOutputItemsAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class DashboardInstanceConnectionsListOutputItemsAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectionsListOutputItemsAccounts:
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
    sources: List[DashboardInstanceConnectionsListOutputItemsAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[DashboardInstanceConnectionsListOutputItemsAccountsProfile] = None
    service_account: Optional[DashboardInstanceConnectionsListOutputItemsAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[DashboardInstanceConnectionsListOutputItemsAccountsIntegrationInstance] = None
@dataclass
class DashboardInstanceConnectionsListOutputItemsIntegration:
    id: str
    name: str
@dataclass
class DashboardInstanceConnectionsListOutputItemsConsumerOrganizationMember:
    id: str
@dataclass
class DashboardInstanceConnectionsListOutputItemsConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectionsListOutputItemsConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[DashboardInstanceConnectionsListOutputItemsConsumerOrganizationMember] = None
    consumer: Optional[DashboardInstanceConnectionsListOutputItemsConsumerConsumer] = None
@dataclass
class DashboardInstanceConnectionsListOutputItemsConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectionsListOutputItems:
    object: str
    id: str
    status: str
    accounts: List[DashboardInstanceConnectionsListOutputItemsAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[DashboardInstanceConnectionsListOutputItemsIntegration] = None
    consumer: Optional[DashboardInstanceConnectionsListOutputItemsConsumer] = None
    consumer_profile: Optional[DashboardInstanceConnectionsListOutputItemsConsumerProfile] = None
@dataclass
class DashboardInstanceConnectionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceConnectionsListOutput:
    object: str
    items: List[DashboardInstanceConnectionsListOutputItems]
    pagination: DashboardInstanceConnectionsListOutputPagination


class mapDashboardInstanceConnectionsListOutputItemsAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsAccountsProfile:
        return DashboardInstanceConnectionsListOutputItemsAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsAccountsServiceAccount:
        return DashboardInstanceConnectionsListOutputItemsAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsAccountsIntegrationInstance:
        return DashboardInstanceConnectionsListOutputItemsAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsAccountsSources:
        return DashboardInstanceConnectionsListOutputItemsAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsAccounts:
        return DashboardInstanceConnectionsListOutputItemsAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapDashboardInstanceConnectionsListOutputItemsAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapDashboardInstanceConnectionsListOutputItemsAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapDashboardInstanceConnectionsListOutputItemsAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapDashboardInstanceConnectionsListOutputItemsAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsIntegration:
        return DashboardInstanceConnectionsListOutputItemsIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsConsumerOrganizationMember:
        return DashboardInstanceConnectionsListOutputItemsConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsConsumerConsumer:
        return DashboardInstanceConnectionsListOutputItemsConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsConsumer:
        return DashboardInstanceConnectionsListOutputItemsConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapDashboardInstanceConnectionsListOutputItemsConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapDashboardInstanceConnectionsListOutputItemsConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItemsConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItemsConsumerProfile:
        return DashboardInstanceConnectionsListOutputItemsConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItemsConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputItems:
        return DashboardInstanceConnectionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapDashboardInstanceConnectionsListOutputItemsAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapDashboardInstanceConnectionsListOutputItemsIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapDashboardInstanceConnectionsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapDashboardInstanceConnectionsListOutputItemsConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutputPagination:
        return DashboardInstanceConnectionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListOutput:
        return DashboardInstanceConnectionsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceConnectionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceConnectionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectionsListQuery:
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


class mapDashboardInstanceConnectionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsListQuery:
        return DashboardInstanceConnectionsListQuery(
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
    def to_dict(value: Union[DashboardInstanceConnectionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

