from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAuthorizationsListOutputItemsApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsDevice:
    id: str
    name: str
    os: str
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsToken:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsServer:
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccount:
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
    profile: Optional[ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile] = None
    service_account: Optional[ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccessServers:
    object: str
    id: str
    server: ManagementInstanceAuthorizationsListOutputItemsAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAccess:
    object: str
    is_editable: bool
    accounts: List[ManagementInstanceAuthorizationsListOutputItemsAccessAccounts]
    servers: List[ManagementInstanceAuthorizationsListOutputItemsAccessServers]
    skills: ManagementInstanceAuthorizationsListOutputItemsAccessSkills
@dataclass
class ManagementInstanceAuthorizationsListOutputItemsAgentClient:
    id: str
    name: str
@dataclass
class ManagementInstanceAuthorizationsListOutputItems:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ManagementInstanceAuthorizationsListOutputItemsApp] = None
    device: Optional[ManagementInstanceAuthorizationsListOutputItemsDevice] = None
    token: Optional[ManagementInstanceAuthorizationsListOutputItemsToken] = None
    server: Optional[ManagementInstanceAuthorizationsListOutputItemsServer] = None
    access: Optional[ManagementInstanceAuthorizationsListOutputItemsAccess] = None
    agent_client: Optional[ManagementInstanceAuthorizationsListOutputItemsAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAuthorizationsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAuthorizationsListOutput:
    object: str
    items: List[ManagementInstanceAuthorizationsListOutputItems]
    pagination: ManagementInstanceAuthorizationsListOutputPagination


class mapManagementInstanceAuthorizationsListOutputItemsApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsApp:
        return ManagementInstanceAuthorizationsListOutputItemsApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsDevice:
        return ManagementInstanceAuthorizationsListOutputItemsDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsToken:
        return ManagementInstanceAuthorizationsListOutputItemsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsServer:
        return ManagementInstanceAuthorizationsListOutputItemsServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile:
        return ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount:
        return ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccount:
        return ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccessAccounts:
        return ManagementInstanceAuthorizationsListOutputItemsAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapManagementInstanceAuthorizationsListOutputItemsAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccessServersServer:
        return ManagementInstanceAuthorizationsListOutputItemsAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccessServers:
        return ManagementInstanceAuthorizationsListOutputItemsAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapManagementInstanceAuthorizationsListOutputItemsAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccessSkills:
        return ManagementInstanceAuthorizationsListOutputItemsAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAccess:
        return ManagementInstanceAuthorizationsListOutputItemsAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapManagementInstanceAuthorizationsListOutputItemsAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapManagementInstanceAuthorizationsListOutputItemsAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapManagementInstanceAuthorizationsListOutputItemsAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItemsAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItemsAgentClient:
        return ManagementInstanceAuthorizationsListOutputItemsAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItemsAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputItems:
        return ManagementInstanceAuthorizationsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapManagementInstanceAuthorizationsListOutputItemsApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapManagementInstanceAuthorizationsListOutputItemsDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapManagementInstanceAuthorizationsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapManagementInstanceAuthorizationsListOutputItemsServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapManagementInstanceAuthorizationsListOutputItemsAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapManagementInstanceAuthorizationsListOutputItemsAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutputPagination:
        return ManagementInstanceAuthorizationsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAuthorizationsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListOutput:
        return ManagementInstanceAuthorizationsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAuthorizationsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAuthorizationsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAuthorizationsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAuthorizationsListQuery:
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


class mapManagementInstanceAuthorizationsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAuthorizationsListQuery:
        return ManagementInstanceAuthorizationsListQuery(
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
    def to_dict(value: Union[ManagementInstanceAuthorizationsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

