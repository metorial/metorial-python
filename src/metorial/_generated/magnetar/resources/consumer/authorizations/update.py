from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerAuthorizationsUpdateOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class ConsumerAuthorizationsUpdateOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsUpdateOutputAccessAccountsAccount:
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
    profile: Optional[ConsumerAuthorizationsUpdateOutputAccessAccountsAccountProfile] = None
    service_account: Optional[ConsumerAuthorizationsUpdateOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ConsumerAuthorizationsUpdateOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputAccessServers:
    object: str
    id: str
    server: ConsumerAuthorizationsUpdateOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsUpdateOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ConsumerAuthorizationsUpdateOutputAccess:
    object: str
    is_editable: bool
    accounts: List[ConsumerAuthorizationsUpdateOutputAccessAccounts]
    servers: List[ConsumerAuthorizationsUpdateOutputAccessServers]
    skills: ConsumerAuthorizationsUpdateOutputAccessSkills
@dataclass
class ConsumerAuthorizationsUpdateOutputAgentClient:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsUpdateOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ConsumerAuthorizationsUpdateOutputApp] = None
    device: Optional[ConsumerAuthorizationsUpdateOutputDevice] = None
    token: Optional[ConsumerAuthorizationsUpdateOutputToken] = None
    server: Optional[ConsumerAuthorizationsUpdateOutputServer] = None
    access: Optional[ConsumerAuthorizationsUpdateOutputAccess] = None
    agent_client: Optional[ConsumerAuthorizationsUpdateOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapConsumerAuthorizationsUpdateOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputApp:
        return ConsumerAuthorizationsUpdateOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputDevice:
        return ConsumerAuthorizationsUpdateOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputToken:
        return ConsumerAuthorizationsUpdateOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputServer:
        return ConsumerAuthorizationsUpdateOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccessAccountsAccountProfile:
        return ConsumerAuthorizationsUpdateOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccessAccountsAccountServiceAccount:
        return ConsumerAuthorizationsUpdateOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccessAccountsAccount:
        return ConsumerAuthorizationsUpdateOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerAuthorizationsUpdateOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerAuthorizationsUpdateOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccessAccounts:
        return ConsumerAuthorizationsUpdateOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapConsumerAuthorizationsUpdateOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccessServersServer:
        return ConsumerAuthorizationsUpdateOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccessServers:
        return ConsumerAuthorizationsUpdateOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapConsumerAuthorizationsUpdateOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccessSkills:
        return ConsumerAuthorizationsUpdateOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAccess:
        return ConsumerAuthorizationsUpdateOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapConsumerAuthorizationsUpdateOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapConsumerAuthorizationsUpdateOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapConsumerAuthorizationsUpdateOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutputAgentClient:
        return ConsumerAuthorizationsUpdateOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateOutput:
        return ConsumerAuthorizationsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapConsumerAuthorizationsUpdateOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapConsumerAuthorizationsUpdateOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapConsumerAuthorizationsUpdateOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapConsumerAuthorizationsUpdateOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapConsumerAuthorizationsUpdateOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapConsumerAuthorizationsUpdateOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerAuthorizationsUpdateBody:
    access_change_confirmation: Optional[str] = None


class mapConsumerAuthorizationsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsUpdateBody:
        return ConsumerAuthorizationsUpdateBody(
        access_change_confirmation=data.get('access_change_confirmation')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

