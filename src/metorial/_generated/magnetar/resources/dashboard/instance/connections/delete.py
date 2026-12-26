from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectionsDeleteOutputAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class DashboardInstanceConnectionsDeleteOutputAccountsServiceAccount:
    id: str
    name: str
@dataclass
class DashboardInstanceConnectionsDeleteOutputAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class DashboardInstanceConnectionsDeleteOutputAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectionsDeleteOutputAccounts:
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
    sources: List[DashboardInstanceConnectionsDeleteOutputAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[DashboardInstanceConnectionsDeleteOutputAccountsProfile] = None
    service_account: Optional[DashboardInstanceConnectionsDeleteOutputAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[DashboardInstanceConnectionsDeleteOutputAccountsIntegrationInstance] = None
@dataclass
class DashboardInstanceConnectionsDeleteOutputIntegration:
    id: str
    name: str
@dataclass
class DashboardInstanceConnectionsDeleteOutputConsumerOrganizationMember:
    id: str
@dataclass
class DashboardInstanceConnectionsDeleteOutputConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectionsDeleteOutputConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[DashboardInstanceConnectionsDeleteOutputConsumerOrganizationMember] = None
    consumer: Optional[DashboardInstanceConnectionsDeleteOutputConsumerConsumer] = None
@dataclass
class DashboardInstanceConnectionsDeleteOutputConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectionsDeleteOutput:
    object: str
    id: str
    status: str
    accounts: List[DashboardInstanceConnectionsDeleteOutputAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[DashboardInstanceConnectionsDeleteOutputIntegration] = None
    consumer: Optional[DashboardInstanceConnectionsDeleteOutputConsumer] = None
    consumer_profile: Optional[DashboardInstanceConnectionsDeleteOutputConsumerProfile] = None


class mapDashboardInstanceConnectionsDeleteOutputAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputAccountsProfile:
        return DashboardInstanceConnectionsDeleteOutputAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputAccountsServiceAccount:
        return DashboardInstanceConnectionsDeleteOutputAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputAccountsIntegrationInstance:
        return DashboardInstanceConnectionsDeleteOutputAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputAccountsSources:
        return DashboardInstanceConnectionsDeleteOutputAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputAccounts:
        return DashboardInstanceConnectionsDeleteOutputAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapDashboardInstanceConnectionsDeleteOutputAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapDashboardInstanceConnectionsDeleteOutputAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapDashboardInstanceConnectionsDeleteOutputAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapDashboardInstanceConnectionsDeleteOutputAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputIntegration:
        return DashboardInstanceConnectionsDeleteOutputIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputConsumerOrganizationMember:
        return DashboardInstanceConnectionsDeleteOutputConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputConsumerConsumer:
        return DashboardInstanceConnectionsDeleteOutputConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputConsumer:
        return DashboardInstanceConnectionsDeleteOutputConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapDashboardInstanceConnectionsDeleteOutputConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapDashboardInstanceConnectionsDeleteOutputConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutputConsumerProfile:
        return DashboardInstanceConnectionsDeleteOutputConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectionsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectionsDeleteOutput:
        return DashboardInstanceConnectionsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapDashboardInstanceConnectionsDeleteOutputAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapDashboardInstanceConnectionsDeleteOutputIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapDashboardInstanceConnectionsDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapDashboardInstanceConnectionsDeleteOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectionsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

