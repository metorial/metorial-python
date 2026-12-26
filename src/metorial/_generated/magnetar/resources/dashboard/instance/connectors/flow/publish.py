from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowPublishOutputFlowDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputFlowDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[DashboardInstanceConnectorsFlowPublishOutputFlowDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputFlowCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputFlow:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: DashboardInstanceConnectorsFlowPublishOutputFlowDraft
    id: Optional[str] = None
    current_version: Optional[DashboardInstanceConnectorsFlowPublishOutputFlowCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputCommitVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputCommitPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputCommit:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[DashboardInstanceConnectorsFlowPublishOutputCommitVersion] = None
    previous_version: Optional[DashboardInstanceConnectorsFlowPublishOutputCommitPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputDiffChangesSchemaChanges:
    field: str
    path: str
    change: str
    breaking: bool
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputDiffChanges:
    kind: str
    breaking: bool
    audience_id: Optional[str] = None
    audience_name: Optional[str] = None
    integration_provider_id: Optional[str] = None
    tool: Optional[Dict[str, Any]] = None
    exposed_name: Optional[str] = None
    from_: Optional[str] = None
    to: Optional[str] = None
    schema_changes: Optional[List[DashboardInstanceConnectorsFlowPublishOutputDiffChangesSchemaChanges]] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputDiff:
    breaking: bool
    changes: List[DashboardInstanceConnectorsFlowPublishOutputDiffChanges]
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputImpactGroups:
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
class DashboardInstanceConnectorsFlowPublishOutputImpact:
    object: str
    groups: List[DashboardInstanceConnectorsFlowPublishOutputImpactGroups]
    entitlements_affected: float
    accounts_becoming_missing: float
    accounts_becoming_dormant: float
    accounts_still_used_elsewhere: float
    truncated: bool
@dataclass
class DashboardInstanceConnectorsFlowPublishOutputWarnings:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishOutput:
    object: str
    flow: DashboardInstanceConnectorsFlowPublishOutputFlow
    commit: DashboardInstanceConnectorsFlowPublishOutputCommit
    diff: DashboardInstanceConnectorsFlowPublishOutputDiff
    warnings: List[DashboardInstanceConnectorsFlowPublishOutputWarnings]
    impact: Optional[DashboardInstanceConnectorsFlowPublishOutputImpact] = None


class mapDashboardInstanceConnectorsFlowPublishOutputFlowDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputFlowDraftProblems:
        return DashboardInstanceConnectorsFlowPublishOutputFlowDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputFlowDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputFlowDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputFlowDraft:
        return DashboardInstanceConnectorsFlowPublishOutputFlowDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapDashboardInstanceConnectorsFlowPublishOutputFlowDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputFlowDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputFlowCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputFlowCurrentVersion:
        return DashboardInstanceConnectorsFlowPublishOutputFlowCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputFlowCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputFlow:
        return DashboardInstanceConnectorsFlowPublishOutputFlow(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapDashboardInstanceConnectorsFlowPublishOutputFlowDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapDashboardInstanceConnectorsFlowPublishOutputFlowCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputCommitVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputCommitVersion:
        return DashboardInstanceConnectorsFlowPublishOutputCommitVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputCommitVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputCommitPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputCommitPreviousVersion:
        return DashboardInstanceConnectorsFlowPublishOutputCommitPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputCommitPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputCommit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputCommit:
        return DashboardInstanceConnectorsFlowPublishOutputCommit(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapDashboardInstanceConnectorsFlowPublishOutputCommitVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapDashboardInstanceConnectorsFlowPublishOutputCommitPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputCommit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputDiffChangesSchemaChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputDiffChangesSchemaChanges:
        return DashboardInstanceConnectorsFlowPublishOutputDiffChangesSchemaChanges(
        field=data.get('field'),
        path=data.get('path'),
        change=data.get('change'),
        breaking=data.get('breaking')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputDiffChangesSchemaChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputDiffChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputDiffChanges:
        return DashboardInstanceConnectorsFlowPublishOutputDiffChanges(
        kind=data.get('kind'),
        breaking=data.get('breaking'),
        audience_id=data.get('audience_id'),
        audience_name=data.get('audience_name'),
        integration_provider_id=data.get('integration_provider_id'),
        tool=data.get('tool'),
        exposed_name=data.get('exposed_name'),
        from_=data.get('from'),
        to=data.get('to'),
        schema_changes=[mapDashboardInstanceConnectorsFlowPublishOutputDiffChangesSchemaChanges.from_dict(item) for item in data.get('schema_changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputDiffChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputDiff:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputDiff:
        return DashboardInstanceConnectorsFlowPublishOutputDiff(
        breaking=data.get('breaking'),
        changes=[mapDashboardInstanceConnectorsFlowPublishOutputDiffChanges.from_dict(item) for item in data.get('changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputDiff, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputImpactGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputImpactGroups:
        return DashboardInstanceConnectorsFlowPublishOutputImpactGroups(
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
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputImpactGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputImpact:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputImpact:
        return DashboardInstanceConnectorsFlowPublishOutputImpact(
        object=data.get('object'),
        groups=[mapDashboardInstanceConnectorsFlowPublishOutputImpactGroups.from_dict(item) for item in data.get('groups', []) if item],
        entitlements_affected=data.get('entitlements_affected'),
        accounts_becoming_missing=data.get('accounts_becoming_missing'),
        accounts_becoming_dormant=data.get('accounts_becoming_dormant'),
        accounts_still_used_elsewhere=data.get('accounts_still_used_elsewhere'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputImpact, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutputWarnings:
        return DashboardInstanceConnectorsFlowPublishOutputWarnings(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishOutput:
        return DashboardInstanceConnectorsFlowPublishOutput(
        object=data.get('object'),
        flow=mapDashboardInstanceConnectorsFlowPublishOutputFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        commit=mapDashboardInstanceConnectorsFlowPublishOutputCommit.from_dict(data.get('commit')) if data.get('commit') else None,
        diff=mapDashboardInstanceConnectorsFlowPublishOutputDiff.from_dict(data.get('diff')) if data.get('diff') else None,
        impact=mapDashboardInstanceConnectorsFlowPublishOutputImpact.from_dict(data.get('impact')) if data.get('impact') else None,
        warnings=[mapDashboardInstanceConnectorsFlowPublishOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsFlowPublishBody:
    expected_revision: float
    message: Optional[str] = None
    confirm_breaking: Optional[bool] = None
    adopt_audience_ids: Optional[List[str]] = None


class mapDashboardInstanceConnectorsFlowPublishBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishBody:
        return DashboardInstanceConnectorsFlowPublishBody(
        expected_revision=data.get('expected_revision'),
        message=data.get('message'),
        confirm_breaking=data.get('confirm_breaking'),
        adopt_audience_ids=data.get('adopt_audience_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

