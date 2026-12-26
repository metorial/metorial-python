from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerNotificationsArchiveOutputActors:
    name: str
    consumer_profile_id: Optional[str] = None
@dataclass
class ConsumerNotificationsArchiveOutputSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsArchiveOutputFork:
    id: str
    name: str
@dataclass
class ConsumerNotificationsArchiveOutputMergeRequestSourceSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsArchiveOutputMergeRequest:
    id: str
    title: str
    source_skill: ConsumerNotificationsArchiveOutputMergeRequestSourceSkill
@dataclass
class ConsumerNotificationsArchiveOutputConnection:
    id: str
    account_id: str
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    account_label: Optional[str] = None
@dataclass
class ConsumerNotificationsArchiveOutputAccessRequest:
    id: str
    resource_type: str
    resource_id: str
    resource_name: Optional[str] = None
    message: Optional[str] = None
@dataclass
class ConsumerNotificationsArchiveOutput:
    object: str
    id: str
    type: str
    status: str
    actors: List[ConsumerNotificationsArchiveOutputActors]
    occurrence_count: float
    last_occurred_at: datetime
    created_at: datetime
    updated_at: datetime
    skill: Optional[ConsumerNotificationsArchiveOutputSkill] = None
    fork: Optional[ConsumerNotificationsArchiveOutputFork] = None
    skill_permission: Optional[str] = None
    merge_request: Optional[ConsumerNotificationsArchiveOutputMergeRequest] = None
    connection: Optional[ConsumerNotificationsArchiveOutputConnection] = None
    access_request: Optional[ConsumerNotificationsArchiveOutputAccessRequest] = None
    read_at: Optional[datetime] = None
    archived_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None


class mapConsumerNotificationsArchiveOutputActors:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutputActors:
        return ConsumerNotificationsArchiveOutputActors(
        consumer_profile_id=data.get('consumer_profile_id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutputActors, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsArchiveOutputSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutputSkill:
        return ConsumerNotificationsArchiveOutputSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutputSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsArchiveOutputFork:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutputFork:
        return ConsumerNotificationsArchiveOutputFork(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutputFork, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsArchiveOutputMergeRequestSourceSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutputMergeRequestSourceSkill:
        return ConsumerNotificationsArchiveOutputMergeRequestSourceSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutputMergeRequestSourceSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsArchiveOutputMergeRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutputMergeRequest:
        return ConsumerNotificationsArchiveOutputMergeRequest(
        id=data.get('id'),
        title=data.get('title'),
        source_skill=mapConsumerNotificationsArchiveOutputMergeRequestSourceSkill.from_dict(data.get('source_skill')) if data.get('source_skill') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutputMergeRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsArchiveOutputConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutputConnection:
        return ConsumerNotificationsArchiveOutputConnection(
        id=data.get('id'),
        account_id=data.get('account_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account_label=data.get('account_label')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutputConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsArchiveOutputAccessRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutputAccessRequest:
        return ConsumerNotificationsArchiveOutputAccessRequest(
        id=data.get('id'),
        resource_type=data.get('resource_type'),
        resource_id=data.get('resource_id'),
        resource_name=data.get('resource_name'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutputAccessRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsArchiveOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsArchiveOutput:
        return ConsumerNotificationsArchiveOutput(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        actors=[mapConsumerNotificationsArchiveOutputActors.from_dict(item) for item in data.get('actors', []) if item],
        skill=mapConsumerNotificationsArchiveOutputSkill.from_dict(data.get('skill')) if data.get('skill') else None,
        fork=mapConsumerNotificationsArchiveOutputFork.from_dict(data.get('fork')) if data.get('fork') else None,
        skill_permission=data.get('skill_permission'),
        merge_request=mapConsumerNotificationsArchiveOutputMergeRequest.from_dict(data.get('merge_request')) if data.get('merge_request') else None,
        connection=mapConsumerNotificationsArchiveOutputConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        access_request=mapConsumerNotificationsArchiveOutputAccessRequest.from_dict(data.get('access_request')) if data.get('access_request') else None,
        occurrence_count=data.get('occurrence_count'),
        last_occurred_at=datetime.fromisoformat(data.get('last_occurred_at').replace('Z', '+00:00')) if data.get('last_occurred_at') else None,
        read_at=datetime.fromisoformat(data.get('read_at').replace('Z', '+00:00')) if data.get('read_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        resolved_at=datetime.fromisoformat(data.get('resolved_at').replace('Z', '+00:00')) if data.get('resolved_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsArchiveOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

