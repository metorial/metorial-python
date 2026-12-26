from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges:
    field: str
    path: str
    change: str
    breaking: bool
@dataclass
class DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChanges:
    kind: str
    breaking: bool
    audience_id: Optional[str] = None
    audience_name: Optional[str] = None
    integration_provider_id: Optional[str] = None
    tool: Optional[Dict[str, Any]] = None
    exposed_name: Optional[str] = None
    from_: Optional[str] = None
    to: Optional[str] = None
    schema_changes: Optional[List[DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges]] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiff:
    breaking: bool
    changes: List[DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChanges]
@dataclass
class DashboardInstanceConnectorsFlowPublishPreviewGetOutputProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpactGroups:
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
class DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpact:
    object: str
    groups: List[DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpactGroups]
    entitlements_affected: float
    accounts_becoming_missing: float
    accounts_becoming_dormant: float
    accounts_still_used_elsewhere: float
    truncated: bool
@dataclass
class DashboardInstanceConnectorsFlowPublishPreviewGetOutputAdoptionRequired:
    object: str
    audience_id: str
    grant_count: float
    consumer_group_count: float
@dataclass
class DashboardInstanceConnectorsFlowPublishPreviewGetOutput:
    object: str
    connector_id: str
    draft_revision: float
    can_publish: bool
    problems: List[DashboardInstanceConnectorsFlowPublishPreviewGetOutputProblems]
    adoption_required: List[DashboardInstanceConnectorsFlowPublishPreviewGetOutputAdoptionRequired]
    diff: Optional[DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiff] = None
    impact: Optional[DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpact] = None


class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges(
        field=data.get('field'),
        path=data.get('path'),
        change=data.get('change'),
        breaking=data.get('breaking')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChanges:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChanges(
        kind=data.get('kind'),
        breaking=data.get('breaking'),
        audience_id=data.get('audience_id'),
        audience_name=data.get('audience_name'),
        integration_provider_id=data.get('integration_provider_id'),
        tool=data.get('tool'),
        exposed_name=data.get('exposed_name'),
        from_=data.get('from'),
        to=data.get('to'),
        schema_changes=[mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges.from_dict(item) for item in data.get('schema_changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputDiff:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiff:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiff(
        breaking=data.get('breaking'),
        changes=[mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputDiffChanges.from_dict(item) for item in data.get('changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutputDiff, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutputProblems:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutputProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutputProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputImpactGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpactGroups:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpactGroups(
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
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpactGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputImpact:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpact:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpact(
        object=data.get('object'),
        groups=[mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputImpactGroups.from_dict(item) for item in data.get('groups', []) if item],
        entitlements_affected=data.get('entitlements_affected'),
        accounts_becoming_missing=data.get('accounts_becoming_missing'),
        accounts_becoming_dormant=data.get('accounts_becoming_dormant'),
        accounts_still_used_elsewhere=data.get('accounts_still_used_elsewhere'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutputImpact, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputAdoptionRequired:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutputAdoptionRequired:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutputAdoptionRequired(
        object=data.get('object'),
        audience_id=data.get('audience_id'),
        grant_count=data.get('grant_count'),
        consumer_group_count=data.get('consumer_group_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutputAdoptionRequired, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPublishPreviewGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPublishPreviewGetOutput:
        return DashboardInstanceConnectorsFlowPublishPreviewGetOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        draft_revision=data.get('draft_revision'),
        can_publish=data.get('can_publish'),
        diff=mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputDiff.from_dict(data.get('diff')) if data.get('diff') else None,
        problems=[mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputProblems.from_dict(item) for item in data.get('problems', []) if item],
        impact=mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputImpact.from_dict(data.get('impact')) if data.get('impact') else None,
        adoption_required=[mapDashboardInstanceConnectorsFlowPublishPreviewGetOutputAdoptionRequired.from_dict(item) for item in data.get('adoption_required', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPublishPreviewGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

