from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsDevice:
    id: str
    name: str
    os: str
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsToken:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsServer:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount:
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
    profile: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile] = None
    service_account: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServers:
    object: str
    id: str
    server: ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAccess:
    object: str
    is_editable: bool
    accounts: List[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccounts]
    servers: List[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServers]
    skills: ManagementInstanceConsumersAuthorizationsListOutputItemsAccessSkills
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItemsAgentClient:
    id: str
    name: str
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputItems:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsApp] = None
    device: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsDevice] = None
    token: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsToken] = None
    server: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsServer] = None
    access: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsAccess] = None
    agent_client: Optional[ManagementInstanceConsumersAuthorizationsListOutputItemsAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConsumersAuthorizationsListOutput:
    object: str
    items: List[ManagementInstanceConsumersAuthorizationsListOutputItems]
    pagination: ManagementInstanceConsumersAuthorizationsListOutputPagination


class mapManagementInstanceConsumersAuthorizationsListOutputItemsApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsApp:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsDevice:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsToken:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsServer:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccounts:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServersServer:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServers:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccessSkills:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAccess:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapManagementInstanceConsumersAuthorizationsListOutputItemsAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItemsAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItemsAgentClient:
        return ManagementInstanceConsumersAuthorizationsListOutputItemsAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItemsAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputItems:
        return ManagementInstanceConsumersAuthorizationsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapManagementInstanceConsumersAuthorizationsListOutputItemsApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapManagementInstanceConsumersAuthorizationsListOutputItemsDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapManagementInstanceConsumersAuthorizationsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapManagementInstanceConsumersAuthorizationsListOutputItemsServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapManagementInstanceConsumersAuthorizationsListOutputItemsAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapManagementInstanceConsumersAuthorizationsListOutputItemsAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutputPagination:
        return ManagementInstanceConsumersAuthorizationsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConsumersAuthorizationsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListOutput:
        return ManagementInstanceConsumersAuthorizationsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConsumersAuthorizationsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConsumersAuthorizationsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConsumersAuthorizationsListQuery:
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


class mapManagementInstanceConsumersAuthorizationsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumersAuthorizationsListQuery:
        return ManagementInstanceConsumersAuthorizationsListQuery(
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
    def to_dict(value: Union[ManagementInstanceConsumersAuthorizationsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

