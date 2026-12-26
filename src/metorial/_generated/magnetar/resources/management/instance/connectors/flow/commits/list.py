from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowCommitsListOutputItemsVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowCommitsListOutputItemsPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowCommitsListOutputItems:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[ManagementInstanceConnectorsFlowCommitsListOutputItemsVersion] = None
    previous_version: Optional[ManagementInstanceConnectorsFlowCommitsListOutputItemsPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectorsFlowCommitsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowCommitsListOutput:
    object: str
    items: List[ManagementInstanceConnectorsFlowCommitsListOutputItems]
    pagination: ManagementInstanceConnectorsFlowCommitsListOutputPagination


class mapManagementInstanceConnectorsFlowCommitsListOutputItemsVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsListOutputItemsVersion:
        return ManagementInstanceConnectorsFlowCommitsListOutputItemsVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsListOutputItemsVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowCommitsListOutputItemsPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsListOutputItemsPreviousVersion:
        return ManagementInstanceConnectorsFlowCommitsListOutputItemsPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsListOutputItemsPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowCommitsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsListOutputItems:
        return ManagementInstanceConnectorsFlowCommitsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapManagementInstanceConnectorsFlowCommitsListOutputItemsVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapManagementInstanceConnectorsFlowCommitsListOutputItemsPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowCommitsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsListOutputPagination:
        return ManagementInstanceConnectorsFlowCommitsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowCommitsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsListOutput:
        return ManagementInstanceConnectorsFlowCommitsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsFlowCommitsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsFlowCommitsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsFlowCommitsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceConnectorsFlowCommitsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsListQuery:
        return ManagementInstanceConnectorsFlowCommitsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

