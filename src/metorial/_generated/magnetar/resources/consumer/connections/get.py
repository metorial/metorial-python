from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsGetOutputAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsGetOutputAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionsGetOutputAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ConsumerConnectionsGetOutputAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsGetOutputAccounts:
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
    sources: List[ConsumerConnectionsGetOutputAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConsumerConnectionsGetOutputAccountsProfile] = None
    service_account: Optional[ConsumerConnectionsGetOutputAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ConsumerConnectionsGetOutputAccountsIntegrationInstance] = None
@dataclass
class ConsumerConnectionsGetOutputIntegration:
    id: str
    name: str
@dataclass
class ConsumerConnectionsGetOutputConsumerOrganizationMember:
    id: str
@dataclass
class ConsumerConnectionsGetOutputConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConsumerConnectionsGetOutputConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConsumerConnectionsGetOutputConsumerOrganizationMember] = None
    consumer: Optional[ConsumerConnectionsGetOutputConsumerConsumer] = None
@dataclass
class ConsumerConnectionsGetOutputConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsGetOutput:
    object: str
    id: str
    status: str
    accounts: List[ConsumerConnectionsGetOutputAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[ConsumerConnectionsGetOutputIntegration] = None
    consumer: Optional[ConsumerConnectionsGetOutputConsumer] = None
    consumer_profile: Optional[ConsumerConnectionsGetOutputConsumerProfile] = None


class mapConsumerConnectionsGetOutputAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputAccountsProfile:
        return ConsumerConnectionsGetOutputAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputAccountsServiceAccount:
        return ConsumerConnectionsGetOutputAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputAccountsIntegrationInstance:
        return ConsumerConnectionsGetOutputAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputAccountsSources:
        return ConsumerConnectionsGetOutputAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputAccounts:
        return ConsumerConnectionsGetOutputAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionsGetOutputAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionsGetOutputAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapConsumerConnectionsGetOutputAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapConsumerConnectionsGetOutputAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputIntegration:
        return ConsumerConnectionsGetOutputIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputConsumerOrganizationMember:
        return ConsumerConnectionsGetOutputConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputConsumerConsumer:
        return ConsumerConnectionsGetOutputConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputConsumer:
        return ConsumerConnectionsGetOutputConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConsumerConnectionsGetOutputConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConsumerConnectionsGetOutputConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutputConsumerProfile:
        return ConsumerConnectionsGetOutputConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsGetOutput:
        return ConsumerConnectionsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConsumerConnectionsGetOutputAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapConsumerConnectionsGetOutputIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapConsumerConnectionsGetOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapConsumerConnectionsGetOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

