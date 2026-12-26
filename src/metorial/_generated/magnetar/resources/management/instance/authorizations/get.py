from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAuthorizationsGetOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class ManagementInstanceAuthorizationsGetOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccessAccountsAccount:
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
    profile: Optional[ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountProfile] = None
    service_account: Optional[ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ManagementInstanceAuthorizationsGetOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccessServers:
    object: str
    id: str
    server: ManagementInstanceAuthorizationsGetOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ManagementInstanceAuthorizationsGetOutputAccess:
    object: str
    is_editable: bool
    accounts: List[ManagementInstanceAuthorizationsGetOutputAccessAccounts]
    servers: List[ManagementInstanceAuthorizationsGetOutputAccessServers]
    skills: ManagementInstanceAuthorizationsGetOutputAccessSkills
@dataclass
class ManagementInstanceAuthorizationsGetOutputAgentClient:
    id: str
    name: str
@dataclass
class ManagementInstanceAuthorizationsGetOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ManagementInstanceAuthorizationsGetOutputApp] = None
    device: Optional[ManagementInstanceAuthorizationsGetOutputDevice] = None
    token: Optional[ManagementInstanceAuthorizationsGetOutputToken] = None
    server: Optional[ManagementInstanceAuthorizationsGetOutputServer] = None
    access: Optional[ManagementInstanceAuthorizationsGetOutputAccess] = None
    agent_client: Optional[ManagementInstanceAuthorizationsGetOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapManagementInstanceAuthorizationsGetOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputApp:
        return ManagementInstanceAuthorizationsGetOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputDevice:
        return ManagementInstanceAuthorizationsGetOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputToken:
        return ManagementInstanceAuthorizationsGetOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputServer:
        return ManagementInstanceAuthorizationsGetOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountProfile:
        return ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
        return ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccessAccountsAccount:
        return ManagementInstanceAuthorizationsGetOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapManagementInstanceAuthorizationsGetOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapManagementInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccessAccounts:
        return ManagementInstanceAuthorizationsGetOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapManagementInstanceAuthorizationsGetOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccessServersServer:
        return ManagementInstanceAuthorizationsGetOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccessServers:
        return ManagementInstanceAuthorizationsGetOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapManagementInstanceAuthorizationsGetOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccessSkills:
        return ManagementInstanceAuthorizationsGetOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAccess:
        return ManagementInstanceAuthorizationsGetOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapManagementInstanceAuthorizationsGetOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapManagementInstanceAuthorizationsGetOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapManagementInstanceAuthorizationsGetOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutputAgentClient:
        return ManagementInstanceAuthorizationsGetOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsGetOutput:
        return ManagementInstanceAuthorizationsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapManagementInstanceAuthorizationsGetOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapManagementInstanceAuthorizationsGetOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapManagementInstanceAuthorizationsGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapManagementInstanceAuthorizationsGetOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapManagementInstanceAuthorizationsGetOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapManagementInstanceAuthorizationsGetOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

