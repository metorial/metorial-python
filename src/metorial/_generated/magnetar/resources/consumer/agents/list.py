from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerAgentsListOutputItemsAgent:
    object: str
    id: str
    type: str
    status: str
    name: str
    slug: str
    actor_id: str
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    last_connected_at: Optional[datetime] = None
    archived_at: Optional[datetime] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsDevice:
    id: str
    name: str
    os: str
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsToken:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsServer:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccount:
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
    profile: Optional[ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountProfile] = None
    service_account: Optional[ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccessServers:
    object: str
    id: str
    server: ConsumerAgentsListOutputItemsAuthorizationsAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAccess:
    object: str
    is_editable: bool
    accounts: List[ConsumerAgentsListOutputItemsAuthorizationsAccessAccounts]
    servers: List[ConsumerAgentsListOutputItemsAuthorizationsAccessServers]
    skills: ConsumerAgentsListOutputItemsAuthorizationsAccessSkills
@dataclass
class ConsumerAgentsListOutputItemsAuthorizationsAgentClient:
    id: str
    name: str
@dataclass
class ConsumerAgentsListOutputItemsAuthorizations:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ConsumerAgentsListOutputItemsAuthorizationsApp] = None
    device: Optional[ConsumerAgentsListOutputItemsAuthorizationsDevice] = None
    token: Optional[ConsumerAgentsListOutputItemsAuthorizationsToken] = None
    server: Optional[ConsumerAgentsListOutputItemsAuthorizationsServer] = None
    access: Optional[ConsumerAgentsListOutputItemsAuthorizationsAccess] = None
    agent_client: Optional[ConsumerAgentsListOutputItemsAuthorizationsAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersConnectionAccount:
    object: str
    id: str
    type: str
    status: str
    label: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers:
    object: str
    id: str
    type: str
    magic_mcp_server: Optional[ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer] = None
    connection_account: Optional[ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersConnectionAccount] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerOrganizationMember:
    id: str
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwner:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerOrganizationMember] = None
    consumer: Optional[ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerConsumer] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsAccess:
    type: str
    visibility: str
    source: Optional[str] = None
    owner: Optional[ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwner] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpoints:
    object: str
    id: str
    status: str
    slug: str
    url: str
    members: List[ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers]
    servers: List[Dict[str, Any]]
    metadata: Dict[str, Any]
    enable_skill_editing: bool
    enable_skill_resources: bool
    skill_selection: Dict[str, Any]
    access: ConsumerAgentsListOutputItemsMagicMcpEndpointsAccess
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItems:
    object: str
    agent: ConsumerAgentsListOutputItemsAgent
    authorizations: List[ConsumerAgentsListOutputItemsAuthorizations]
    magic_mcp_endpoints: List[ConsumerAgentsListOutputItemsMagicMcpEndpoints]
@dataclass
class ConsumerAgentsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerAgentsListOutput:
    object: str
    items: List[ConsumerAgentsListOutputItems]
    pagination: ConsumerAgentsListOutputPagination


class mapConsumerAgentsListOutputItemsAgent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAgent:
        return ConsumerAgentsListOutputItemsAgent(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        slug=data.get('slug'),
        metadata=data.get('metadata'),
        actor_id=data.get('actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        last_connected_at=datetime.fromisoformat(data.get('last_connected_at').replace('Z', '+00:00')) if data.get('last_connected_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAgent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsApp:
        return ConsumerAgentsListOutputItemsAuthorizationsApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsDevice:
        return ConsumerAgentsListOutputItemsAuthorizationsDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsToken:
        return ConsumerAgentsListOutputItemsAuthorizationsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsServer:
        return ConsumerAgentsListOutputItemsAuthorizationsServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountProfile:
        return ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountServiceAccount:
        return ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccount:
        return ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccessAccounts:
        return ConsumerAgentsListOutputItemsAuthorizationsAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapConsumerAgentsListOutputItemsAuthorizationsAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccessServersServer:
        return ConsumerAgentsListOutputItemsAuthorizationsAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccessServers:
        return ConsumerAgentsListOutputItemsAuthorizationsAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapConsumerAgentsListOutputItemsAuthorizationsAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccessSkills:
        return ConsumerAgentsListOutputItemsAuthorizationsAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAccess:
        return ConsumerAgentsListOutputItemsAuthorizationsAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapConsumerAgentsListOutputItemsAuthorizationsAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapConsumerAgentsListOutputItemsAuthorizationsAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapConsumerAgentsListOutputItemsAuthorizationsAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizationsAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizationsAgentClient:
        return ConsumerAgentsListOutputItemsAuthorizationsAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizationsAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsAuthorizations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsAuthorizations:
        return ConsumerAgentsListOutputItemsAuthorizations(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapConsumerAgentsListOutputItemsAuthorizationsApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapConsumerAgentsListOutputItemsAuthorizationsDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapConsumerAgentsListOutputItemsAuthorizationsToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapConsumerAgentsListOutputItemsAuthorizationsServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapConsumerAgentsListOutputItemsAuthorizationsAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapConsumerAgentsListOutputItemsAuthorizationsAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAuthorizations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembersConnectionAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersConnectionAccount:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersConnectionAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersConnectionAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        magic_mcp_server=mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer.from_dict(data.get('magic_mcp_server')) if data.get('magic_mcp_server') else None,
        connection_account=mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembersConnectionAccount.from_dict(data.get('connection_account')) if data.get('connection_account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerOrganizationMember:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerConsumer:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwner:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwner(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsAccess:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsAccess(
        source=data.get('source'),
        type=data.get('type'),
        visibility=data.get('visibility'),
        owner=mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccessOwner.from_dict(data.get('owner')) if data.get('owner') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpointsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItemsMagicMcpEndpoints:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpoints:
        return ConsumerAgentsListOutputItemsMagicMcpEndpoints(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        slug=data.get('slug'),
        url=data.get('url'),
        members=[mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembers.from_dict(item) for item in data.get('members', []) if item],
        servers=data.get('servers', []),
        name=data.get('name'),
        description=data.get('description'),
        metadata=data.get('metadata'),
        enable_skill_editing=data.get('enable_skill_editing'),
        enable_skill_resources=data.get('enable_skill_resources'),
        skill_selection=data.get('skill_selection'),
        access=mapConsumerAgentsListOutputItemsMagicMcpEndpointsAccess.from_dict(data.get('access')) if data.get('access') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsMagicMcpEndpoints, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItems:
        return ConsumerAgentsListOutputItems(
        object=data.get('object'),
        agent=mapConsumerAgentsListOutputItemsAgent.from_dict(data.get('agent')) if data.get('agent') else None,
        authorizations=[mapConsumerAgentsListOutputItemsAuthorizations.from_dict(item) for item in data.get('authorizations', []) if item],
        magic_mcp_endpoints=[mapConsumerAgentsListOutputItemsMagicMcpEndpoints.from_dict(item) for item in data.get('magic_mcp_endpoints', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputPagination:
        return ConsumerAgentsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutput:
        return ConsumerAgentsListOutput(
        object=data.get('object'),
        items=[mapConsumerAgentsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerAgentsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerAgentsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    search: Optional[str] = None
    sign_in_status: Optional[str] = None


class mapConsumerAgentsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListQuery:
        return ConsumerAgentsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        search=data.get('search'),
        sign_in_status=data.get('sign_in_status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

