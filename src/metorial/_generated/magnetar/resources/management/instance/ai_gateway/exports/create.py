from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayExportsCreateOutputFilter:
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
class ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorMember:
    object: str
    id: str
    status: str
    role: str
@dataclass
class ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorTeams:
    id: str
    name: str
    slug: str
    assignment_id: str
    created_at: datetime
    updated_at: datetime
@dataclass
class ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActor:
    object: str
    id: str
    type: str
    organization_id: str
    name: str
    image_url: str
    teams: List[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorTeams]
    created_at: datetime
    updated_at: datetime
    email: Optional[str] = None
    member: Optional[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorMember] = None
@dataclass
class ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByConsumer:
    object: str
    id: str
    name: str
    email: str
    image_url: str
    created_at: datetime
    updated_at: datetime
    user_id: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayExportsCreateOutputFileCreatedBy:
    type: str
    name: str
    image_url: Optional[str] = None
    email: Optional[str] = None
    organization_actor: Optional[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActor] = None
    consumer: Optional[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByConsumer] = None
    consumer_profile: Optional[Dict[str, Any]] = None
@dataclass
class ManagementInstanceAiGatewayExportsCreateOutputFile:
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
    created_by: Optional[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedBy] = None
@dataclass
class ManagementInstanceAiGatewayExportsCreateOutputCreatedBy:
    type: str
    id: str
@dataclass
class ManagementInstanceAiGatewayExportsCreateOutput:
    object: str
    id: str
    status: str
    kind: str
    format: str
    from_: datetime
    to: datetime
    filter: ManagementInstanceAiGatewayExportsCreateOutputFilter
    include_content: bool
    rows: float
    bytes: float
    truncated: bool
    created_by: ManagementInstanceAiGatewayExportsCreateOutputCreatedBy
    created_at: datetime
    expires_at: datetime
    group_by: Optional[str] = None
    interval: Optional[str] = None
    error: Optional[str] = None
    file: Optional[ManagementInstanceAiGatewayExportsCreateOutputFile] = None
    completed_at: Optional[datetime] = None


class mapManagementInstanceAiGatewayExportsCreateOutputFilter:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputFilter:
        return ManagementInstanceAiGatewayExportsCreateOutputFilter(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputFilter, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorMember:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorMember:
        return ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorMember(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        role=data.get('role')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorMember, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorTeams:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorTeams:
        return ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorTeams(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug'),
        assignment_id=data.get('assignment_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorTeams, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActor:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActor:
        return ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActor(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        organization_id=data.get('organization_id'),
        name=data.get('name'),
        email=data.get('email'),
        image_url=data.get('image_url'),
        member=mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorMember.from_dict(data.get('member')) if data.get('member') else None,
        teams=[mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActorTeams.from_dict(item) for item in data.get('teams', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActor, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByConsumer:
        return ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByConsumer(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedByConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputFileCreatedBy:
        return ManagementInstanceAiGatewayExportsCreateOutputFileCreatedBy(
        type=data.get('type'),
        name=data.get('name'),
        image_url=data.get('image_url'),
        email=data.get('email'),
        organization_actor=mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByOrganizationActor.from_dict(data.get('organization_actor')) if data.get('organization_actor') else None,
        consumer=mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedByConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        consumer_profile=data.get('consumer_profile')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputFileCreatedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutputFile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputFile:
        return ManagementInstanceAiGatewayExportsCreateOutputFile(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        file_name=data.get('file_name'),
        file_size=data.get('file_size'),
        file_type=data.get('file_type'),
        title=data.get('title'),
        purpose=data.get('purpose'),
        created_by=mapManagementInstanceAiGatewayExportsCreateOutputFileCreatedBy.from_dict(data.get('created_by')) if data.get('created_by') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputFile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutputCreatedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutputCreatedBy:
        return ManagementInstanceAiGatewayExportsCreateOutputCreatedBy(
        type=data.get('type'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutputCreatedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayExportsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateOutput:
        return ManagementInstanceAiGatewayExportsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        kind=data.get('kind'),
        format=data.get('format'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        filter=mapManagementInstanceAiGatewayExportsCreateOutputFilter.from_dict(data.get('filter')) if data.get('filter') else None,
        group_by=data.get('group_by'),
        interval=data.get('interval'),
        include_content=data.get('include_content'),
        rows=data.get('rows'),
        bytes=data.get('bytes'),
        truncated=data.get('truncated'),
        error=data.get('error'),
        file=mapManagementInstanceAiGatewayExportsCreateOutputFile.from_dict(data.get('file')) if data.get('file') else None,
        created_by=mapManagementInstanceAiGatewayExportsCreateOutputCreatedBy.from_dict(data.get('created_by')) if data.get('created_by') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayExportsCreateBody:
    kind: str
    format: str
    from_: Optional[datetime] = None
    to: Optional[datetime] = None
    token_id: Optional[Union[str, List[str]]] = None
    consumer_id: Optional[Union[str, List[str]]] = None
    session_id: Optional[Union[str, List[str]]] = None
    conversation_id: Optional[Union[str, List[str]]] = None
    request_class: Optional[Union[str, List[str]]] = None
    unattributed_background: Optional[bool] = None
    model: Optional[Union[str, List[str]]] = None
    virtual_model_id: Optional[Union[str, List[str]]] = None
    rule_id: Optional[Union[str, List[str]]] = None
    provider: Optional[Union[str, List[str]]] = None
    provider_connection_id: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None
    source: Optional[Union[str, List[str]]] = None
    cache_hit: Optional[bool] = None
    guardrail_check: Optional[str] = None
    guardrail_action: Optional[str] = None
    group_by: Optional[str] = None
    interval: Optional[str] = None
    include_content: Optional[bool] = None


class mapManagementInstanceAiGatewayExportsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayExportsCreateBody:
        return ManagementInstanceAiGatewayExportsCreateBody(
        kind=data.get('kind'),
        format=data.get('format'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        session_id=data.get('session_id'),
        conversation_id=data.get('conversation_id'),
        request_class=data.get('request_class'),
        unattributed_background=data.get('unattributed_background'),
        model=data.get('model'),
        virtual_model_id=data.get('virtual_model_id'),
        rule_id=data.get('rule_id'),
        provider=data.get('provider'),
        provider_connection_id=data.get('provider_connection_id'),
        status=data.get('status'),
        source=data.get('source'),
        cache_hit=data.get('cache_hit'),
        guardrail_check=data.get('guardrail_check'),
        guardrail_action=data.get('guardrail_action'),
        group_by=data.get('group_by'),
        interval=data.get('interval'),
        include_content=data.get('include_content')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayExportsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

