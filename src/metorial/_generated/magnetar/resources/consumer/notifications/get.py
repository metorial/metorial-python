from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerNotificationsGetOutputActors:
    name: str
    consumer_profile_id: Optional[str] = None
@dataclass
class ConsumerNotificationsGetOutputSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsGetOutputFork:
    id: str
    name: str
@dataclass
class ConsumerNotificationsGetOutputMergeRequestSourceSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsGetOutputMergeRequest:
    id: str
    title: str
    source_skill: ConsumerNotificationsGetOutputMergeRequestSourceSkill
@dataclass
class ConsumerNotificationsGetOutputConnection:
    id: str
    account_id: str
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    account_label: Optional[str] = None
@dataclass
class ConsumerNotificationsGetOutputAccessRequest:
    id: str
    resource_type: str
    resource_id: str
    resource_name: Optional[str] = None
    message: Optional[str] = None
@dataclass
class ConsumerNotificationsGetOutput:
    object: str
    id: str
    type: str
    status: str
    actors: List[ConsumerNotificationsGetOutputActors]
    occurrence_count: float
    last_occurred_at: datetime
    created_at: datetime
    updated_at: datetime
    skill: Optional[ConsumerNotificationsGetOutputSkill] = None
    fork: Optional[ConsumerNotificationsGetOutputFork] = None
    skill_permission: Optional[str] = None
    merge_request: Optional[ConsumerNotificationsGetOutputMergeRequest] = None
    connection: Optional[ConsumerNotificationsGetOutputConnection] = None
    access_request: Optional[ConsumerNotificationsGetOutputAccessRequest] = None
    read_at: Optional[datetime] = None
    archived_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None


class mapConsumerNotificationsGetOutputActors:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutputActors:
        return ConsumerNotificationsGetOutputActors(
        consumer_profile_id=data.get('consumer_profile_id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutputActors, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsGetOutputSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutputSkill:
        return ConsumerNotificationsGetOutputSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutputSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsGetOutputFork:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutputFork:
        return ConsumerNotificationsGetOutputFork(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutputFork, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsGetOutputMergeRequestSourceSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutputMergeRequestSourceSkill:
        return ConsumerNotificationsGetOutputMergeRequestSourceSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutputMergeRequestSourceSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsGetOutputMergeRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutputMergeRequest:
        return ConsumerNotificationsGetOutputMergeRequest(
        id=data.get('id'),
        title=data.get('title'),
        source_skill=mapConsumerNotificationsGetOutputMergeRequestSourceSkill.from_dict(data.get('source_skill')) if data.get('source_skill') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutputMergeRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsGetOutputConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutputConnection:
        return ConsumerNotificationsGetOutputConnection(
        id=data.get('id'),
        account_id=data.get('account_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account_label=data.get('account_label')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutputConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsGetOutputAccessRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutputAccessRequest:
        return ConsumerNotificationsGetOutputAccessRequest(
        id=data.get('id'),
        resource_type=data.get('resource_type'),
        resource_id=data.get('resource_id'),
        resource_name=data.get('resource_name'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutputAccessRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsGetOutput:
        return ConsumerNotificationsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        actors=[mapConsumerNotificationsGetOutputActors.from_dict(item) for item in data.get('actors', []) if item],
        skill=mapConsumerNotificationsGetOutputSkill.from_dict(data.get('skill')) if data.get('skill') else None,
        fork=mapConsumerNotificationsGetOutputFork.from_dict(data.get('fork')) if data.get('fork') else None,
        skill_permission=data.get('skill_permission'),
        merge_request=mapConsumerNotificationsGetOutputMergeRequest.from_dict(data.get('merge_request')) if data.get('merge_request') else None,
        connection=mapConsumerNotificationsGetOutputConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        access_request=mapConsumerNotificationsGetOutputAccessRequest.from_dict(data.get('access_request')) if data.get('access_request') else None,
        occurrence_count=data.get('occurrence_count'),
        last_occurred_at=datetime.fromisoformat(data.get('last_occurred_at').replace('Z', '+00:00')) if data.get('last_occurred_at') else None,
        read_at=datetime.fromisoformat(data.get('read_at').replace('Z', '+00:00')) if data.get('read_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        resolved_at=datetime.fromisoformat(data.get('resolved_at').replace('Z', '+00:00')) if data.get('resolved_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

