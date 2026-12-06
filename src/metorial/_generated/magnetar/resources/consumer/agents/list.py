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
    archived_at: Optional[datetime] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers:
    object: str
    id: str
    type: str
    magic_mcp_server: ConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer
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
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListOutputItemsAgent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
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

class mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers:
        return ConsumerAgentsListOutputItemsMagicMcpEndpointsMembers(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        magic_mcp_server=mapConsumerAgentsListOutputItemsMagicMcpEndpointsMembersMagicMcpServer.from_dict(data.get('magic_mcp_server')) if data.get('magic_mcp_server') else None,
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


class mapConsumerAgentsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerAgentsListQuery:
        return ConsumerAgentsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        search=data.get('search')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerAgentsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

