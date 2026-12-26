from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectionsAccountsDeleteOutputProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConnectionsAccountsDeleteOutputServiceAccount:
    id: str
    name: str
@dataclass
class ConnectionsAccountsDeleteOutputIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ConnectionsAccountsDeleteOutputSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ConnectionsAccountsDeleteOutput:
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
    sources: List[ConnectionsAccountsDeleteOutputSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ConnectionsAccountsDeleteOutputProfile] = None
    service_account: Optional[ConnectionsAccountsDeleteOutputServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ConnectionsAccountsDeleteOutputIntegrationInstance] = None


class mapConnectionsAccountsDeleteOutputProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsAccountsDeleteOutputProfile:
        return ConnectionsAccountsDeleteOutputProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsAccountsDeleteOutputProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsAccountsDeleteOutputServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsAccountsDeleteOutputServiceAccount:
        return ConnectionsAccountsDeleteOutputServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsAccountsDeleteOutputServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsAccountsDeleteOutputIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsAccountsDeleteOutputIntegrationInstance:
        return ConnectionsAccountsDeleteOutputIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsAccountsDeleteOutputIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsAccountsDeleteOutputSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsAccountsDeleteOutputSources:
        return ConnectionsAccountsDeleteOutputSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsAccountsDeleteOutputSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectionsAccountsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectionsAccountsDeleteOutput:
        return ConnectionsAccountsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConnectionsAccountsDeleteOutputProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConnectionsAccountsDeleteOutputServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapConnectionsAccountsDeleteOutputIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapConnectionsAccountsDeleteOutputSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectionsAccountsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

