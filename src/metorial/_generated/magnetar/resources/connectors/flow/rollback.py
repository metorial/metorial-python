from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowRollbackOutputFlowDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ConnectorsFlowRollbackOutputFlowDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[ConnectorsFlowRollbackOutputFlowDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowRollbackOutputFlowCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowRollbackOutputFlow:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: ConnectorsFlowRollbackOutputFlowDraft
    id: Optional[str] = None
    current_version: Optional[ConnectorsFlowRollbackOutputFlowCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowRollbackOutputCommitVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowRollbackOutputCommitPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowRollbackOutputCommit:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[ConnectorsFlowRollbackOutputCommitVersion] = None
    previous_version: Optional[ConnectorsFlowRollbackOutputCommitPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
    field: str
    path: str
    change: str
    breaking: bool
@dataclass
class ConnectorsFlowRollbackOutputDiffChanges:
    kind: str
    breaking: bool
    audience_id: Optional[str] = None
    audience_name: Optional[str] = None
    integration_provider_id: Optional[str] = None
    tool: Optional[Dict[str, Any]] = None
    exposed_name: Optional[str] = None
    from_: Optional[str] = None
    to: Optional[str] = None
    schema_changes: Optional[List[ConnectorsFlowRollbackOutputDiffChangesSchemaChanges]] = None
@dataclass
class ConnectorsFlowRollbackOutputDiff:
    breaking: bool
    changes: List[ConnectorsFlowRollbackOutputDiffChanges]
@dataclass
class ConnectorsFlowRollbackOutputImpactGroups:
    object: str
    connector_id: str
    audience_ids_before: List[str]
    audience_ids_after: List[str]
    integration_provider_ids_gained: List[str]
    integration_provider_ids_lost: List[str]
    tools_gained: List[str]
    tools_lost: List[str]
    consumer_group_id: Optional[str] = None
    consumer_group_name: Optional[str] = None
@dataclass
class ConnectorsFlowRollbackOutputImpact:
    object: str
    groups: List[ConnectorsFlowRollbackOutputImpactGroups]
    entitlements_affected: float
    accounts_becoming_missing: float
    accounts_becoming_dormant: float
    accounts_still_used_elsewhere: float
    truncated: bool
@dataclass
class ConnectorsFlowRollbackOutputWarnings:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ConnectorsFlowRollbackOutput:
    object: str
    flow: ConnectorsFlowRollbackOutputFlow
    commit: ConnectorsFlowRollbackOutputCommit
    diff: ConnectorsFlowRollbackOutputDiff
    warnings: List[ConnectorsFlowRollbackOutputWarnings]
    impact: Optional[ConnectorsFlowRollbackOutputImpact] = None


class mapConnectorsFlowRollbackOutputFlowDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputFlowDraftProblems:
        return ConnectorsFlowRollbackOutputFlowDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputFlowDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputFlowDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputFlowDraft:
        return ConnectorsFlowRollbackOutputFlowDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapConnectorsFlowRollbackOutputFlowDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputFlowDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputFlowCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputFlowCurrentVersion:
        return ConnectorsFlowRollbackOutputFlowCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputFlowCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputFlow:
        return ConnectorsFlowRollbackOutputFlow(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapConnectorsFlowRollbackOutputFlowDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapConnectorsFlowRollbackOutputFlowCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputCommitVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputCommitVersion:
        return ConnectorsFlowRollbackOutputCommitVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputCommitVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputCommitPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputCommitPreviousVersion:
        return ConnectorsFlowRollbackOutputCommitPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputCommitPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputCommit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputCommit:
        return ConnectorsFlowRollbackOutputCommit(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapConnectorsFlowRollbackOutputCommitVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapConnectorsFlowRollbackOutputCommitPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputCommit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
        return ConnectorsFlowRollbackOutputDiffChangesSchemaChanges(
        field=data.get('field'),
        path=data.get('path'),
        change=data.get('change'),
        breaking=data.get('breaking')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputDiffChangesSchemaChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputDiffChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputDiffChanges:
        return ConnectorsFlowRollbackOutputDiffChanges(
        kind=data.get('kind'),
        breaking=data.get('breaking'),
        audience_id=data.get('audience_id'),
        audience_name=data.get('audience_name'),
        integration_provider_id=data.get('integration_provider_id'),
        tool=data.get('tool'),
        exposed_name=data.get('exposed_name'),
        from_=data.get('from'),
        to=data.get('to'),
        schema_changes=[mapConnectorsFlowRollbackOutputDiffChangesSchemaChanges.from_dict(item) for item in data.get('schema_changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputDiffChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputDiff:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputDiff:
        return ConnectorsFlowRollbackOutputDiff(
        breaking=data.get('breaking'),
        changes=[mapConnectorsFlowRollbackOutputDiffChanges.from_dict(item) for item in data.get('changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputDiff, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputImpactGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputImpactGroups:
        return ConnectorsFlowRollbackOutputImpactGroups(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        consumer_group_id=data.get('consumer_group_id'),
        consumer_group_name=data.get('consumer_group_name'),
        audience_ids_before=data.get('audience_ids_before', []),
        audience_ids_after=data.get('audience_ids_after', []),
        integration_provider_ids_gained=data.get('integration_provider_ids_gained', []),
        integration_provider_ids_lost=data.get('integration_provider_ids_lost', []),
        tools_gained=data.get('tools_gained', []),
        tools_lost=data.get('tools_lost', [])
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputImpactGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputImpact:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputImpact:
        return ConnectorsFlowRollbackOutputImpact(
        object=data.get('object'),
        groups=[mapConnectorsFlowRollbackOutputImpactGroups.from_dict(item) for item in data.get('groups', []) if item],
        entitlements_affected=data.get('entitlements_affected'),
        accounts_becoming_missing=data.get('accounts_becoming_missing'),
        accounts_becoming_dormant=data.get('accounts_becoming_dormant'),
        accounts_still_used_elsewhere=data.get('accounts_still_used_elsewhere'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputImpact, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutputWarnings:
        return ConnectorsFlowRollbackOutputWarnings(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowRollbackOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackOutput:
        return ConnectorsFlowRollbackOutput(
        object=data.get('object'),
        flow=mapConnectorsFlowRollbackOutputFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        commit=mapConnectorsFlowRollbackOutputCommit.from_dict(data.get('commit')) if data.get('commit') else None,
        diff=mapConnectorsFlowRollbackOutputDiff.from_dict(data.get('diff')) if data.get('diff') else None,
        impact=mapConnectorsFlowRollbackOutputImpact.from_dict(data.get('impact')) if data.get('impact') else None,
        warnings=[mapConnectorsFlowRollbackOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsFlowRollbackBody:
    connector_flow_version_id: str
    message: Optional[str] = None
    confirm_breaking: Optional[bool] = None
    adopt_audience_ids: Optional[List[str]] = None


class mapConnectorsFlowRollbackBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowRollbackBody:
        return ConnectorsFlowRollbackBody(
        connector_flow_version_id=data.get('connector_flow_version_id'),
        message=data.get('message'),
        confirm_breaking=data.get('confirm_breaking'),
        adopt_audience_ids=data.get('adopt_audience_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowRollbackBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

