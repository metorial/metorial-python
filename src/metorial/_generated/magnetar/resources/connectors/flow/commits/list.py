from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowCommitsListOutputItemsVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowCommitsListOutputItemsPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowCommitsListOutputItems:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[ConnectorsFlowCommitsListOutputItemsVersion] = None
    previous_version: Optional[ConnectorsFlowCommitsListOutputItemsPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowCommitsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectorsFlowCommitsListOutput:
    object: str
    items: List[ConnectorsFlowCommitsListOutputItems]
    pagination: ConnectorsFlowCommitsListOutputPagination


class mapConnectorsFlowCommitsListOutputItemsVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCommitsListOutputItemsVersion:
        return ConnectorsFlowCommitsListOutputItemsVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCommitsListOutputItemsVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowCommitsListOutputItemsPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCommitsListOutputItemsPreviousVersion:
        return ConnectorsFlowCommitsListOutputItemsPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCommitsListOutputItemsPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowCommitsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCommitsListOutputItems:
        return ConnectorsFlowCommitsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapConnectorsFlowCommitsListOutputItemsVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapConnectorsFlowCommitsListOutputItemsPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCommitsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowCommitsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCommitsListOutputPagination:
        return ConnectorsFlowCommitsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCommitsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowCommitsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCommitsListOutput:
        return ConnectorsFlowCommitsListOutput(
        object=data.get('object'),
        items=[mapConnectorsFlowCommitsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectorsFlowCommitsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCommitsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsFlowCommitsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConnectorsFlowCommitsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCommitsListQuery:
        return ConnectorsFlowCommitsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCommitsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

