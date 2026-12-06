from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItems:
    object: str
    id: str
    ruleset: DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset
    subject: DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject
    created_at: datetime
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput:
    object: str
    items: List[DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItems]
    pagination: DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination


class mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
        return DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
        return DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItems:
        return DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination:
        return DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput:
        return DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects:
    kind: str
    id: str
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsUnassignBody:
    subjects: List[DashboardInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects]


class mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects:
        return DashboardInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignBody:
        return DashboardInstanceAiGatewayRulesetAssignmentsUnassignBody(
        subjects=[mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects.from_dict(item) for item in data.get('subjects', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsUnassignBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

