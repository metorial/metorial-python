from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowVersionsListOutputItemsProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ConnectorsFlowVersionsListOutputItemsCodeBuildsError:
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class ConnectorsFlowVersionsListOutputItemsCodeBuilds:
    object: str
    node_id: str
    status: str
    error: Optional[ConnectorsFlowVersionsListOutputItemsCodeBuildsError] = None
@dataclass
class ConnectorsFlowVersionsListOutputItems:
    object: str
    id: str
    connector_id: str
    index: float
    status: str
    problems: List[ConnectorsFlowVersionsListOutputItemsProblems]
    code_builds: List[ConnectorsFlowVersionsListOutputItemsCodeBuilds]
    created_at: datetime
    commit_id: Optional[str] = None
    message: Optional[str] = None
    published_by_actor_id: Optional[str] = None
    definition: Optional[Dict[str, Any]] = None
@dataclass
class ConnectorsFlowVersionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectorsFlowVersionsListOutput:
    object: str
    items: List[ConnectorsFlowVersionsListOutputItems]
    pagination: ConnectorsFlowVersionsListOutputPagination


class mapConnectorsFlowVersionsListOutputItemsProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowVersionsListOutputItemsProblems:
        return ConnectorsFlowVersionsListOutputItemsProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowVersionsListOutputItemsProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowVersionsListOutputItemsCodeBuildsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowVersionsListOutputItemsCodeBuildsError:
        return ConnectorsFlowVersionsListOutputItemsCodeBuildsError(
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowVersionsListOutputItemsCodeBuildsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowVersionsListOutputItemsCodeBuilds:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowVersionsListOutputItemsCodeBuilds:
        return ConnectorsFlowVersionsListOutputItemsCodeBuilds(
        object=data.get('object'),
        node_id=data.get('node_id'),
        status=data.get('status'),
        error=mapConnectorsFlowVersionsListOutputItemsCodeBuildsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowVersionsListOutputItemsCodeBuilds, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowVersionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowVersionsListOutputItems:
        return ConnectorsFlowVersionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        index=data.get('index'),
        status=data.get('status'),
        problems=[mapConnectorsFlowVersionsListOutputItemsProblems.from_dict(item) for item in data.get('problems', []) if item],
        code_builds=[mapConnectorsFlowVersionsListOutputItemsCodeBuilds.from_dict(item) for item in data.get('code_builds', []) if item],
        commit_id=data.get('commit_id'),
        message=data.get('message'),
        published_by_actor_id=data.get('published_by_actor_id'),
        definition=data.get('definition'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowVersionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowVersionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowVersionsListOutputPagination:
        return ConnectorsFlowVersionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowVersionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowVersionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowVersionsListOutput:
        return ConnectorsFlowVersionsListOutput(
        object=data.get('object'),
        items=[mapConnectorsFlowVersionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectorsFlowVersionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowVersionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsFlowVersionsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConnectorsFlowVersionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowVersionsListQuery:
        return ConnectorsFlowVersionsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowVersionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

