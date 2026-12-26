from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAuthorizationsRevokeOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccount:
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
    profile: Optional[DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile] = None
    service_account: Optional[DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccessServers:
    object: str
    id: str
    server: DashboardInstanceAuthorizationsRevokeOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAccess:
    object: str
    is_editable: bool
    accounts: List[DashboardInstanceAuthorizationsRevokeOutputAccessAccounts]
    servers: List[DashboardInstanceAuthorizationsRevokeOutputAccessServers]
    skills: DashboardInstanceAuthorizationsRevokeOutputAccessSkills
@dataclass
class DashboardInstanceAuthorizationsRevokeOutputAgentClient:
    id: str
    name: str
@dataclass
class DashboardInstanceAuthorizationsRevokeOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[DashboardInstanceAuthorizationsRevokeOutputApp] = None
    device: Optional[DashboardInstanceAuthorizationsRevokeOutputDevice] = None
    token: Optional[DashboardInstanceAuthorizationsRevokeOutputToken] = None
    server: Optional[DashboardInstanceAuthorizationsRevokeOutputServer] = None
    access: Optional[DashboardInstanceAuthorizationsRevokeOutputAccess] = None
    agent_client: Optional[DashboardInstanceAuthorizationsRevokeOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapDashboardInstanceAuthorizationsRevokeOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputApp:
        return DashboardInstanceAuthorizationsRevokeOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputDevice:
        return DashboardInstanceAuthorizationsRevokeOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputToken:
        return DashboardInstanceAuthorizationsRevokeOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputServer:
        return DashboardInstanceAuthorizationsRevokeOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile:
        return DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
        return DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccount:
        return DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapDashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapDashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccessAccounts:
        return DashboardInstanceAuthorizationsRevokeOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapDashboardInstanceAuthorizationsRevokeOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccessServersServer:
        return DashboardInstanceAuthorizationsRevokeOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccessServers:
        return DashboardInstanceAuthorizationsRevokeOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapDashboardInstanceAuthorizationsRevokeOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccessSkills:
        return DashboardInstanceAuthorizationsRevokeOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAccess:
        return DashboardInstanceAuthorizationsRevokeOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapDashboardInstanceAuthorizationsRevokeOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapDashboardInstanceAuthorizationsRevokeOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapDashboardInstanceAuthorizationsRevokeOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutputAgentClient:
        return DashboardInstanceAuthorizationsRevokeOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsRevokeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsRevokeOutput:
        return DashboardInstanceAuthorizationsRevokeOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapDashboardInstanceAuthorizationsRevokeOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapDashboardInstanceAuthorizationsRevokeOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapDashboardInstanceAuthorizationsRevokeOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapDashboardInstanceAuthorizationsRevokeOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapDashboardInstanceAuthorizationsRevokeOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapDashboardInstanceAuthorizationsRevokeOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsRevokeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

