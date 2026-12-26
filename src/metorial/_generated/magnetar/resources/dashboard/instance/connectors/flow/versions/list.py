from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowVersionsListOutputItemsProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError:
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds:
    object: str
    node_id: str
    status: str
    error: Optional[DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsListOutputItems:
    object: str
    id: str
    connector_id: str
    index: float
    status: str
    problems: List[DashboardInstanceConnectorsFlowVersionsListOutputItemsProblems]
    code_builds: List[DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds]
    created_at: datetime
    commit_id: Optional[str] = None
    message: Optional[str] = None
    published_by_actor_id: Optional[str] = None
    definition: Optional[Dict[str, Any]] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsListOutput:
    object: str
    items: List[DashboardInstanceConnectorsFlowVersionsListOutputItems]
    pagination: DashboardInstanceConnectorsFlowVersionsListOutputPagination


class mapDashboardInstanceConnectorsFlowVersionsListOutputItemsProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsListOutputItemsProblems:
        return DashboardInstanceConnectorsFlowVersionsListOutputItemsProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsListOutputItemsProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError:
        return DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError(
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds:
        return DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds(
        object=data.get('object'),
        node_id=data.get('node_id'),
        status=data.get('status'),
        error=mapDashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuildsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsListOutputItems:
        return DashboardInstanceConnectorsFlowVersionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        index=data.get('index'),
        status=data.get('status'),
        problems=[mapDashboardInstanceConnectorsFlowVersionsListOutputItemsProblems.from_dict(item) for item in data.get('problems', []) if item],
        code_builds=[mapDashboardInstanceConnectorsFlowVersionsListOutputItemsCodeBuilds.from_dict(item) for item in data.get('code_builds', []) if item],
        commit_id=data.get('commit_id'),
        message=data.get('message'),
        published_by_actor_id=data.get('published_by_actor_id'),
        definition=data.get('definition'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsListOutputPagination:
        return DashboardInstanceConnectorsFlowVersionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsListOutput:
        return DashboardInstanceConnectorsFlowVersionsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceConnectorsFlowVersionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceConnectorsFlowVersionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsFlowVersionsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapDashboardInstanceConnectorsFlowVersionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsListQuery:
        return DashboardInstanceConnectorsFlowVersionsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

