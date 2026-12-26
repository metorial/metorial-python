from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowResetOutputDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowResetOutputDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[DashboardInstanceConnectorsFlowResetOutputDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectorsFlowResetOutputCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowResetOutput:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: DashboardInstanceConnectorsFlowResetOutputDraft
    id: Optional[str] = None
    current_version: Optional[DashboardInstanceConnectorsFlowResetOutputCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class mapDashboardInstanceConnectorsFlowResetOutputDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowResetOutputDraftProblems:
        return DashboardInstanceConnectorsFlowResetOutputDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowResetOutputDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowResetOutputDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowResetOutputDraft:
        return DashboardInstanceConnectorsFlowResetOutputDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapDashboardInstanceConnectorsFlowResetOutputDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowResetOutputDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowResetOutputCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowResetOutputCurrentVersion:
        return DashboardInstanceConnectorsFlowResetOutputCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowResetOutputCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowResetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowResetOutput:
        return DashboardInstanceConnectorsFlowResetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapDashboardInstanceConnectorsFlowResetOutputDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapDashboardInstanceConnectorsFlowResetOutputCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowResetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

