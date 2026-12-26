from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowVersionsGetOutputProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuildsError:
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuilds:
    object: str
    node_id: str
    status: str
    error: Optional[DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuildsError] = None
@dataclass
class DashboardInstanceConnectorsFlowVersionsGetOutput:
    object: str
    id: str
    connector_id: str
    index: float
    status: str
    problems: List[DashboardInstanceConnectorsFlowVersionsGetOutputProblems]
    code_builds: List[DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuilds]
    created_at: datetime
    commit_id: Optional[str] = None
    message: Optional[str] = None
    published_by_actor_id: Optional[str] = None
    definition: Optional[Dict[str, Any]] = None


class mapDashboardInstanceConnectorsFlowVersionsGetOutputProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsGetOutputProblems:
        return DashboardInstanceConnectorsFlowVersionsGetOutputProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsGetOutputProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsGetOutputCodeBuildsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuildsError:
        return DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuildsError(
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuildsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsGetOutputCodeBuilds:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuilds:
        return DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuilds(
        object=data.get('object'),
        node_id=data.get('node_id'),
        status=data.get('status'),
        error=mapDashboardInstanceConnectorsFlowVersionsGetOutputCodeBuildsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsGetOutputCodeBuilds, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowVersionsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowVersionsGetOutput:
        return DashboardInstanceConnectorsFlowVersionsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        index=data.get('index'),
        status=data.get('status'),
        problems=[mapDashboardInstanceConnectorsFlowVersionsGetOutputProblems.from_dict(item) for item in data.get('problems', []) if item],
        code_builds=[mapDashboardInstanceConnectorsFlowVersionsGetOutputCodeBuilds.from_dict(item) for item in data.get('code_builds', []) if item],
        commit_id=data.get('commit_id'),
        message=data.get('message'),
        published_by_actor_id=data.get('published_by_actor_id'),
        definition=data.get('definition'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowVersionsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

