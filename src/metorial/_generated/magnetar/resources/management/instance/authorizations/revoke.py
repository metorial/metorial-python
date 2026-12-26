from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAuthorizationsRevokeOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccount:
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
    label: Optional[str] = None
    custom_label: Optional[str] = None
    profile: Optional[ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile] = None
    service_account: Optional[ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccessServers:
    object: str
    id: str
    server: ManagementInstanceAuthorizationsRevokeOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAccess:
    object: str
    is_editable: bool
    accounts: List[ManagementInstanceAuthorizationsRevokeOutputAccessAccounts]
    servers: List[ManagementInstanceAuthorizationsRevokeOutputAccessServers]
    skills: ManagementInstanceAuthorizationsRevokeOutputAccessSkills
@dataclass
class ManagementInstanceAuthorizationsRevokeOutputAgentClient:
    id: str
    name: str
@dataclass
class ManagementInstanceAuthorizationsRevokeOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ManagementInstanceAuthorizationsRevokeOutputApp] = None
    device: Optional[ManagementInstanceAuthorizationsRevokeOutputDevice] = None
    token: Optional[ManagementInstanceAuthorizationsRevokeOutputToken] = None
    server: Optional[ManagementInstanceAuthorizationsRevokeOutputServer] = None
    access: Optional[ManagementInstanceAuthorizationsRevokeOutputAccess] = None
    agent_client: Optional[ManagementInstanceAuthorizationsRevokeOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapManagementInstanceAuthorizationsRevokeOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputApp:
        return ManagementInstanceAuthorizationsRevokeOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputDevice:
        return ManagementInstanceAuthorizationsRevokeOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputToken:
        return ManagementInstanceAuthorizationsRevokeOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputServer:
        return ManagementInstanceAuthorizationsRevokeOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile:
        return ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
        return ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccount:
        return ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccessAccounts:
        return ManagementInstanceAuthorizationsRevokeOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapManagementInstanceAuthorizationsRevokeOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccessServersServer:
        return ManagementInstanceAuthorizationsRevokeOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccessServers:
        return ManagementInstanceAuthorizationsRevokeOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapManagementInstanceAuthorizationsRevokeOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccessSkills:
        return ManagementInstanceAuthorizationsRevokeOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAccess:
        return ManagementInstanceAuthorizationsRevokeOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapManagementInstanceAuthorizationsRevokeOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapManagementInstanceAuthorizationsRevokeOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapManagementInstanceAuthorizationsRevokeOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutputAgentClient:
        return ManagementInstanceAuthorizationsRevokeOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsRevokeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsRevokeOutput:
        return ManagementInstanceAuthorizationsRevokeOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapManagementInstanceAuthorizationsRevokeOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapManagementInstanceAuthorizationsRevokeOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapManagementInstanceAuthorizationsRevokeOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapManagementInstanceAuthorizationsRevokeOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapManagementInstanceAuthorizationsRevokeOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapManagementInstanceAuthorizationsRevokeOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsRevokeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

