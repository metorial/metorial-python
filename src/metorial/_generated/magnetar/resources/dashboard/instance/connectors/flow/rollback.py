from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputFlowDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputFlowDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[DashboardInstanceConnectorsFlowRollbackOutputFlowDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputFlowCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputFlow:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: DashboardInstanceConnectorsFlowRollbackOutputFlowDraft
    id: Optional[str] = None
    current_version: Optional[DashboardInstanceConnectorsFlowRollbackOutputFlowCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputCommitVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputCommitPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputCommit:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[DashboardInstanceConnectorsFlowRollbackOutputCommitVersion] = None
    previous_version: Optional[DashboardInstanceConnectorsFlowRollbackOutputCommitPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
    field: str
    path: str
    change: str
    breaking: bool
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputDiffChanges:
    kind: str
    breaking: bool
    audience_id: Optional[str] = None
    audience_name: Optional[str] = None
    integration_provider_id: Optional[str] = None
    tool: Optional[Dict[str, Any]] = None
    exposed_name: Optional[str] = None
    from_: Optional[str] = None
    to: Optional[str] = None
    schema_changes: Optional[List[DashboardInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges]] = None
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputDiff:
    breaking: bool
    changes: List[DashboardInstanceConnectorsFlowRollbackOutputDiffChanges]
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputImpactGroups:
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
class DashboardInstanceConnectorsFlowRollbackOutputImpact:
    object: str
    groups: List[DashboardInstanceConnectorsFlowRollbackOutputImpactGroups]
    entitlements_affected: float
    accounts_becoming_missing: float
    accounts_becoming_dormant: float
    accounts_still_used_elsewhere: float
    truncated: bool
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutputWarnings:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowRollbackOutput:
    object: str
    flow: DashboardInstanceConnectorsFlowRollbackOutputFlow
    commit: DashboardInstanceConnectorsFlowRollbackOutputCommit
    diff: DashboardInstanceConnectorsFlowRollbackOutputDiff
    warnings: List[DashboardInstanceConnectorsFlowRollbackOutputWarnings]
    impact: Optional[DashboardInstanceConnectorsFlowRollbackOutputImpact] = None


class mapDashboardInstanceConnectorsFlowRollbackOutputFlowDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputFlowDraftProblems:
        return DashboardInstanceConnectorsFlowRollbackOutputFlowDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputFlowDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputFlowDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputFlowDraft:
        return DashboardInstanceConnectorsFlowRollbackOutputFlowDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapDashboardInstanceConnectorsFlowRollbackOutputFlowDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputFlowDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputFlowCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputFlowCurrentVersion:
        return DashboardInstanceConnectorsFlowRollbackOutputFlowCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputFlowCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputFlow:
        return DashboardInstanceConnectorsFlowRollbackOutputFlow(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapDashboardInstanceConnectorsFlowRollbackOutputFlowDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapDashboardInstanceConnectorsFlowRollbackOutputFlowCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputCommitVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputCommitVersion:
        return DashboardInstanceConnectorsFlowRollbackOutputCommitVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputCommitVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputCommitPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputCommitPreviousVersion:
        return DashboardInstanceConnectorsFlowRollbackOutputCommitPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputCommitPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputCommit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputCommit:
        return DashboardInstanceConnectorsFlowRollbackOutputCommit(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapDashboardInstanceConnectorsFlowRollbackOutputCommitVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapDashboardInstanceConnectorsFlowRollbackOutputCommitPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputCommit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
        return DashboardInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges(
        field=data.get('field'),
        path=data.get('path'),
        change=data.get('change'),
        breaking=data.get('breaking')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputDiffChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputDiffChanges:
        return DashboardInstanceConnectorsFlowRollbackOutputDiffChanges(
        kind=data.get('kind'),
        breaking=data.get('breaking'),
        audience_id=data.get('audience_id'),
        audience_name=data.get('audience_name'),
        integration_provider_id=data.get('integration_provider_id'),
        tool=data.get('tool'),
        exposed_name=data.get('exposed_name'),
        from_=data.get('from'),
        to=data.get('to'),
        schema_changes=[mapDashboardInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges.from_dict(item) for item in data.get('schema_changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputDiffChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputDiff:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputDiff:
        return DashboardInstanceConnectorsFlowRollbackOutputDiff(
        breaking=data.get('breaking'),
        changes=[mapDashboardInstanceConnectorsFlowRollbackOutputDiffChanges.from_dict(item) for item in data.get('changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputDiff, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputImpactGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputImpactGroups:
        return DashboardInstanceConnectorsFlowRollbackOutputImpactGroups(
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
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputImpactGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputImpact:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputImpact:
        return DashboardInstanceConnectorsFlowRollbackOutputImpact(
        object=data.get('object'),
        groups=[mapDashboardInstanceConnectorsFlowRollbackOutputImpactGroups.from_dict(item) for item in data.get('groups', []) if item],
        entitlements_affected=data.get('entitlements_affected'),
        accounts_becoming_missing=data.get('accounts_becoming_missing'),
        accounts_becoming_dormant=data.get('accounts_becoming_dormant'),
        accounts_still_used_elsewhere=data.get('accounts_still_used_elsewhere'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputImpact, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutputWarnings:
        return DashboardInstanceConnectorsFlowRollbackOutputWarnings(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowRollbackOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackOutput:
        return DashboardInstanceConnectorsFlowRollbackOutput(
        object=data.get('object'),
        flow=mapDashboardInstanceConnectorsFlowRollbackOutputFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        commit=mapDashboardInstanceConnectorsFlowRollbackOutputCommit.from_dict(data.get('commit')) if data.get('commit') else None,
        diff=mapDashboardInstanceConnectorsFlowRollbackOutputDiff.from_dict(data.get('diff')) if data.get('diff') else None,
        impact=mapDashboardInstanceConnectorsFlowRollbackOutputImpact.from_dict(data.get('impact')) if data.get('impact') else None,
        warnings=[mapDashboardInstanceConnectorsFlowRollbackOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsFlowRollbackBody:
    connector_flow_version_id: str
    message: Optional[str] = None
    confirm_breaking: Optional[bool] = None
    adopt_audience_ids: Optional[List[str]] = None


class mapDashboardInstanceConnectorsFlowRollbackBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowRollbackBody:
        return DashboardInstanceConnectorsFlowRollbackBody(
        connector_flow_version_id=data.get('connector_flow_version_id'),
        message=data.get('message'),
        confirm_breaking=data.get('confirm_breaking'),
        adopt_audience_ids=data.get('adopt_audience_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowRollbackBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

