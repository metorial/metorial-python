from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsDevice:
    id: str
    name: str
    os: str
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsToken:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsServer:
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount:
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
    profile: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile] = None
    service_account: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServers:
    object: str
    id: str
    server: DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAccess:
    object: str
    is_editable: bool
    accounts: List[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccounts]
    servers: List[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServers]
    skills: DashboardInstanceConsumersAuthorizationsListOutputItemsAccessSkills
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItemsAgentClient:
    id: str
    name: str
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputItems:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsApp] = None
    device: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsDevice] = None
    token: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsToken] = None
    server: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsServer] = None
    access: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsAccess] = None
    agent_client: Optional[DashboardInstanceConsumersAuthorizationsListOutputItemsAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceConsumersAuthorizationsListOutput:
    object: str
    items: List[DashboardInstanceConsumersAuthorizationsListOutputItems]
    pagination: DashboardInstanceConsumersAuthorizationsListOutputPagination


class mapDashboardInstanceConsumersAuthorizationsListOutputItemsApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsApp:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsDevice:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsToken:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsServer:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccounts:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServersServer:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServers:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccessSkills:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAccess:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItemsAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItemsAgentClient:
        return DashboardInstanceConsumersAuthorizationsListOutputItemsAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItemsAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputItems:
        return DashboardInstanceConsumersAuthorizationsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapDashboardInstanceConsumersAuthorizationsListOutputItemsApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapDashboardInstanceConsumersAuthorizationsListOutputItemsDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapDashboardInstanceConsumersAuthorizationsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapDashboardInstanceConsumersAuthorizationsListOutputItemsServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapDashboardInstanceConsumersAuthorizationsListOutputItemsAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapDashboardInstanceConsumersAuthorizationsListOutputItemsAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutputPagination:
        return DashboardInstanceConsumersAuthorizationsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConsumersAuthorizationsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListOutput:
        return DashboardInstanceConsumersAuthorizationsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceConsumersAuthorizationsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceConsumersAuthorizationsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConsumersAuthorizationsListQuery:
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


class mapDashboardInstanceConsumersAuthorizationsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConsumersAuthorizationsListQuery:
        return DashboardInstanceConsumersAuthorizationsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_client_id=data.get('consumer_client_id'),
        device_id=data.get('device_id'),
        endpoint_id=data.get('endpoint_id'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConsumersAuthorizationsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

