from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowPublishOutputFlowDraftProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ConnectorsFlowPublishOutputFlowDraft:
    object: str
    document: Dict[str, Any]
    revision: float
    problems: List[ConnectorsFlowPublishOutputFlowDraftProblems]
    has_unpublished_changes: bool
    updated_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowPublishOutputFlowCurrentVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowPublishOutputFlow:
    object: str
    connector_id: str
    mode: str
    status: str
    draft: ConnectorsFlowPublishOutputFlowDraft
    id: Optional[str] = None
    current_version: Optional[ConnectorsFlowPublishOutputFlowCurrentVersion] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowPublishOutputCommitVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowPublishOutputCommitPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ConnectorsFlowPublishOutputCommit:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[ConnectorsFlowPublishOutputCommitVersion] = None
    previous_version: Optional[ConnectorsFlowPublishOutputCommitPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
@dataclass
class ConnectorsFlowPublishOutputDiffChangesSchemaChanges:
    field: str
    path: str
    change: str
    breaking: bool
@dataclass
class ConnectorsFlowPublishOutputDiffChanges:
    kind: str
    breaking: bool
    audience_id: Optional[str] = None
    audience_name: Optional[str] = None
    integration_provider_id: Optional[str] = None
    tool: Optional[Dict[str, Any]] = None
    exposed_name: Optional[str] = None
    from_: Optional[str] = None
    to: Optional[str] = None
    schema_changes: Optional[List[ConnectorsFlowPublishOutputDiffChangesSchemaChanges]] = None
@dataclass
class ConnectorsFlowPublishOutputDiff:
    breaking: bool
    changes: List[ConnectorsFlowPublishOutputDiffChanges]
@dataclass
class ConnectorsFlowPublishOutputImpactGroups:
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
class ConnectorsFlowPublishOutputImpact:
    object: str
    groups: List[ConnectorsFlowPublishOutputImpactGroups]
    entitlements_affected: float
    accounts_becoming_missing: float
    accounts_becoming_dormant: float
    accounts_still_used_elsewhere: float
    truncated: bool
@dataclass
class ConnectorsFlowPublishOutputWarnings:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ConnectorsFlowPublishOutput:
    object: str
    flow: ConnectorsFlowPublishOutputFlow
    commit: ConnectorsFlowPublishOutputCommit
    diff: ConnectorsFlowPublishOutputDiff
    warnings: List[ConnectorsFlowPublishOutputWarnings]
    impact: Optional[ConnectorsFlowPublishOutputImpact] = None


class mapConnectorsFlowPublishOutputFlowDraftProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputFlowDraftProblems:
        return ConnectorsFlowPublishOutputFlowDraftProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputFlowDraftProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputFlowDraft:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputFlowDraft:
        return ConnectorsFlowPublishOutputFlowDraft(
        object=data.get('object'),
        document=data.get('document'),
        revision=data.get('revision'),
        problems=[mapConnectorsFlowPublishOutputFlowDraftProblems.from_dict(item) for item in data.get('problems', []) if item],
        has_unpublished_changes=data.get('has_unpublished_changes'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputFlowDraft, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputFlowCurrentVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputFlowCurrentVersion:
        return ConnectorsFlowPublishOutputFlowCurrentVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputFlowCurrentVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputFlow:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputFlow:
        return ConnectorsFlowPublishOutputFlow(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        mode=data.get('mode'),
        status=data.get('status'),
        draft=mapConnectorsFlowPublishOutputFlowDraft.from_dict(data.get('draft')) if data.get('draft') else None,
        current_version=mapConnectorsFlowPublishOutputFlowCurrentVersion.from_dict(data.get('current_version')) if data.get('current_version') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputFlow, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputCommitVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputCommitVersion:
        return ConnectorsFlowPublishOutputCommitVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputCommitVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputCommitPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputCommitPreviousVersion:
        return ConnectorsFlowPublishOutputCommitPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputCommitPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputCommit:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputCommit:
        return ConnectorsFlowPublishOutputCommit(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapConnectorsFlowPublishOutputCommitVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapConnectorsFlowPublishOutputCommitPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputCommit, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputDiffChangesSchemaChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputDiffChangesSchemaChanges:
        return ConnectorsFlowPublishOutputDiffChangesSchemaChanges(
        field=data.get('field'),
        path=data.get('path'),
        change=data.get('change'),
        breaking=data.get('breaking')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputDiffChangesSchemaChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputDiffChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputDiffChanges:
        return ConnectorsFlowPublishOutputDiffChanges(
        kind=data.get('kind'),
        breaking=data.get('breaking'),
        audience_id=data.get('audience_id'),
        audience_name=data.get('audience_name'),
        integration_provider_id=data.get('integration_provider_id'),
        tool=data.get('tool'),
        exposed_name=data.get('exposed_name'),
        from_=data.get('from'),
        to=data.get('to'),
        schema_changes=[mapConnectorsFlowPublishOutputDiffChangesSchemaChanges.from_dict(item) for item in data.get('schema_changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputDiffChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputDiff:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputDiff:
        return ConnectorsFlowPublishOutputDiff(
        breaking=data.get('breaking'),
        changes=[mapConnectorsFlowPublishOutputDiffChanges.from_dict(item) for item in data.get('changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputDiff, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputImpactGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputImpactGroups:
        return ConnectorsFlowPublishOutputImpactGroups(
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
    def to_dict(value: Union[ConnectorsFlowPublishOutputImpactGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputImpact:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputImpact:
        return ConnectorsFlowPublishOutputImpact(
        object=data.get('object'),
        groups=[mapConnectorsFlowPublishOutputImpactGroups.from_dict(item) for item in data.get('groups', []) if item],
        entitlements_affected=data.get('entitlements_affected'),
        accounts_becoming_missing=data.get('accounts_becoming_missing'),
        accounts_becoming_dormant=data.get('accounts_becoming_dormant'),
        accounts_still_used_elsewhere=data.get('accounts_still_used_elsewhere'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputImpact, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutputWarnings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutputWarnings:
        return ConnectorsFlowPublishOutputWarnings(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutputWarnings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishOutput:
        return ConnectorsFlowPublishOutput(
        object=data.get('object'),
        flow=mapConnectorsFlowPublishOutputFlow.from_dict(data.get('flow')) if data.get('flow') else None,
        commit=mapConnectorsFlowPublishOutputCommit.from_dict(data.get('commit')) if data.get('commit') else None,
        diff=mapConnectorsFlowPublishOutputDiff.from_dict(data.get('diff')) if data.get('diff') else None,
        impact=mapConnectorsFlowPublishOutputImpact.from_dict(data.get('impact')) if data.get('impact') else None,
        warnings=[mapConnectorsFlowPublishOutputWarnings.from_dict(item) for item in data.get('warnings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsFlowPublishBody:
    expected_revision: float
    message: Optional[str] = None
    confirm_breaking: Optional[bool] = None
    adopt_audience_ids: Optional[List[str]] = None


class mapConnectorsFlowPublishBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishBody:
        return ConnectorsFlowPublishBody(
        expected_revision=data.get('expected_revision'),
        message=data.get('message'),
        confirm_breaking=data.get('confirm_breaking'),
        adopt_audience_ids=data.get('adopt_audience_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

