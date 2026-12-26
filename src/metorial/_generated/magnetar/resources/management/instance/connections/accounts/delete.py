from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectionsAccountsDeleteOutputProfile:
    uid: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ManagementInstanceConnectionsAccountsDeleteOutputServiceAccount:
    id: str
    name: str
@dataclass
class ManagementInstanceConnectionsAccountsDeleteOutputIntegrationInstance:
    id: str
    purpose: Optional[str] = None
    status: Optional[str] = None
@dataclass
class ManagementInstanceConnectionsAccountsDeleteOutputSources:
    id: str
    status: str
    integration_instance_id: str
    created_at: datetime
    superseded_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectionsAccountsDeleteOutput:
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
    sources: List[ManagementInstanceConnectionsAccountsDeleteOutputSources]
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ManagementInstanceConnectionsAccountsDeleteOutputProfile] = None
    service_account: Optional[ManagementInstanceConnectionsAccountsDeleteOutputServiceAccount] = None
    last_used_at: Optional[datetime] = None
    integration_instance: Optional[ManagementInstanceConnectionsAccountsDeleteOutputIntegrationInstance] = None


class mapManagementInstanceConnectionsAccountsDeleteOutputProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsAccountsDeleteOutputProfile:
        return ManagementInstanceConnectionsAccountsDeleteOutputProfile(
        uid=data.get('uid'),
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsAccountsDeleteOutputProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsAccountsDeleteOutputServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsAccountsDeleteOutputServiceAccount:
        return ManagementInstanceConnectionsAccountsDeleteOutputServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsAccountsDeleteOutputServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsAccountsDeleteOutputIntegrationInstance:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsAccountsDeleteOutputIntegrationInstance:
        return ManagementInstanceConnectionsAccountsDeleteOutputIntegrationInstance(
        id=data.get('id'),
        purpose=data.get('purpose'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsAccountsDeleteOutputIntegrationInstance, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsAccountsDeleteOutputSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsAccountsDeleteOutputSources:
        return ManagementInstanceConnectionsAccountsDeleteOutputSources(
        id=data.get('id'),
        status=data.get('status'),
        integration_instance_id=data.get('integration_instance_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        superseded_at=datetime.fromisoformat(data.get('superseded_at').replace('Z', '+00:00')) if data.get('superseded_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsAccountsDeleteOutputSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectionsAccountsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectionsAccountsDeleteOutput:
        return ManagementInstanceConnectionsAccountsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapManagementInstanceConnectionsAccountsDeleteOutputProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapManagementInstanceConnectionsAccountsDeleteOutputServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        integration_instance=mapManagementInstanceConnectionsAccountsDeleteOutputIntegrationInstance.from_dict(data.get('integration_instance')) if data.get('integration_instance') else None,
        sources=[mapManagementInstanceConnectionsAccountsDeleteOutputSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectionsAccountsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

