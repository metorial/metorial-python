from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayExportsGetOutputFilter:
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
class AiGatewayExportsGetOutputFileCreatedByOrganizationActorMember:
    object: str
    id: str
    status: str
    role: str
@dataclass
class AiGatewayExportsGetOutputFileCreatedByOrganizationActorTeams:
    id: str
    name: str
    slug: str
    assignment_id: str
    created_at: datetime
    updated_at: datetime
@dataclass
class AiGatewayExportsGetOutputFileCreatedByOrganizationActor:
    object: str
    id: str
    type: str
    organization_id: str
    name: str
    image_url: str
    teams: List[AiGatewayExportsGetOutputFileCreatedByOrganizationActorTeams]
    created_at: datetime
    updated_at: datetime
    email: Optional[str] = None
    member: Optional[AiGatewayExportsGetOutputFileCreatedByOrganizationActorMember] = None
@dataclass
class AiGatewayExportsGetOutputFileCreatedByConsumer:
    object: str
    id: str
    name: str
    email: str
    image_url: str
    created_at: datetime
    updated_at: datetime
    user_id: Optional[str] = None
@dataclass
class AiGatewayExportsGetOutputFileCreatedBy:
    type: str
    name: str
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_actor: Optional[AiGatewayExportsGetOutputFileCreatedByOrganizationActor] = None
    consumer: Optional[AiGatewayExportsGetOutputFileCreatedByConsumer] = None
    consumer_profile: Optional[Dict[str, Any]] = None
@dataclass
class AiGatewayExportsGetOutputFile:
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
    created_by: Optional[AiGatewayExportsGetOutputFileCreatedBy] = None
@dataclass
class AiGatewayExportsGetOutputCreatedBy:
    type: str
    id: str
@dataclass
class AiGatewayExportsGetOutput:
    object: str
    id: str
    status: str
    kind: str
    format: str
    from_: datetime
    to: datetime
    filter: AiGatewayExportsGetOutputFilter
    include_content: bool
    rows: float
    bytes: float
    truncated: bool
    created_by: AiGatewayExportsGetOutputCreatedBy
    created_at: datetime
    expires_at: datetime
    group_by: Optional[str] = None
    interval: Optional[str] = None
    error: Optional[str] = None
    file: Optional[AiGatewayExportsGetOutputFile] = None
    completed_at: Optional[datetime] = None


class mapAiGatewayExportsGetOutputFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputFilter:
        return AiGatewayExportsGetOutputFilter(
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
    def to_dict(value: Union[AiGatewayExportsGetOutputFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutputFileCreatedByOrganizationActorMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputFileCreatedByOrganizationActorMember:
        return AiGatewayExportsGetOutputFileCreatedByOrganizationActorMember(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsGetOutputFileCreatedByOrganizationActorMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutputFileCreatedByOrganizationActorTeams:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputFileCreatedByOrganizationActorTeams:
        return AiGatewayExportsGetOutputFileCreatedByOrganizationActorTeams(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug'),
        assignment_id=data.get('assignment_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsGetOutputFileCreatedByOrganizationActorTeams, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutputFileCreatedByOrganizationActor:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputFileCreatedByOrganizationActor:
        return AiGatewayExportsGetOutputFileCreatedByOrganizationActor(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        organization_id=data.get('organization_id'),
        name=data.get('name'),
        email=data.get('email'),
        image_url=data.get('image_url'),
        member=mapAiGatewayExportsGetOutputFileCreatedByOrganizationActorMember.from_dict(data.get('member')) if data.get('member') else None,
        teams=[mapAiGatewayExportsGetOutputFileCreatedByOrganizationActorTeams.from_dict(item) for item in data.get('teams', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsGetOutputFileCreatedByOrganizationActor, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutputFileCreatedByConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputFileCreatedByConsumer:
        return AiGatewayExportsGetOutputFileCreatedByConsumer(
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
    def to_dict(value: Union[AiGatewayExportsGetOutputFileCreatedByConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutputFileCreatedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputFileCreatedBy:
        return AiGatewayExportsGetOutputFileCreatedBy(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_actor=mapAiGatewayExportsGetOutputFileCreatedByOrganizationActor.from_dict(data.get('organization_actor')) if data.get('organization_actor') else None,
        consumer=mapAiGatewayExportsGetOutputFileCreatedByConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=data.get('consumer_profile')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsGetOutputFileCreatedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutputFile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputFile:
        return AiGatewayExportsGetOutputFile(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        file_name=data.get('file_name'),
        file_size=data.get('file_size'),
        file_type=data.get('file_type'),
        title=data.get('title'),
        purpose=data.get('purpose'),
        created_by=mapAiGatewayExportsGetOutputFileCreatedBy.from_dict(data.get('created_by')) if data.get('created_by') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsGetOutputFile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutputCreatedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutputCreatedBy:
        return AiGatewayExportsGetOutputCreatedBy(
        type=data.get('type'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsGetOutputCreatedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayExportsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayExportsGetOutput:
        return AiGatewayExportsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        kind=data.get('kind'),
        format=data.get('format'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        filter=mapAiGatewayExportsGetOutputFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        group_by=data.get('group_by'),
        interval=data.get('interval'),
        include_content=data.get('include_content'),
        rows=data.get('rows'),
        bytes=data.get('bytes'),
        truncated=data.get('truncated'),
        error=data.get('error'),
        file=mapAiGatewayExportsGetOutputFile.from_dict(data.get('file')) if data.get('file') else None,
        created_by=mapAiGatewayExportsGetOutputCreatedBy.from_dict(data.get('created_by')) if data.get('created_by') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayExportsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

