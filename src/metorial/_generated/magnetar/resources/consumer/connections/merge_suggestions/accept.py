from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputAccounts:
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
    sources: List[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsProfile] = None
    service_account: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsIntegrationInstance] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputIntegration:
    id: str
    name: str
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerOrganizationMember:
    id: str
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerOrganizationMember] = None
    consumer: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerConsumer] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsAcceptOutput:
    object: str
    id: str
    status: str
    accounts: List[ConsumerConnectionsMergeSuggestionsAcceptOutputAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputIntegration] = None
    consumer: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumer] = None
    consumer_profile: Optional[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerProfile] = None


class mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsProfile:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsServiceAccount:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsIntegrationInstance:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsSources:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputAccounts:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapConsumerConnectionsMergeSuggestionsAcceptOutputAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputIntegration:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerOrganizationMember:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerConsumer:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputConsumer:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerProfile:
        return ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsAcceptOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsAcceptOutput:
        return ConsumerConnectionsMergeSuggestionsAcceptOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConsumerConnectionsMergeSuggestionsAcceptOutputAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapConsumerConnectionsMergeSuggestionsAcceptOutputIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapConsumerConnectionsMergeSuggestionsAcceptOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsAcceptOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

