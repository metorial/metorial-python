from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges:
    field: str
    path: str
    change: str
    breaking: bool
@dataclass
class ConnectorsFlowPublishPreviewGetOutputDiffChanges:
    kind: str
    breaking: bool
    audience_id: Optional[str] = None
    audience_name: Optional[str] = None
    integration_provider_id: Optional[str] = None
    tool: Optional[Dict[str, Any]] = None
    exposed_name: Optional[str] = None
    from_: Optional[str] = None
    to: Optional[str] = None
    schema_changes: Optional[List[ConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges]] = None
@dataclass
class ConnectorsFlowPublishPreviewGetOutputDiff:
    breaking: bool
    changes: List[ConnectorsFlowPublishPreviewGetOutputDiffChanges]
@dataclass
class ConnectorsFlowPublishPreviewGetOutputProblems:
    object: str
    severity: str
    code: str
    message: str
    node_id: Optional[str] = None
    edge_id: Optional[str] = None
@dataclass
class ConnectorsFlowPublishPreviewGetOutputImpactGroups:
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
class ConnectorsFlowPublishPreviewGetOutputImpact:
    object: str
    groups: List[ConnectorsFlowPublishPreviewGetOutputImpactGroups]
    entitlements_affected: float
    accounts_becoming_missing: float
    accounts_becoming_dormant: float
    accounts_still_used_elsewhere: float
    truncated: bool
@dataclass
class ConnectorsFlowPublishPreviewGetOutputAdoptionRequired:
    object: str
    audience_id: str
    grant_count: float
    consumer_group_count: float
@dataclass
class ConnectorsFlowPublishPreviewGetOutput:
    object: str
    connector_id: str
    draft_revision: float
    can_publish: bool
    problems: List[ConnectorsFlowPublishPreviewGetOutputProblems]
    adoption_required: List[ConnectorsFlowPublishPreviewGetOutputAdoptionRequired]
    diff: Optional[ConnectorsFlowPublishPreviewGetOutputDiff] = None
    impact: Optional[ConnectorsFlowPublishPreviewGetOutputImpact] = None


class mapConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges:
        return ConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges(
        field=data.get('field'),
        path=data.get('path'),
        change=data.get('change'),
        breaking=data.get('breaking')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishPreviewGetOutputDiffChanges:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutputDiffChanges:
        return ConnectorsFlowPublishPreviewGetOutputDiffChanges(
        kind=data.get('kind'),
        breaking=data.get('breaking'),
        audience_id=data.get('audience_id'),
        audience_name=data.get('audience_name'),
        integration_provider_id=data.get('integration_provider_id'),
        tool=data.get('tool'),
        exposed_name=data.get('exposed_name'),
        from_=data.get('from'),
        to=data.get('to'),
        schema_changes=[mapConnectorsFlowPublishPreviewGetOutputDiffChangesSchemaChanges.from_dict(item) for item in data.get('schema_changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutputDiffChanges, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishPreviewGetOutputDiff:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutputDiff:
        return ConnectorsFlowPublishPreviewGetOutputDiff(
        breaking=data.get('breaking'),
        changes=[mapConnectorsFlowPublishPreviewGetOutputDiffChanges.from_dict(item) for item in data.get('changes', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutputDiff, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishPreviewGetOutputProblems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutputProblems:
        return ConnectorsFlowPublishPreviewGetOutputProblems(
        object=data.get('object'),
        severity=data.get('severity'),
        code=data.get('code'),
        message=data.get('message'),
        node_id=data.get('node_id'),
        edge_id=data.get('edge_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutputProblems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishPreviewGetOutputImpactGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutputImpactGroups:
        return ConnectorsFlowPublishPreviewGetOutputImpactGroups(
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
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutputImpactGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishPreviewGetOutputImpact:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutputImpact:
        return ConnectorsFlowPublishPreviewGetOutputImpact(
        object=data.get('object'),
        groups=[mapConnectorsFlowPublishPreviewGetOutputImpactGroups.from_dict(item) for item in data.get('groups', []) if item],
        entitlements_affected=data.get('entitlements_affected'),
        accounts_becoming_missing=data.get('accounts_becoming_missing'),
        accounts_becoming_dormant=data.get('accounts_becoming_dormant'),
        accounts_still_used_elsewhere=data.get('accounts_still_used_elsewhere'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutputImpact, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishPreviewGetOutputAdoptionRequired:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutputAdoptionRequired:
        return ConnectorsFlowPublishPreviewGetOutputAdoptionRequired(
        object=data.get('object'),
        audience_id=data.get('audience_id'),
        grant_count=data.get('grant_count'),
        consumer_group_count=data.get('consumer_group_count')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutputAdoptionRequired, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPublishPreviewGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPublishPreviewGetOutput:
        return ConnectorsFlowPublishPreviewGetOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        draft_revision=data.get('draft_revision'),
        can_publish=data.get('can_publish'),
        diff=mapConnectorsFlowPublishPreviewGetOutputDiff.from_dict(data.get('diff')) if data.get('diff') else None,
        problems=[mapConnectorsFlowPublishPreviewGetOutputProblems.from_dict(item) for item in data.get('problems', []) if item],
        impact=mapConnectorsFlowPublishPreviewGetOutputImpact.from_dict(data.get('impact')) if data.get('impact') else None,
        adoption_required=[mapConnectorsFlowPublishPreviewGetOutputAdoptionRequired.from_dict(item) for item in data.get('adoption_required', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPublishPreviewGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

