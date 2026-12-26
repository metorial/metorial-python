from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerAuthorizationsRevokeOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class ConsumerAuthorizationsRevokeOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsRevokeOutputAccessAccountsAccount:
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
    profile: Optional[ConsumerAuthorizationsRevokeOutputAccessAccountsAccountProfile] = None
    service_account: Optional[ConsumerAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ConsumerAuthorizationsRevokeOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputAccessServers:
    object: str
    id: str
    server: ConsumerAuthorizationsRevokeOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsRevokeOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ConsumerAuthorizationsRevokeOutputAccess:
    object: str
    is_editable: bool
    accounts: List[ConsumerAuthorizationsRevokeOutputAccessAccounts]
    servers: List[ConsumerAuthorizationsRevokeOutputAccessServers]
    skills: ConsumerAuthorizationsRevokeOutputAccessSkills
@dataclass
class ConsumerAuthorizationsRevokeOutputAgentClient:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsRevokeOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ConsumerAuthorizationsRevokeOutputApp] = None
    device: Optional[ConsumerAuthorizationsRevokeOutputDevice] = None
    token: Optional[ConsumerAuthorizationsRevokeOutputToken] = None
    server: Optional[ConsumerAuthorizationsRevokeOutputServer] = None
    access: Optional[ConsumerAuthorizationsRevokeOutputAccess] = None
    agent_client: Optional[ConsumerAuthorizationsRevokeOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapConsumerAuthorizationsRevokeOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputApp:
        return ConsumerAuthorizationsRevokeOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputDevice:
        return ConsumerAuthorizationsRevokeOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputToken:
        return ConsumerAuthorizationsRevokeOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputServer:
        return ConsumerAuthorizationsRevokeOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccessAccountsAccountProfile:
        return ConsumerAuthorizationsRevokeOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount:
        return ConsumerAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccessAccountsAccount:
        return ConsumerAuthorizationsRevokeOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerAuthorizationsRevokeOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerAuthorizationsRevokeOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccessAccounts:
        return ConsumerAuthorizationsRevokeOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapConsumerAuthorizationsRevokeOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccessServersServer:
        return ConsumerAuthorizationsRevokeOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccessServers:
        return ConsumerAuthorizationsRevokeOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapConsumerAuthorizationsRevokeOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccessSkills:
        return ConsumerAuthorizationsRevokeOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAccess:
        return ConsumerAuthorizationsRevokeOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapConsumerAuthorizationsRevokeOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapConsumerAuthorizationsRevokeOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapConsumerAuthorizationsRevokeOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutputAgentClient:
        return ConsumerAuthorizationsRevokeOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsRevokeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsRevokeOutput:
        return ConsumerAuthorizationsRevokeOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapConsumerAuthorizationsRevokeOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapConsumerAuthorizationsRevokeOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapConsumerAuthorizationsRevokeOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapConsumerAuthorizationsRevokeOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapConsumerAuthorizationsRevokeOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapConsumerAuthorizationsRevokeOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsRevokeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

