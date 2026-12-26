from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAuthorizationsGetOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class DashboardInstanceAuthorizationsGetOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccessAccountsAccount:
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
    profile: Optional[DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountProfile] = None
    service_account: Optional[DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: DashboardInstanceAuthorizationsGetOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccessServers:
    object: str
    id: str
    server: DashboardInstanceAuthorizationsGetOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class DashboardInstanceAuthorizationsGetOutputAccess:
    object: str
    is_editable: bool
    accounts: List[DashboardInstanceAuthorizationsGetOutputAccessAccounts]
    servers: List[DashboardInstanceAuthorizationsGetOutputAccessServers]
    skills: DashboardInstanceAuthorizationsGetOutputAccessSkills
@dataclass
class DashboardInstanceAuthorizationsGetOutputAgentClient:
    id: str
    name: str
@dataclass
class DashboardInstanceAuthorizationsGetOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[DashboardInstanceAuthorizationsGetOutputApp] = None
    device: Optional[DashboardInstanceAuthorizationsGetOutputDevice] = None
    token: Optional[DashboardInstanceAuthorizationsGetOutputToken] = None
    server: Optional[DashboardInstanceAuthorizationsGetOutputServer] = None
    access: Optional[DashboardInstanceAuthorizationsGetOutputAccess] = None
    agent_client: Optional[DashboardInstanceAuthorizationsGetOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapDashboardInstanceAuthorizationsGetOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputApp:
        return DashboardInstanceAuthorizationsGetOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputDevice:
        return DashboardInstanceAuthorizationsGetOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputToken:
        return DashboardInstanceAuthorizationsGetOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputServer:
        return DashboardInstanceAuthorizationsGetOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountProfile:
        return DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
        return DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccessAccountsAccount:
        return DashboardInstanceAuthorizationsGetOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapDashboardInstanceAuthorizationsGetOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapDashboardInstanceAuthorizationsGetOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccessAccounts:
        return DashboardInstanceAuthorizationsGetOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapDashboardInstanceAuthorizationsGetOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccessServersServer:
        return DashboardInstanceAuthorizationsGetOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccessServers:
        return DashboardInstanceAuthorizationsGetOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapDashboardInstanceAuthorizationsGetOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccessSkills:
        return DashboardInstanceAuthorizationsGetOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAccess:
        return DashboardInstanceAuthorizationsGetOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapDashboardInstanceAuthorizationsGetOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapDashboardInstanceAuthorizationsGetOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapDashboardInstanceAuthorizationsGetOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutputAgentClient:
        return DashboardInstanceAuthorizationsGetOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsGetOutput:
        return DashboardInstanceAuthorizationsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapDashboardInstanceAuthorizationsGetOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapDashboardInstanceAuthorizationsGetOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapDashboardInstanceAuthorizationsGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapDashboardInstanceAuthorizationsGetOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapDashboardInstanceAuthorizationsGetOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapDashboardInstanceAuthorizationsGetOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

