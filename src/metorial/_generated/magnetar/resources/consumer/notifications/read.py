from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerNotificationsReadOutputActors:
    name: str
    consumer_profile_id: Optional[str] = None
@dataclass
class ConsumerNotificationsReadOutputSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsReadOutputFork:
    id: str
    name: str
@dataclass
class ConsumerNotificationsReadOutputMergeRequestSourceSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsReadOutputMergeRequest:
    id: str
    title: str
    source_skill: ConsumerNotificationsReadOutputMergeRequestSourceSkill
@dataclass
class ConsumerNotificationsReadOutputConnection:
    id: str
    account_id: str
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    account_label: Optional[str] = None
@dataclass
class ConsumerNotificationsReadOutputAccessRequest:
    id: str
    resource_type: str
    resource_id: str
    resource_name: Optional[str] = None
    message: Optional[str] = None
@dataclass
class ConsumerNotificationsReadOutput:
    object: str
    id: str
    type: str
    status: str
    actors: List[ConsumerNotificationsReadOutputActors]
    occurrence_count: float
    last_occurred_at: datetime
    created_at: datetime
    updated_at: datetime
    skill: Optional[ConsumerNotificationsReadOutputSkill] = None
    fork: Optional[ConsumerNotificationsReadOutputFork] = None
    skill_permission: Optional[str] = None
    merge_request: Optional[ConsumerNotificationsReadOutputMergeRequest] = None
    connection: Optional[ConsumerNotificationsReadOutputConnection] = None
    access_request: Optional[ConsumerNotificationsReadOutputAccessRequest] = None
    read_at: Optional[datetime] = None
    archived_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None


class mapConsumerNotificationsReadOutputActors:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutputActors:
        return ConsumerNotificationsReadOutputActors(
        consumer_profile_id=data.get('consumer_profile_id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutputActors, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsReadOutputSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutputSkill:
        return ConsumerNotificationsReadOutputSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutputSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsReadOutputFork:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutputFork:
        return ConsumerNotificationsReadOutputFork(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutputFork, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsReadOutputMergeRequestSourceSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutputMergeRequestSourceSkill:
        return ConsumerNotificationsReadOutputMergeRequestSourceSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutputMergeRequestSourceSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsReadOutputMergeRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutputMergeRequest:
        return ConsumerNotificationsReadOutputMergeRequest(
        id=data.get('id'),
        title=data.get('title'),
        source_skill=mapConsumerNotificationsReadOutputMergeRequestSourceSkill.from_dict(data.get('source_skill')) if data.get('source_skill') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutputMergeRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsReadOutputConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutputConnection:
        return ConsumerNotificationsReadOutputConnection(
        id=data.get('id'),
        account_id=data.get('account_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account_label=data.get('account_label')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutputConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsReadOutputAccessRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutputAccessRequest:
        return ConsumerNotificationsReadOutputAccessRequest(
        id=data.get('id'),
        resource_type=data.get('resource_type'),
        resource_id=data.get('resource_id'),
        resource_name=data.get('resource_name'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutputAccessRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsReadOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadOutput:
        return ConsumerNotificationsReadOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        actors=[mapConsumerNotificationsReadOutputActors.from_dict(item) for item in data.get('actors', []) if item],
        skill=mapConsumerNotificationsReadOutputSkill.from_dict(data.get('skill')) if data.get('skill') else None,
        fork=mapConsumerNotificationsReadOutputFork.from_dict(data.get('fork')) if data.get('fork') else None,
        skill_permission=data.get('skill_permission'),
        merge_request=mapConsumerNotificationsReadOutputMergeRequest.from_dict(data.get('merge_request')) if data.get('merge_request') else None,
        connection=mapConsumerNotificationsReadOutputConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        access_request=mapConsumerNotificationsReadOutputAccessRequest.from_dict(data.get('access_request')) if data.get('access_request') else None,
        occurrence_count=data.get('occurrence_count'),
        last_occurred_at=datetime.fromisoformat(data.get('last_occurred_at').replace('Z', '+00:00')) if data.get('last_occurred_at') else None,
        read_at=datetime.fromisoformat(data.get('read_at').replace('Z', '+00:00')) if data.get('read_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        resolved_at=datetime.fromisoformat(data.get('resolved_at').replace('Z', '+00:00')) if data.get('resolved_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

