from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputAccounts:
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
    sources: List[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsProfile] = None
    service_account: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsIntegrationInstance] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputIntegration:
    id: str
    name: str
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputConsumerOrganizationMember:
    id: str
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputConsumerOrganizationMember] = None
    consumer: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputConsumerConsumer] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutputConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class ConsumerConnectionsMergeSuggestionsDismissOutput:
    object: str
    id: str
    status: str
    accounts: List[ConsumerConnectionsMergeSuggestionsDismissOutputAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputIntegration] = None
    consumer: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputConsumer] = None
    consumer_profile: Optional[ConsumerConnectionsMergeSuggestionsDismissOutputConsumerProfile] = None


class mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputAccountsProfile:
        return ConsumerConnectionsMergeSuggestionsDismissOutputAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputAccountsServiceAccount:
        return ConsumerConnectionsMergeSuggestionsDismissOutputAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputAccountsIntegrationInstance:
        return ConsumerConnectionsMergeSuggestionsDismissOutputAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputAccountsSources:
        return ConsumerConnectionsMergeSuggestionsDismissOutputAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputAccounts:
        return ConsumerConnectionsMergeSuggestionsDismissOutputAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapConsumerConnectionsMergeSuggestionsDismissOutputAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputIntegration:
        return ConsumerConnectionsMergeSuggestionsDismissOutputIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputConsumerOrganizationMember:
        return ConsumerConnectionsMergeSuggestionsDismissOutputConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputConsumerConsumer:
        return ConsumerConnectionsMergeSuggestionsDismissOutputConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputConsumer:
        return ConsumerConnectionsMergeSuggestionsDismissOutputConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConsumerConnectionsMergeSuggestionsDismissOutputConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConsumerConnectionsMergeSuggestionsDismissOutputConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutputConsumerProfile:
        return ConsumerConnectionsMergeSuggestionsDismissOutputConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsMergeSuggestionsDismissOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsMergeSuggestionsDismissOutput:
        return ConsumerConnectionsMergeSuggestionsDismissOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConsumerConnectionsMergeSuggestionsDismissOutputAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapConsumerConnectionsMergeSuggestionsDismissOutputIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapConsumerConnectionsMergeSuggestionsDismissOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapConsumerConnectionsMergeSuggestionsDismissOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsMergeSuggestionsDismissOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

