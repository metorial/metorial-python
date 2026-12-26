from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayExportsListOutputItemsFilter:
    token_id: List[str]
    consumer_id: List[str]
    session_id: List[str]
    conversation_id: List[str]
    request_class: List[str]
    model: List[str]
    virtual_model_id: List[str]
    rule_id: List[str]
    provider: List[str]
    provider_connection_id: List[str]
    status: List[str]
    source: List[str]
    unattributed_background: Optional[bool] = None
@dataclass
class AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorMember:
    object: str
    id: str
    status: str
    role: str
@dataclass
class AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorTeams:
    id: str
    name: str
    slug: str
    assignment_id: str
    created_at: datetime
    updated_at: datetime
@dataclass
class AiGatewayExportsListOutputItemsFileCreatedByOrganizationActor:
    object: str
    id: str
    type: str
    organization_id: str
    name: str
    image_url: str
    teams: List[AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorTeams]
    created_at: datetime
    updated_at: datetime
    email: Optional[str] = None
    member: Optional[AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorMember] = None
@dataclass
class AiGatewayExportsListOutputItemsFileCreatedByConsumer:
    object: str
    id: str
    name: str
    email: str
    image_url: str
    created_at: datetime
    updated_at: datetime
    user_id: Optional[str] = None
@dataclass
class AiGatewayExportsListOutputItemsFileCreatedBy:
    type: str
    name: str
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_actor: Optional[AiGatewayExportsListOutputItemsFileCreatedByOrganizationActor] = None
    consumer: Optional[AiGatewayExportsListOutputItemsFileCreatedByConsumer] = None
    consumer_profile: Optional[Dict[str, Any]] = None
@dataclass
class AiGatewayExportsListOutputItemsFile:
    object: str
    id: str
    status: str
    file_name: str
    file_size: float
    file_type: str
    title: str
    purpose: str
    created_at: datetime
    updated_at: datetime
    created_by: Optional[AiGatewayExportsListOutputItemsFileCreatedBy] = None
@dataclass
class AiGatewayExportsListOutputItemsCreatedBy:
    type: str
    id: str
@dataclass
class AiGatewayExportsListOutputItems:
    object: str
    id: str
    status: str
    kind: str
    format: str
    from_: datetime
    to: datetime
    filter: AiGatewayExportsListOutputItemsFilter
    include_content: bool
    rows: float
    bytes: float
    truncated: bool
    created_by: AiGatewayExportsListOutputItemsCreatedBy
    created_at: datetime
    expires_at: datetime
    group_by: Optional[str] = None
    interval: Optional[str] = None
    error: Optional[str] = None
    file: Optional[AiGatewayExportsListOutputItemsFile] = None
    completed_at: Optional[datetime] = None
@dataclass
class AiGatewayExportsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayExportsListOutput:
    object: str
    items: List[AiGatewayExportsListOutputItems]
    pagination: AiGatewayExportsListOutputPagination


class mapAiGatewayExportsListOutputItemsFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsFilter:
        return AiGatewayExportsListOutputItemsFilter(
        token_id=data.get('token_id', []),
        consumer_id=data.get('consumer_id', []),
        session_id=data.get('session_id', []),
        conversation_id=data.get('conversation_id', []),
        request_class=data.get('request_class', []),
        unattributed_background=data.get('unattributed_background'),
        model=data.get('model', []),
        virtual_model_id=data.get('virtual_model_id', []),
        rule_id=data.get('rule_id', []),
        provider=data.get('provider', []),
        provider_connection_id=data.get('provider_connection_id', []),
        status=data.get('status', []),
        source=data.get('source', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItemsFileCreatedByOrganizationActorMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorMember:
        return AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorMember(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItemsFileCreatedByOrganizationActorTeams:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorTeams:
        return AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorTeams(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug'),
        assignment_id=data.get('assignment_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsFileCreatedByOrganizationActorTeams, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItemsFileCreatedByOrganizationActor:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsFileCreatedByOrganizationActor:
        return AiGatewayExportsListOutputItemsFileCreatedByOrganizationActor(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        organization_id=data.get('organization_id'),
        name=data.get('name'),
        email=data.get('email'),
        image_url=data.get('image_url'),
        member=mapAiGatewayExportsListOutputItemsFileCreatedByOrganizationActorMember.from_dict(data.get('member')) if data.get('member') else None,
        teams=[mapAiGatewayExportsListOutputItemsFileCreatedByOrganizationActorTeams.from_dict(item) for item in data.get('teams', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsFileCreatedByOrganizationActor, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItemsFileCreatedByConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsFileCreatedByConsumer:
        return AiGatewayExportsListOutputItemsFileCreatedByConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email'),
        image_url=data.get('image_url'),
        user_id=data.get('user_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsFileCreatedByConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItemsFileCreatedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsFileCreatedBy:
        return AiGatewayExportsListOutputItemsFileCreatedBy(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_actor=mapAiGatewayExportsListOutputItemsFileCreatedByOrganizationActor.from_dict(data.get('organization_actor')) if data.get('organization_actor') else None,
        consumer=mapAiGatewayExportsListOutputItemsFileCreatedByConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=data.get('consumer_profile')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsFileCreatedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItemsFile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsFile:
        return AiGatewayExportsListOutputItemsFile(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        file_name=data.get('file_name'),
        file_size=data.get('file_size'),
        file_type=data.get('file_type'),
        title=data.get('title'),
        purpose=data.get('purpose'),
        created_by=mapAiGatewayExportsListOutputItemsFileCreatedBy.from_dict(data.get('created_by')) if data.get('created_by') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsFile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItemsCreatedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItemsCreatedBy:
        return AiGatewayExportsListOutputItemsCreatedBy(
        type=data.get('type'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItemsCreatedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputItems:
        return AiGatewayExportsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        kind=data.get('kind'),
        format=data.get('format'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        filter=mapAiGatewayExportsListOutputItemsFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        group_by=data.get('group_by'),
        interval=data.get('interval'),
        include_content=data.get('include_content'),
        rows=data.get('rows'),
        bytes=data.get('bytes'),
        truncated=data.get('truncated'),
        error=data.get('error'),
        file=mapAiGatewayExportsListOutputItemsFile.from_dict(data.get('file')) if data.get('file') else None,
        created_by=mapAiGatewayExportsListOutputItemsCreatedBy.from_dict(data.get('created_by')) if data.get('created_by') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutputPagination:
        return AiGatewayExportsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListOutput:
        return AiGatewayExportsListOutput(
        object=data.get('object'),
        items=[mapAiGatewayExportsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayExportsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayExportsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None


class mapAiGatewayExportsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsListQuery:
        return AiGatewayExportsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

