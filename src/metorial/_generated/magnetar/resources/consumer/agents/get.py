from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerAgentsGetOutputAgent:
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
class ConsumerAgentsGetOutputAuthorizationsApp:
    id: str
    name: str
    logo_url: Optional[str] = None
    client_uri: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsDevice:
    id: str
    name: str
    os: str
@dataclass
class ConsumerAgentsGetOutputAuthorizationsToken:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsServer:
    id: str
    name: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountProfile:
    email: Optional[str] = None
    name: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountServiceAccount:
    id: str
    name: str
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccount:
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
    profile: Optional[ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountProfile] = None
    service_account: Optional[ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountServiceAccount] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccessAccounts:
    object: str
    id: str
    connection_id: str
    account: ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccount
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccessServersServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccessServers:
    object: str
    id: str
    server: ConsumerAgentsGetOutputAuthorizationsAccessServersServer
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccessSkills:
    resources_enabled: bool
    editing_enabled: bool
    selection: Dict[str, Any]
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAccess:
    object: str
    is_editable: bool
    accounts: List[ConsumerAgentsGetOutputAuthorizationsAccessAccounts]
    servers: List[ConsumerAgentsGetOutputAuthorizationsAccessServers]
    skills: ConsumerAgentsGetOutputAuthorizationsAccessSkills
@dataclass
class ConsumerAgentsGetOutputAuthorizationsAgentClient:
    id: str
    name: str
@dataclass
class ConsumerAgentsGetOutputAuthorizations:
    object: str
    id: str
    kind: str
    status: str
    consumer_profile_id: str
    authorized_at: datetime
    created_at: datetime
    updated_at: datetime
    app: Optional[ConsumerAgentsGetOutputAuthorizationsApp] = None
    device: Optional[ConsumerAgentsGetOutputAuthorizationsDevice] = None
    token: Optional[ConsumerAgentsGetOutputAuthorizationsToken] = None
    server: Optional[ConsumerAgentsGetOutputAuthorizationsServer] = None
    access: Optional[ConsumerAgentsGetOutputAuthorizationsAccess] = None
    agent_client: Optional[ConsumerAgentsGetOutputAuthorizationsAgentClient] = None
    redirect_host: Optional[str] = None
    last_refreshed_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpointsMembersMagicMcpServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpointsMembersConnectionAccount:
    object: str
    id: str
    type: str
    status: str
    label: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpointsMembers:
    object: str
    id: str
    type: str
    magic_mcp_server: Optional[ConsumerAgentsGetOutputMagicMcpEndpointsMembersMagicMcpServer] = None
    connection_account: Optional[ConsumerAgentsGetOutputMagicMcpEndpointsMembersConnectionAccount] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerOrganizationMember:
    id: str
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwner:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerOrganizationMember] = None
    consumer: Optional[ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerConsumer] = None
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpointsAccess:
    type: str
    visibility: str
    source: Optional[str] = None
    owner: Optional[ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwner] = None
@dataclass
class ConsumerAgentsGetOutputMagicMcpEndpoints:
    object: str
    id: str
    status: str
    slug: str
    url: str
    members: List[ConsumerAgentsGetOutputMagicMcpEndpointsMembers]
    servers: List[Dict[str, Any]]
    metadata: Dict[str, Any]
    enable_skill_editing: bool
    enable_skill_resources: bool
    skill_selection: Dict[str, Any]
    access: ConsumerAgentsGetOutputMagicMcpEndpointsAccess
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAgentsGetOutput:
    object: str
    agent: ConsumerAgentsGetOutputAgent
    authorizations: List[ConsumerAgentsGetOutputAuthorizations]
    magic_mcp_endpoints: List[ConsumerAgentsGetOutputMagicMcpEndpoints]


class mapConsumerAgentsGetOutputAgent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAgent:
        return ConsumerAgentsGetOutputAgent(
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
    def to_dict(value: Union[ConsumerAgentsGetOutputAgent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsApp:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsApp:
        return ConsumerAgentsGetOutputAuthorizationsApp(
        id=data.get('id'),
        name=data.get('name'),
        logo_url=data.get('logo_url'),
        client_uri=data.get('client_uri')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsApp, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsDevice:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsDevice:
        return ConsumerAgentsGetOutputAuthorizationsDevice(
        id=data.get('id'),
        name=data.get('name'),
        os=data.get('os')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsDevice, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsToken:
        return ConsumerAgentsGetOutputAuthorizationsToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsServer:
        return ConsumerAgentsGetOutputAuthorizationsServer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountProfile:
        return ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountProfile(
        email=data.get('email'),
        name=data.get('name'),
        image_url=data.get('image_url')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountServiceAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountServiceAccount:
        return ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountServiceAccount(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountServiceAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccessAccountsAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccount:
        return ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label'),
        custom_label=data.get('custom_label'),
        profile=mapConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountProfile.from_dict(data.get('profile')) if data.get('profile') else None,
        is_profile_pending=data.get('is_profile_pending'),
        is_identified=data.get('is_identified'),
        needs_scope_upgrade=data.get('needs_scope_upgrade'),
        service_account=mapConsumerAgentsGetOutputAuthorizationsAccessAccountsAccountServiceAccount.from_dict(data.get('service_account')) if data.get('service_account') else None,
        provider_id=data.get('provider_id'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccessAccountsAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccessAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccessAccounts:
        return ConsumerAgentsGetOutputAuthorizationsAccessAccounts(
        object=data.get('object'),
        id=data.get('id'),
        connection_id=data.get('connection_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account=mapConsumerAgentsGetOutputAuthorizationsAccessAccountsAccount.from_dict(data.get('account')) if data.get('account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccessAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccessServersServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccessServersServer:
        return ConsumerAgentsGetOutputAuthorizationsAccessServersServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccessServersServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccessServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccessServers:
        return ConsumerAgentsGetOutputAuthorizationsAccessServers(
        object=data.get('object'),
        id=data.get('id'),
        server=mapConsumerAgentsGetOutputAuthorizationsAccessServersServer.from_dict(data.get('server')) if data.get('server') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccessServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccessSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccessSkills:
        return ConsumerAgentsGetOutputAuthorizationsAccessSkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccessSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAccess:
        return ConsumerAgentsGetOutputAuthorizationsAccess(
        object=data.get('object'),
        is_editable=data.get('is_editable'),
        accounts=[mapConsumerAgentsGetOutputAuthorizationsAccessAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        servers=[mapConsumerAgentsGetOutputAuthorizationsAccessServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapConsumerAgentsGetOutputAuthorizationsAccessSkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizationsAgentClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizationsAgentClient:
        return ConsumerAgentsGetOutputAuthorizationsAgentClient(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizationsAgentClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputAuthorizations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputAuthorizations:
        return ConsumerAgentsGetOutputAuthorizations(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        status=data.get('status'),
        consumer_profile_id=data.get('consumer_profile_id'),
        app=mapConsumerAgentsGetOutputAuthorizationsApp.from_dict(data.get('app')) if data.get('app') else None,
        device=mapConsumerAgentsGetOutputAuthorizationsDevice.from_dict(data.get('device')) if data.get('device') else None,
        token=mapConsumerAgentsGetOutputAuthorizationsToken.from_dict(data.get('token')) if data.get('token') else None,
        server=mapConsumerAgentsGetOutputAuthorizationsServer.from_dict(data.get('server')) if data.get('server') else None,
        access=mapConsumerAgentsGetOutputAuthorizationsAccess.from_dict(data.get('access')) if data.get('access') else None,
        agent_client=mapConsumerAgentsGetOutputAuthorizationsAgentClient.from_dict(data.get('agent_client')) if data.get('agent_client') else None,
        redirect_host=data.get('redirect_host'),
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        last_refreshed_at=datetime.fromisoformat(data.get('last_refreshed_at').replace('Z', '+00:00')) if data.get('last_refreshed_at') else None,
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputAuthorizations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpointsMembersMagicMcpServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpointsMembersMagicMcpServer:
        return ConsumerAgentsGetOutputMagicMcpEndpointsMembersMagicMcpServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpointsMembersMagicMcpServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpointsMembersConnectionAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpointsMembersConnectionAccount:
        return ConsumerAgentsGetOutputMagicMcpEndpointsMembersConnectionAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpointsMembersConnectionAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpointsMembers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpointsMembers:
        return ConsumerAgentsGetOutputMagicMcpEndpointsMembers(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        magic_mcp_server=mapConsumerAgentsGetOutputMagicMcpEndpointsMembersMagicMcpServer.from_dict(data.get('magic_mcp_server')) if data.get('magic_mcp_server') else None,
        connection_account=mapConsumerAgentsGetOutputMagicMcpEndpointsMembersConnectionAccount.from_dict(data.get('connection_account')) if data.get('connection_account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpointsMembers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerOrganizationMember:
        return ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerConsumer:
        return ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpointsAccessOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwner:
        return ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwner(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapConsumerAgentsGetOutputMagicMcpEndpointsAccessOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpointsAccessOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpointsAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpointsAccess:
        return ConsumerAgentsGetOutputMagicMcpEndpointsAccess(
        source=data.get('source'),
        type=data.get('type'),
        visibility=data.get('visibility'),
        owner=mapConsumerAgentsGetOutputMagicMcpEndpointsAccessOwner.from_dict(data.get('owner')) if data.get('owner') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpointsAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutputMagicMcpEndpoints:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutputMagicMcpEndpoints:
        return ConsumerAgentsGetOutputMagicMcpEndpoints(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        slug=data.get('slug'),
        url=data.get('url'),
        members=[mapConsumerAgentsGetOutputMagicMcpEndpointsMembers.from_dict(item) for item in data.get('members', []) if item],
        servers=data.get('servers', []),
        name=data.get('name'),
        description=data.get('description'),
        metadata=data.get('metadata'),
        enable_skill_editing=data.get('enable_skill_editing'),
        enable_skill_resources=data.get('enable_skill_resources'),
        skill_selection=data.get('skill_selection'),
        access=mapConsumerAgentsGetOutputMagicMcpEndpointsAccess.from_dict(data.get('access')) if data.get('access') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutputMagicMcpEndpoints, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerAgentsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsGetOutput:
        return ConsumerAgentsGetOutput(
        object=data.get('object'),
        agent=mapConsumerAgentsGetOutputAgent.from_dict(data.get('agent')) if data.get('agent') else None,
        authorizations=[mapConsumerAgentsGetOutputAuthorizations.from_dict(item) for item in data.get('authorizations', []) if item],
        magic_mcp_endpoints=[mapConsumerAgentsGetOutputMagicMcpEndpoints.from_dict(item) for item in data.get('magic_mcp_endpoints', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

