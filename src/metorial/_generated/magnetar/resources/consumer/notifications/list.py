from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerNotificationsListOutputItemsActors:
    name: str
    consumer_profile_id: Optional[str] = None
@dataclass
class ConsumerNotificationsListOutputItemsSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsListOutputItemsFork:
    id: str
    name: str
@dataclass
class ConsumerNotificationsListOutputItemsMergeRequestSourceSkill:
    id: str
    name: str
@dataclass
class ConsumerNotificationsListOutputItemsMergeRequest:
    id: str
    title: str
    source_skill: ConsumerNotificationsListOutputItemsMergeRequestSourceSkill
@dataclass
class ConsumerNotificationsListOutputItemsConnection:
    id: str
    account_id: str
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None
    integration_name: Optional[str] = None
    account_label: Optional[str] = None
@dataclass
class ConsumerNotificationsListOutputItemsAccessRequest:
    id: str
    resource_type: str
    resource_id: str
    resource_name: Optional[str] = None
    message: Optional[str] = None
@dataclass
class ConsumerNotificationsListOutputItems:
    object: str
    id: str
    type: str
    status: str
    actors: List[ConsumerNotificationsListOutputItemsActors]
    occurrence_count: float
    last_occurred_at: datetime
    created_at: datetime
    updated_at: datetime
    skill: Optional[ConsumerNotificationsListOutputItemsSkill] = None
    fork: Optional[ConsumerNotificationsListOutputItemsFork] = None
    skill_permission: Optional[str] = None
    merge_request: Optional[ConsumerNotificationsListOutputItemsMergeRequest] = None
    connection: Optional[ConsumerNotificationsListOutputItemsConnection] = None
    access_request: Optional[ConsumerNotificationsListOutputItemsAccessRequest] = None
    read_at: Optional[datetime] = None
    archived_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None
@dataclass
class ConsumerNotificationsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConsumerNotificationsListOutput:
    object: str
    items: List[ConsumerNotificationsListOutputItems]
    pagination: ConsumerNotificationsListOutputPagination


class mapConsumerNotificationsListOutputItemsActors:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItemsActors:
        return ConsumerNotificationsListOutputItemsActors(
        consumer_profile_id=data.get('consumer_profile_id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItemsActors, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputItemsSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItemsSkill:
        return ConsumerNotificationsListOutputItemsSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItemsSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputItemsFork:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItemsFork:
        return ConsumerNotificationsListOutputItemsFork(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItemsFork, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputItemsMergeRequestSourceSkill:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItemsMergeRequestSourceSkill:
        return ConsumerNotificationsListOutputItemsMergeRequestSourceSkill(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItemsMergeRequestSourceSkill, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputItemsMergeRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItemsMergeRequest:
        return ConsumerNotificationsListOutputItemsMergeRequest(
        id=data.get('id'),
        title=data.get('title'),
        source_skill=mapConsumerNotificationsListOutputItemsMergeRequestSourceSkill.from_dict(data.get('source_skill')) if data.get('source_skill') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItemsMergeRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputItemsConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItemsConnection:
        return ConsumerNotificationsListOutputItemsConnection(
        id=data.get('id'),
        account_id=data.get('account_id'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        integration_name=data.get('integration_name'),
        account_label=data.get('account_label')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItemsConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputItemsAccessRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItemsAccessRequest:
        return ConsumerNotificationsListOutputItemsAccessRequest(
        id=data.get('id'),
        resource_type=data.get('resource_type'),
        resource_id=data.get('resource_id'),
        resource_name=data.get('resource_name'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItemsAccessRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputItems:
        return ConsumerNotificationsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        status=data.get('status'),
        actors=[mapConsumerNotificationsListOutputItemsActors.from_dict(item) for item in data.get('actors', []) if item],
        skill=mapConsumerNotificationsListOutputItemsSkill.from_dict(data.get('skill')) if data.get('skill') else None,
        fork=mapConsumerNotificationsListOutputItemsFork.from_dict(data.get('fork')) if data.get('fork') else None,
        skill_permission=data.get('skill_permission'),
        merge_request=mapConsumerNotificationsListOutputItemsMergeRequest.from_dict(data.get('merge_request')) if data.get('merge_request') else None,
        connection=mapConsumerNotificationsListOutputItemsConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        access_request=mapConsumerNotificationsListOutputItemsAccessRequest.from_dict(data.get('access_request')) if data.get('access_request') else None,
        occurrence_count=data.get('occurrence_count'),
        last_occurred_at=datetime.fromisoformat(data.get('last_occurred_at').replace('Z', '+00:00')) if data.get('last_occurred_at') else None,
        read_at=datetime.fromisoformat(data.get('read_at').replace('Z', '+00:00')) if data.get('read_at') else None,
        archived_at=datetime.fromisoformat(data.get('archived_at').replace('Z', '+00:00')) if data.get('archived_at') else None,
        resolved_at=datetime.fromisoformat(data.get('resolved_at').replace('Z', '+00:00')) if data.get('resolved_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutputPagination:
        return ConsumerNotificationsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerNotificationsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListOutput:
        return ConsumerNotificationsListOutput(
        object=data.get('object'),
        items=[mapConsumerNotificationsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConsumerNotificationsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerNotificationsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    status: Optional[Union[str, List[str]]] = None


class mapConsumerNotificationsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsListQuery:
        return ConsumerNotificationsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

