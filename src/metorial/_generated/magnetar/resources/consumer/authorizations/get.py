from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerAuthorizationsGetOutputApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ConsumerAuthorizationsGetOutputDevice:
    id: str
    name: str
    os: str
@dataclass
class ConsumerAuthorizationsGetOutputToken:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsGetOutputServer:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAuthorizationsGetOutputAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsGetOutputAccessAccountsAccount:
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
    profile: Optional[ConsumerAuthorizationsGetOutputAccessAccountsAccountProfile] = None
    service_account: Optional[ConsumerAuthorizationsGetOutputAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerAuthorizationsGetOutputAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ConsumerAuthorizationsGetOutputAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsGetOutputAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAuthorizationsGetOutputAccessServers:
    object: str
    id: str
    server: ConsumerAuthorizationsGetOutputAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAuthorizationsGetOutputAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ConsumerAuthorizationsGetOutputAccess:
    object: str
    is_editable: bool
    accounts: List[ConsumerAuthorizationsGetOutputAccessAccounts]
    servers: List[ConsumerAuthorizationsGetOutputAccessServers]
    skills: ConsumerAuthorizationsGetOutputAccessSkills
@dataclass
class ConsumerAuthorizationsGetOutputAgentClient:
    id: str
    name: str
@dataclass
class ConsumerAuthorizationsGetOutput:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ConsumerAuthorizationsGetOutputApp] = None
    device: Optional[ConsumerAuthorizationsGetOutputDevice] = None
    token: Optional[ConsumerAuthorizationsGetOutputToken] = None
    server: Optional[ConsumerAuthorizationsGetOutputServer] = None
    access: Optional[ConsumerAuthorizationsGetOutputAccess] = None
    agent_client: Optional[ConsumerAuthorizationsGetOutputAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapConsumerAuthorizationsGetOutputApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputApp:
        return ConsumerAuthorizationsGetOutputApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputDevice:
        return ConsumerAuthorizationsGetOutputDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputToken:
        return ConsumerAuthorizationsGetOutputToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputServer:
        return ConsumerAuthorizationsGetOutputServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccessAccountsAccountProfile:
        return ConsumerAuthorizationsGetOutputAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccessAccountsAccountServiceAccount:
        return ConsumerAuthorizationsGetOutputAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccessAccountsAccount:
        return ConsumerAuthorizationsGetOutputAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerAuthorizationsGetOutputAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerAuthorizationsGetOutputAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccessAccounts:
        return ConsumerAuthorizationsGetOutputAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapConsumerAuthorizationsGetOutputAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccessServersServer:
        return ConsumerAuthorizationsGetOutputAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccessServers:
        return ConsumerAuthorizationsGetOutputAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapConsumerAuthorizationsGetOutputAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccessSkills:
        return ConsumerAuthorizationsGetOutputAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAccess:
        return ConsumerAuthorizationsGetOutputAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapConsumerAuthorizationsGetOutputAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapConsumerAuthorizationsGetOutputAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapConsumerAuthorizationsGetOutputAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutputAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutputAgentClient:
        return ConsumerAuthorizationsGetOutputAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutputAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAuthorizationsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAuthorizationsGetOutput:
        return ConsumerAuthorizationsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapConsumerAuthorizationsGetOutputApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapConsumerAuthorizationsGetOutputDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapConsumerAuthorizationsGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapConsumerAuthorizationsGetOutputServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapConsumerAuthorizationsGetOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapConsumerAuthorizationsGetOutputAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAuthorizationsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

