from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowVersionsGetOutputProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuildsError:
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuilds:
    object: str
    node_id: str
    status: str
    error: Optional[ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuildsError] = None
@dataclass
class ManagementInstanceConnectorsFlowVersionsGetOutput:
    object: str
    id: str
    connector_id: str
    index: float
    status: str
    problems: List[ManagementInstanceConnectorsFlowVersionsGetOutputProblems]
    code_builds: List[ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuilds]
    created_at: datetime
    commit_id: Optional[str] = None
    message: Optional[str] = None
    published_by_actor_id: Optional[str] = None
    definition: Optional[Dict[str, Any]] = None


class mapManagementInstanceConnectorsFlowVersionsGetOutputProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsGetOutputProblems:
        return ManagementInstanceConnectorsFlowVersionsGetOutputProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsGetOutputProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsGetOutputCodeBuildsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuildsError:
        return ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuildsError(
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuildsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsGetOutputCodeBuilds:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuilds:
        return ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuilds(
        object=data.get('object'),
        node_id=data.get('node_id'),
        status=data.get('status'),
        error=mapManagementInstanceConnectorsFlowVersionsGetOutputCodeBuildsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsGetOutputCodeBuilds, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowVersionsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowVersionsGetOutput:
        return ManagementInstanceConnectorsFlowVersionsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        index=data.get('index'),
        status=data.get('status'),
        problems=[mapManagementInstanceConnectorsFlowVersionsGetOutputProblems.from_dict(item) for item in data.get('problems', []) if item],
        code_builds=[mapManagementInstanceConnectorsFlowVersionsGetOutputCodeBuilds.from_dict(item) for item in data.get('code_builds', []) if item],
        commit_id=data.get('commit_id'),
        message=data.get('message'),
        published_by_actor_id=data.get('published_by_actor_id'),
        definition=data.get('definition'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowVersionsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

