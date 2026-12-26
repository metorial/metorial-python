from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowResetOutputDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowResetOutputDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[ManagementInstanceConnectorsFlowResetOutputDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectorsFlowResetOutputCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowResetOutput:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: ManagementInstanceConnectorsFlowResetOutputDraft
    id: Optional[str] = None
    current_version: Optional[ManagementInstanceConnectorsFlowResetOutputCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class mapManagementInstanceConnectorsFlowResetOutputDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowResetOutputDraftProblems:
        return ManagementInstanceConnectorsFlowResetOutputDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowResetOutputDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowResetOutputDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowResetOutputDraft:
        return ManagementInstanceConnectorsFlowResetOutputDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapManagementInstanceConnectorsFlowResetOutputDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowResetOutputDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowResetOutputCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowResetOutputCurrentVersion:
        return ManagementInstanceConnectorsFlowResetOutputCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowResetOutputCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowResetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowResetOutput:
        return ManagementInstanceConnectorsFlowResetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapManagementInstanceConnectorsFlowResetOutputDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapManagementInstanceConnectorsFlowResetOutputCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowResetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

