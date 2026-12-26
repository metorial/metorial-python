from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectionsGetOutputAccountsProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConnectionsGetOutputAccountsServiceAccount:
    id: str
    name: str
@dataclass
class ConnectionsGetOutputAccountsIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ConnectionsGetOutputAccountsSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ConnectionsGetOutputAccounts:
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
    sources: List[ConnectionsGetOutputAccountsSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConnectionsGetOutputAccountsProfile] = None
    service_account: Optional[ConnectionsGetOutputAccountsServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ConnectionsGetOutputAccountsIntegrationInstance] = None
@dataclass
class ConnectionsGetOutputIntegration:
    id: str
    name: str
@dataclass
class ConnectionsGetOutputConsumerOrganizationMember:
    id: str
@dataclass
class ConnectionsGetOutputConsumerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConnectionsGetOutputConsumer:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConnectionsGetOutputConsumerOrganizationMember] = None
    consumer: Optional[ConnectionsGetOutputConsumerConsumer] = None
@dataclass
class ConnectionsGetOutputConsumerProfile:
    id: str
    status: str
    deleted_at: Optional[datetime] = None
@dataclass
class ConnectionsGetOutput:
    object: str
    id: str
    status: str
    accounts: List[ConnectionsGetOutputAccounts]
    created_at: datetime
    updated_at: datetime
    integration_id: Optional[str] = None
    archived_at: Optional[datetime] = None
    integration: Optional[ConnectionsGetOutputIntegration] = None
    consumer: Optional[ConnectionsGetOutputConsumer] = None
    consumer_profile: Optional[ConnectionsGetOutputConsumerProfile] = None


class mapConnectionsGetOutputAccountsProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputAccountsProfile:
        return ConnectionsGetOutputAccountsProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputAccountsProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputAccountsServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputAccountsServiceAccount:
        return ConnectionsGetOutputAccountsServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputAccountsServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputAccountsIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputAccountsIntegrationInstance:
        return ConnectionsGetOutputAccountsIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputAccountsIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputAccountsSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputAccountsSources:
        return ConnectionsGetOutputAccountsSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputAccountsSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputAccounts:
        return ConnectionsGetOutputAccounts(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConnectionsGetOutputAccountsProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConnectionsGetOutputAccountsServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapConnectionsGetOutputAccountsIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapConnectionsGetOutputAccountsSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputIntegration:
        return ConnectionsGetOutputIntegration(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputConsumerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputConsumerOrganizationMember:
        return ConnectionsGetOutputConsumerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputConsumerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputConsumerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputConsumerConsumer:
        return ConnectionsGetOutputConsumerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputConsumerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputConsumer:
        return ConnectionsGetOutputConsumer(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConnectionsGetOutputConsumerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConnectionsGetOutputConsumerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutputConsumerProfile:
        return ConnectionsGetOutputConsumerProfile(
        id=data.get('id'),
        status=data.get('status'),
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsGetOutput:
        return ConnectionsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        integration_id=data.get('integration_id'),
        accounts=[mapConnectionsGetOutputAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        integration=mapConnectionsGetOutputIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        consumer=mapConnectionsGetOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=mapConnectionsGetOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

