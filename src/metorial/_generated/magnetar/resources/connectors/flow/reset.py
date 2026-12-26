from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowResetOutputDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ConnectorsFlowResetOutputDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[ConnectorsFlowResetOutputDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowResetOutputCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowResetOutput:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: ConnectorsFlowResetOutputDraft
    id: Optional[str] = None
    current_version: Optional[ConnectorsFlowResetOutputCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class mapConnectorsFlowResetOutputDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowResetOutputDraftProblems:
        return ConnectorsFlowResetOutputDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowResetOutputDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowResetOutputDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowResetOutputDraft:
        return ConnectorsFlowResetOutputDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapConnectorsFlowResetOutputDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowResetOutputDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowResetOutputCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowResetOutputCurrentVersion:
        return ConnectorsFlowResetOutputCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowResetOutputCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowResetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowResetOutput:
        return ConnectorsFlowResetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapConnectorsFlowResetOutputDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapConnectorsFlowResetOutputCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowResetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

