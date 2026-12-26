from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputFlowDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputFlowDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[ManagementInstanceConnectorsFlowRollbackOutputFlowDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputFlowCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputFlow:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: ManagementInstanceConnectorsFlowRollbackOutputFlowDraft
    id: Optional[str] = None
    current_version: Optional[ManagementInstanceConnectorsFlowRollbackOutputFlowCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputCommitVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputCommitPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputCommit:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[ManagementInstanceConnectorsFlowRollbackOutputCommitVersion] = None
    previous_version: Optional[ManagementInstanceConnectorsFlowRollbackOutputCommitPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
    field: str
    path: str
    change: str
    breaking: bool
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputDiffChanges:
    kind: str
    breaking: bool
    audience_id: Optional[str] = None
    audience_name: Optional[str] = None
    integration_provider_id: Optional[str] = None
    tool: Optional[Dict[str, Any]] = None
    exposed_name: Optional[str] = None
    from_: Optional[str] = None
    to: Optional[str] = None
    schema_changes: Optional[List[ManagementInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges]] = None
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputDiff:
    breaking: bool
    changes: List[ManagementInstanceConnectorsFlowRollbackOutputDiffChanges]
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputImpactGroups:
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
class ManagementInstanceConnectorsFlowRollbackOutputImpact:
    object: str
    groups: List[ManagementInstanceConnectorsFlowRollbackOutputImpactGroups]
    entitlements_affected: float
    accounts_becoming_missing: float
    accounts_becoming_dormant: float
    accounts_still_used_elsewhere: float
    truncated: bool
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutputWarnings:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowRollbackOutput:
    object: str
    flow: ManagementInstanceConnectorsFlowRollbackOutputFlow
    commit: ManagementInstanceConnectorsFlowRollbackOutputCommit
    diff: ManagementInstanceConnectorsFlowRollbackOutputDiff
    warnings: List[ManagementInstanceConnectorsFlowRollbackOutputWarnings]
    impact: Optional[ManagementInstanceConnectorsFlowRollbackOutputImpact] = None


class mapManagementInstanceConnectorsFlowRollbackOutputFlowDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputFlowDraftProblems:
        return ManagementInstanceConnectorsFlowRollbackOutputFlowDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputFlowDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputFlowDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputFlowDraft:
        return ManagementInstanceConnectorsFlowRollbackOutputFlowDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapManagementInstanceConnectorsFlowRollbackOutputFlowDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputFlowDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputFlowCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputFlowCurrentVersion:
        return ManagementInstanceConnectorsFlowRollbackOutputFlowCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputFlowCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputFlow:
        return ManagementInstanceConnectorsFlowRollbackOutputFlow(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapManagementInstanceConnectorsFlowRollbackOutputFlowDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapManagementInstanceConnectorsFlowRollbackOutputFlowCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputCommitVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputCommitVersion:
        return ManagementInstanceConnectorsFlowRollbackOutputCommitVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputCommitVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputCommitPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputCommitPreviousVersion:
        return ManagementInstanceConnectorsFlowRollbackOutputCommitPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputCommitPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputCommit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputCommit:
        return ManagementInstanceConnectorsFlowRollbackOutputCommit(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapManagementInstanceConnectorsFlowRollbackOutputCommitVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapManagementInstanceConnectorsFlowRollbackOutputCommitPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputCommit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges:
        return ManagementInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges(
        field=data.get('field'),
        path=data.get('path'),
        change=data.get('change'),
        breaking=data.get('breaking')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputDiffChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputDiffChanges:
        return ManagementInstanceConnectorsFlowRollbackOutputDiffChanges(
        kind=data.get('kind'),
        breaking=data.get('breaking'),
        audience_id=data.get('audience_id'),
        audience_name=data.get('audience_name'),
        integration_provider_id=data.get('integration_provider_id'),
        tool=data.get('tool'),
        exposed_name=data.get('exposed_name'),
        from_=data.get('from'),
        to=data.get('to'),
        schema_changes=[mapManagementInstanceConnectorsFlowRollbackOutputDiffChangesSchemaChanges.from_dict(item) for item in data.get('schema_changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputDiffChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputDiff:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputDiff:
        return ManagementInstanceConnectorsFlowRollbackOutputDiff(
        breaking=data.get('breaking'),
        changes=[mapManagementInstanceConnectorsFlowRollbackOutputDiffChanges.from_dict(item) for item in data.get('changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputDiff, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputImpactGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputImpactGroups:
        return ManagementInstanceConnectorsFlowRollbackOutputImpactGroups(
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
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputImpactGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputImpact:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputImpact:
        return ManagementInstanceConnectorsFlowRollbackOutputImpact(
        object=data.get('object'),
        groups=[mapManagementInstanceConnectorsFlowRollbackOutputImpactGroups.from_dict(item) for item in data.get('groups', []) if item],
        entitlements_affected=data.get('entitlements_affected'),
        accounts_becoming_missing=data.get('accounts_becoming_missing'),
        accounts_becoming_dormant=data.get('accounts_becoming_dormant'),
        accounts_still_used_elsewhere=data.get('accounts_still_used_elsewhere'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputImpact, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutputWarnings:
        return ManagementInstanceConnectorsFlowRollbackOutputWarnings(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowRollbackOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackOutput:
        return ManagementInstanceConnectorsFlowRollbackOutput(
        object=data.get('object'),
        flow=mapManagementInstanceConnectorsFlowRollbackOutputFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        commit=mapManagementInstanceConnectorsFlowRollbackOutputCommit.from_dict(data.get('commit')) if data.get('commit') else None,
        diff=mapManagementInstanceConnectorsFlowRollbackOutputDiff.from_dict(data.get('diff')) if data.get('diff') else None,
        impact=mapManagementInstanceConnectorsFlowRollbackOutputImpact.from_dict(data.get('impact')) if data.get('impact') else None,
        warnings=[mapManagementInstanceConnectorsFlowRollbackOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsFlowRollbackBody:
    connector_flow_version_id: str
    message: Optional[str] = None
    confirm_breaking: Optional[bool] = None
    adopt_audience_ids: Optional[List[str]] = None


class mapManagementInstanceConnectorsFlowRollbackBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowRollbackBody:
        return ManagementInstanceConnectorsFlowRollbackBody(
        connector_flow_version_id=data.get('connector_flow_version_id'),
        message=data.get('message'),
        confirm_breaking=data.get('confirm_breaking'),
        adopt_audience_ids=data.get('adopt_audience_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowRollbackBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

