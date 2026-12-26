from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AuthorizationsGetOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class AuthorizationsGetOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class AuthorizationsGetOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class AuthorizationsGetOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class AuthorizationsGetOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class AuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class AuthorizationsGetOutputAccessAccountsAccount:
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
    profile: Optional[AuthorizationsGetOutputAccessAccountsAccountProfile] = None
    service_account: Optional[AuthorizationsGetOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class AuthorizationsGetOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: AuthorizationsGetOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class AuthorizationsGetOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class AuthorizationsGetOutputAccessServers:
    object: str
    id: str
    server: AuthorizationsGetOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class AuthorizationsGetOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class AuthorizationsGetOutputAccess:
    object: str
    is_editable: bool
    accounts: List[AuthorizationsGetOutputAccessAccounts]
    servers: List[AuthorizationsGetOutputAccessServers]
    skills: AuthorizationsGetOutputAccessSkills
@dataclass
class AuthorizationsGetOutputAgentClient:
    id: str
    name: str
@dataclass
class AuthorizationsGetOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[AuthorizationsGetOutputApp] = None
    device: Optional[AuthorizationsGetOutputDevice] = None
    token: Optional[AuthorizationsGetOutputToken] = None
    server: Optional[AuthorizationsGetOutputServer] = None
    access: Optional[AuthorizationsGetOutputAccess] = None
    agent_client: Optional[AuthorizationsGetOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapAuthorizationsGetOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputApp:
        return AuthorizationsGetOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputDevice:
        return AuthorizationsGetOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputToken:
        return AuthorizationsGetOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputServer:
        return AuthorizationsGetOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccessAccountsAccountProfile:
        return AuthorizationsGetOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccessAccountsAccountServiceAccount:
        return AuthorizationsGetOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccessAccountsAccount:
        return AuthorizationsGetOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapAuthorizationsGetOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapAuthorizationsGetOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccessAccounts:
        return AuthorizationsGetOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapAuthorizationsGetOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccessServersServer:
        return AuthorizationsGetOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccessServers:
        return AuthorizationsGetOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapAuthorizationsGetOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccessSkills:
        return AuthorizationsGetOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAccess:
        return AuthorizationsGetOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapAuthorizationsGetOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapAuthorizationsGetOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapAuthorizationsGetOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutputAgentClient:
        return AuthorizationsGetOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsGetOutput:
        return AuthorizationsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapAuthorizationsGetOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapAuthorizationsGetOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapAuthorizationsGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapAuthorizationsGetOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapAuthorizationsGetOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapAuthorizationsGetOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

