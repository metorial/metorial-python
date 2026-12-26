from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowVersionsListOutputItemsProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError:
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds:
    object: str
    node_id: str
    status: str
    error: Optional[ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsListOutputItems:
    object: str
    id: str
    connector_id: str
    index: float
    status: str
    problems: List[ManagementInstanceConnectorsFlowVersionsListOutputItemsProblems]
    code_builds: List[ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds]
    created_at: datetime
    commit_id: Optional[str] = None
    message: Optional[str] = None
    published_by_actor_id: Optional[str] = None
    definition: Optional[Dict[str, Any]] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsListOutput:
    object: str
    items: List[ManagementInstanceConnectorsFlowVersionsListOutputItems]
    pagination: ManagementInstanceConnectorsFlowVersionsListOutputPagination


class mapManagementInstanceConnectorsFlowVersionsListOutputItemsProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsListOutputItemsProblems:
        return ManagementInstanceConnectorsFlowVersionsListOutputItemsProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsListOutputItemsProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError:
        return ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError(
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds:
        return ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds(
        object=data.get('object'),
        node_id=data.get('node_id'),
        status=data.get('status'),
        error=mapManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsListOutputItems:
        return ManagementInstanceConnectorsFlowVersionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        index=data.get('index'),
        status=data.get('status'),
        problems=[mapManagementInstanceConnectorsFlowVersionsListOutputItemsProblems.from_dict(item) for item in data.get('problems', []) if item],
        code_builds=[mapManagementInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds.from_dict(item) for item in data.get('code_builds', []) if item],
        commit_id=data.get('commit_id'),
        message=data.get('message'),
        published_by_actor_id=data.get('published_by_actor_id'),
        definition=data.get('definition'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsListOutputPagination:
        return ManagementInstanceConnectorsFlowVersionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsListOutput:
        return ManagementInstanceConnectorsFlowVersionsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsFlowVersionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsFlowVersionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsFlowVersionsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceConnectorsFlowVersionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsListQuery:
        return ManagementInstanceConnectorsFlowVersionsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

