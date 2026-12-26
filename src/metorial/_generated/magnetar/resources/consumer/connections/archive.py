from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsArchiveOutputAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsArchiveOutputAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionsArchiveOutputAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ConsumerConnectionsArchiveOutputAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsArchiveOutputAccounts:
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
    sources: List[ConsumerConnectionsArchiveOutputAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConsumerConnectionsArchiveOutputAccountsProfile] = None
    service_account: Optional[ConsumerConnectionsArchiveOutputAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ConsumerConnectionsArchiveOutputAccountsIntegrationInstance] = None
@dataclass
class ConsumerConnectionsArchiveOutputIntegration:
    id: str
    name: str
@dataclass
class ConsumerConnectionsArchiveOutputConsumerOrganizationMember:
    id: str
@dataclass
class ConsumerConnectionsArchiveOutputConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConsumerConnectionsArchiveOutputConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConsumerConnectionsArchiveOutputConsumerOrganizationMember] = None
    consumer: Optional[ConsumerConnectionsArchiveOutputConsumerConsumer] = None
@dataclass
class ConsumerConnectionsArchiveOutputConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsArchiveOutput:
    object: str
    id: str
    status: str
    accounts: List[ConsumerConnectionsArchiveOutputAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[ConsumerConnectionsArchiveOutputIntegration] = None
    consumer: Optional[ConsumerConnectionsArchiveOutputConsumer] = None
    consumer_profile: Optional[ConsumerConnectionsArchiveOutputConsumerProfile] = None


class mapConsumerConnectionsArchiveOutputAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputAccountsProfile:
        return ConsumerConnectionsArchiveOutputAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputAccountsServiceAccount:
        return ConsumerConnectionsArchiveOutputAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputAccountsIntegrationInstance:
        return ConsumerConnectionsArchiveOutputAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputAccountsSources:
        return ConsumerConnectionsArchiveOutputAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputAccounts:
        return ConsumerConnectionsArchiveOutputAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionsArchiveOutputAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionsArchiveOutputAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapConsumerConnectionsArchiveOutputAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapConsumerConnectionsArchiveOutputAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputIntegration:
        return ConsumerConnectionsArchiveOutputIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputConsumerOrganizationMember:
        return ConsumerConnectionsArchiveOutputConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputConsumerConsumer:
        return ConsumerConnectionsArchiveOutputConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputConsumer:
        return ConsumerConnectionsArchiveOutputConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConsumerConnectionsArchiveOutputConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConsumerConnectionsArchiveOutputConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutputConsumerProfile:
        return ConsumerConnectionsArchiveOutputConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsArchiveOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsArchiveOutput:
        return ConsumerConnectionsArchiveOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConsumerConnectionsArchiveOutputAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapConsumerConnectionsArchiveOutputIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapConsumerConnectionsArchiveOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapConsumerConnectionsArchiveOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsArchiveOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

