from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersMagicMcpServer:
    object: str
    id: str
    status: str
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersConnectionAccount:
    object: str
    id: str
    type: str
    status: str
    label: Optional[str] = None
@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembers:
    object: str
    id: str
    type: str
    magic_mcp_server: Optional[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersMagicMcpServer] = None
    connection_account: Optional[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersConnectionAccount] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerOrganizationMember:
    id: str
@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerConsumer:
    id: str
    profile_id: str
    portal_id: Optional[str] = None
@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwner:
    type: str
    name: Optional[str] = None
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_member: Optional[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerOrganizationMember] = None
    consumer: Optional[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerConsumer] = None
@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccess:
    type: str
    visibility: str
    source: Optional[str] = None
    owner: Optional[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwner] = None
@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersOutput:
    object: str
    id: str
    status: str
    slug: str
    url: str
    members: List[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembers]
    servers: List[Dict[str, Any]]
    metadata: Dict[str, Any]
    enable_skill_editing: bool
    enable_skill_resources: bool
    skill_selection: Dict[str, Any]
    access: DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccess
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersMagicMcpServer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersMagicMcpServer:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersMagicMcpServer(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersMagicMcpServer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersConnectionAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersConnectionAccount:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersConnectionAccount(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        label=data.get('label')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersConnectionAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembers:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembers(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        magic_mcp_server=mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersMagicMcpServer.from_dict(data.get('magic_mcp_server')) if data.get('magic_mcp_server') else None,
        connection_account=mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembersConnectionAccount.from_dict(data.get('connection_account')) if data.get('connection_account') else None,
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerOrganizationMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerOrganizationMember:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerOrganizationMember(
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerOrganizationMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerConsumer:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerConsumer(
        id=data.get('id'),
        profile_id=data.get('profile_id'),
        portal_id=data.get('portal_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwner:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwner(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_member=mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerOrganizationMember.from_dict(data.get('organization_member')) if data.get('organization_member') else None,
        consumer=mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccess:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccess(
        source=data.get('source'),
        type=data.get('type'),
        visibility=data.get('visibility'),
        owner=mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccessOwner.from_dict(data.get('owner')) if data.get('owner') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersOutput:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        slug=data.get('slug'),
        url=data.get('url'),
        members=[mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputMembers.from_dict(item) for item in data.get('members', []) if item],
        servers=data.get('servers', []),
        name=data.get('name'),
        description=data.get('description'),
        metadata=data.get('metadata'),
        enable_skill_editing=data.get('enable_skill_editing'),
        enable_skill_resources=data.get('enable_skill_resources'),
        skill_selection=data.get('skill_selection'),
        access=mapDashboardInstanceMagicMcpEndpointsRemoveMembersOutputAccess.from_dict(data.get('access')) if data.get('access') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceMagicMcpEndpointsRemoveMembersBody:
    member_ids: List[str]


class mapDashboardInstanceMagicMcpEndpointsRemoveMembersBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceMagicMcpEndpointsRemoveMembersBody:
        return DashboardInstanceMagicMcpEndpointsRemoveMembersBody(
        member_ids=data.get('member_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceMagicMcpEndpointsRemoveMembersBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

