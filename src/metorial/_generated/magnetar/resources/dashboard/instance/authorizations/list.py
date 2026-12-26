from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAuthorizationsListOutputItemsApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsDevice:
    id: str
    name: str
    os: str
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsToken:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsServer:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccount:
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
    profile: Optional[DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile] = None
    service_account: Optional[DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccessServers:
    object: str
    id: str
    server: DashboardInstanceAuthorizationsListOutputItemsAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAccess:
    object: str
    is_editable: bool
    accounts: List[DashboardInstanceAuthorizationsListOutputItemsAccessAccounts]
    servers: List[DashboardInstanceAuthorizationsListOutputItemsAccessServers]
    skills: DashboardInstanceAuthorizationsListOutputItemsAccessSkills
@dataclass
class DashboardInstanceAuthorizationsListOutputItemsAgentClient:
    id: str
    name: str
@dataclass
class DashboardInstanceAuthorizationsListOutputItems:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[DashboardInstanceAuthorizationsListOutputItemsApp] = None
    device: Optional[DashboardInstanceAuthorizationsListOutputItemsDevice] = None
    token: Optional[DashboardInstanceAuthorizationsListOutputItemsToken] = None
    server: Optional[DashboardInstanceAuthorizationsListOutputItemsServer] = None
    access: Optional[DashboardInstanceAuthorizationsListOutputItemsAccess] = None
    agent_client: Optional[DashboardInstanceAuthorizationsListOutputItemsAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAuthorizationsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAuthorizationsListOutput:
    object: str
    items: List[DashboardInstanceAuthorizationsListOutputItems]
    pagination: DashboardInstanceAuthorizationsListOutputPagination


class mapDashboardInstanceAuthorizationsListOutputItemsApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsApp:
        return DashboardInstanceAuthorizationsListOutputItemsApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsDevice:
        return DashboardInstanceAuthorizationsListOutputItemsDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsToken:
        return DashboardInstanceAuthorizationsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsServer:
        return DashboardInstanceAuthorizationsListOutputItemsServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile:
        return DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
        return DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccount:
        return DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapDashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapDashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccessAccounts:
        return DashboardInstanceAuthorizationsListOutputItemsAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapDashboardInstanceAuthorizationsListOutputItemsAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccessServersServer:
        return DashboardInstanceAuthorizationsListOutputItemsAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccessServers:
        return DashboardInstanceAuthorizationsListOutputItemsAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapDashboardInstanceAuthorizationsListOutputItemsAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccessSkills:
        return DashboardInstanceAuthorizationsListOutputItemsAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAccess:
        return DashboardInstanceAuthorizationsListOutputItemsAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapDashboardInstanceAuthorizationsListOutputItemsAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapDashboardInstanceAuthorizationsListOutputItemsAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapDashboardInstanceAuthorizationsListOutputItemsAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItemsAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItemsAgentClient:
        return DashboardInstanceAuthorizationsListOutputItemsAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItemsAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputItems:
        return DashboardInstanceAuthorizationsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapDashboardInstanceAuthorizationsListOutputItemsApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapDashboardInstanceAuthorizationsListOutputItemsDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapDashboardInstanceAuthorizationsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapDashboardInstanceAuthorizationsListOutputItemsServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapDashboardInstanceAuthorizationsListOutputItemsAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapDashboardInstanceAuthorizationsListOutputItemsAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutputPagination:
        return DashboardInstanceAuthorizationsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAuthorizationsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListOutput:
        return DashboardInstanceAuthorizationsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAuthorizationsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAuthorizationsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAuthorizationsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAuthorizationsListQuery:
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


class mapDashboardInstanceAuthorizationsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAuthorizationsListQuery:
        return DashboardInstanceAuthorizationsListQuery(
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
    def to_dict(value: Union[DashboardInstanceAuthorizationsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

