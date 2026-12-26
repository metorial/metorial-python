from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerAuthorizationsUpdateAccessOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccount:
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
    profile: Optional[ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountProfile] = None
    service_account: Optional[ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccessServers:
    object: str
    id: str
    server: ConsumerAuthorizationsUpdateAccessOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAccess:
    object: str
    is_editable: bool
    accounts: List[ConsumerAuthorizationsUpdateAccessOutputAccessAccounts]
    servers: List[ConsumerAuthorizationsUpdateAccessOutputAccessServers]
    skills: ConsumerAuthorizationsUpdateAccessOutputAccessSkills
@dataclass
class ConsumerAuthorizationsUpdateAccessOutputAgentClient:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsUpdateAccessOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ConsumerAuthorizationsUpdateAccessOutputApp] = None
    device: Optional[ConsumerAuthorizationsUpdateAccessOutputDevice] = None
    token: Optional[ConsumerAuthorizationsUpdateAccessOutputToken] = None
    server: Optional[ConsumerAuthorizationsUpdateAccessOutputServer] = None
    access: Optional[ConsumerAuthorizationsUpdateAccessOutputAccess] = None
    agent_client: Optional[ConsumerAuthorizationsUpdateAccessOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapConsumerAuthorizationsUpdateAccessOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputApp:
        return ConsumerAuthorizationsUpdateAccessOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputDevice:
        return ConsumerAuthorizationsUpdateAccessOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputToken:
        return ConsumerAuthorizationsUpdateAccessOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputServer:
        return ConsumerAuthorizationsUpdateAccessOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountProfile:
        return ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountServiceAccount:
        return ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccount:
        return ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccessAccounts:
        return ConsumerAuthorizationsUpdateAccessOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapConsumerAuthorizationsUpdateAccessOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccessServersServer:
        return ConsumerAuthorizationsUpdateAccessOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccessServers:
        return ConsumerAuthorizationsUpdateAccessOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapConsumerAuthorizationsUpdateAccessOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccessSkills:
        return ConsumerAuthorizationsUpdateAccessOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAccess:
        return ConsumerAuthorizationsUpdateAccessOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapConsumerAuthorizationsUpdateAccessOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapConsumerAuthorizationsUpdateAccessOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapConsumerAuthorizationsUpdateAccessOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutputAgentClient:
        return ConsumerAuthorizationsUpdateAccessOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessOutput:
        return ConsumerAuthorizationsUpdateAccessOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapConsumerAuthorizationsUpdateAccessOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapConsumerAuthorizationsUpdateAccessOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapConsumerAuthorizationsUpdateAccessOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapConsumerAuthorizationsUpdateAccessOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapConsumerAuthorizationsUpdateAccessOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapConsumerAuthorizationsUpdateAccessOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerAuthorizationsUpdateAccessBodyAddAccounts:
    account_id: str
    connector_id: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessBodyAddServiceAccounts:
    integration_id: str
    service_account_id: str
    provider_id: Optional[str] = None
    connector_id: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessBodyAddServers:
    server_id: str
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessBodySkills:
    resources_enabled: Optional[bool] = None
    editing_enabled: Optional[bool] = None
    selection: Optional[Dict[str, Any]] = None
@dataclass
class ConsumerAuthorizationsUpdateAccessBody:
    add_accounts: Optional[List[ConsumerAuthorizationsUpdateAccessBodyAddAccounts]] = None
    add_service_accounts: Optional[List[ConsumerAuthorizationsUpdateAccessBodyAddServiceAccounts]] = None
    remove_account_ids: Optional[List[str]] = None
    remove_member_ids: Optional[List[str]] = None
    add_servers: Optional[List[ConsumerAuthorizationsUpdateAccessBodyAddServers]] = None
    remove_server_ids: Optional[List[str]] = None
    skills: Optional[ConsumerAuthorizationsUpdateAccessBodySkills] = None


class mapConsumerAuthorizationsUpdateAccessBodyAddAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessBodyAddAccounts:
        return ConsumerAuthorizationsUpdateAccessBodyAddAccounts(
        account_id=data.get('account_id'),
        connector_id=data.get('connector_id'),
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessBodyAddAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessBodyAddServiceAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessBodyAddServiceAccounts:
        return ConsumerAuthorizationsUpdateAccessBodyAddServiceAccounts(
        integration_id=data.get('integration_id'),
        service_account_id=data.get('service_account_id'),
        provider_id=data.get('provider_id'),
        connector_id=data.get('connector_id'),
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessBodyAddServiceAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessBodyAddServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessBodyAddServers:
        return ConsumerAuthorizationsUpdateAccessBodyAddServers(
        server_id=data.get('server_id'),
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessBodyAddServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessBodySkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessBodySkills:
        return ConsumerAuthorizationsUpdateAccessBodySkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessBodySkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateAccessBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateAccessBody:
        return ConsumerAuthorizationsUpdateAccessBody(
        add_accounts=[mapConsumerAuthorizationsUpdateAccessBodyAddAccounts.from_dict(item) for item in data.get('add_accounts', []) if item],
        add_service_accounts=[mapConsumerAuthorizationsUpdateAccessBodyAddServiceAccounts.from_dict(item) for item in data.get('add_service_accounts', []) if item],
        remove_account_ids=data.get('remove_account_ids', []),
        remove_member_ids=data.get('remove_member_ids', []),
        add_servers=[mapConsumerAuthorizationsUpdateAccessBodyAddServers.from_dict(item) for item in data.get('add_servers', []) if item],
        remove_server_ids=data.get('remove_server_ids', []),
        skills=mapConsumerAuthorizationsUpdateAccessBodySkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateAccessBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

