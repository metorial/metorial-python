from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AuthorizationsListOutputItemsApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class AuthorizationsListOutputItemsDevice:
    id: str
    name: str
    os: str
@dataclass
class AuthorizationsListOutputItemsToken:
    id: str
    name: Optional[str] = None
@dataclass
class AuthorizationsListOutputItemsServer:
    id: str
    name: Optional[str] = None
@dataclass
class AuthorizationsListOutputItemsAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class AuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class AuthorizationsListOutputItemsAccessAccountsAccount:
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
    profile: Optional[AuthorizationsListOutputItemsAccessAccountsAccountProfile] = None
    service_account: Optional[AuthorizationsListOutputItemsAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class AuthorizationsListOutputItemsAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: AuthorizationsListOutputItemsAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class AuthorizationsListOutputItemsAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class AuthorizationsListOutputItemsAccessServers:
    object: str
    id: str
    server: AuthorizationsListOutputItemsAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class AuthorizationsListOutputItemsAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class AuthorizationsListOutputItemsAccess:
    object: str
    is_editable: bool
    accounts: List[AuthorizationsListOutputItemsAccessAccounts]
    servers: List[AuthorizationsListOutputItemsAccessServers]
    skills: AuthorizationsListOutputItemsAccessSkills
@dataclass
class AuthorizationsListOutputItemsAgentClient:
    id: str
    name: str
@dataclass
class AuthorizationsListOutputItems:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[AuthorizationsListOutputItemsApp] = None
    device: Optional[AuthorizationsListOutputItemsDevice] = None
    token: Optional[AuthorizationsListOutputItemsToken] = None
    server: Optional[AuthorizationsListOutputItemsServer] = None
    access: Optional[AuthorizationsListOutputItemsAccess] = None
    agent_client: Optional[AuthorizationsListOutputItemsAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
@dataclass
class AuthorizationsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AuthorizationsListOutput:
    object: str
    items: List[AuthorizationsListOutputItems]
    pagination: AuthorizationsListOutputPagination


class mapAuthorizationsListOutputItemsApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsApp:
        return AuthorizationsListOutputItemsApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsDevice:
        return AuthorizationsListOutputItemsDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsToken:
        return AuthorizationsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsServer:
        return AuthorizationsListOutputItemsServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccessAccountsAccountProfile:
        return AuthorizationsListOutputItemsAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
        return AuthorizationsListOutputItemsAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccessAccountsAccount:
        return AuthorizationsListOutputItemsAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapAuthorizationsListOutputItemsAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccessAccounts:
        return AuthorizationsListOutputItemsAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapAuthorizationsListOutputItemsAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccessServersServer:
        return AuthorizationsListOutputItemsAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccessServers:
        return AuthorizationsListOutputItemsAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapAuthorizationsListOutputItemsAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccessSkills:
        return AuthorizationsListOutputItemsAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAccess:
        return AuthorizationsListOutputItemsAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapAuthorizationsListOutputItemsAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapAuthorizationsListOutputItemsAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapAuthorizationsListOutputItemsAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItemsAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItemsAgentClient:
        return AuthorizationsListOutputItemsAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItemsAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputItems:
        return AuthorizationsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapAuthorizationsListOutputItemsApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapAuthorizationsListOutputItemsDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapAuthorizationsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapAuthorizationsListOutputItemsServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapAuthorizationsListOutputItemsAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapAuthorizationsListOutputItemsAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutputPagination:
        return AuthorizationsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAuthorizationsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListOutput:
        return AuthorizationsListOutput(
        object=data.get('object'),
        items=[mapAuthorizationsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAuthorizationsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AuthorizationsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    consumer_profile_id: Optional[Union[str, List[str]]] = None
    consumer_client_id: Optional[Union[str, List[str]]] = None
    device_id: Optional[Union[str, List[str]]] = None
    endpoint_id: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None
    consumer_id: Optional[Union[str, List[str]]] = None


class mapAuthorizationsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AuthorizationsListQuery:
        return AuthorizationsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_client_id=data.get('consumer_client_id'),
        device_id=data.get('device_id'),
        endpoint_id=data.get('endpoint_id'),
        status=data.get('status'),
        consumer_id=data.get('consumer_id')
        )

    @staticmethod
    def to_dict(value: Union[AuthorizationsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

