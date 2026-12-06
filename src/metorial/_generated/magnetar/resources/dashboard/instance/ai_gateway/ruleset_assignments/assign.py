from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItems:
    object: str
    id: str
    ruleset: DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset
    subject: DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject
    created_at: datetime
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsAssignOutput:
    object: str
    items: List[DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItems]
    pagination: DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputPagination


class mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
        return DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject:
        return DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItems:
        return DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputPagination:
        return DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsAssignOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignOutput:
        return DashboardInstanceAiGatewayRulesetAssignmentsAssignOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsAssignOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsAssignBodySubjects:
    kind: str
    id: str
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsAssignBody:
    subjects: List[DashboardInstanceAiGatewayRulesetAssignmentsAssignBodySubjects]


class mapDashboardInstanceAiGatewayRulesetAssignmentsAssignBodySubjects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignBodySubjects:
        return DashboardInstanceAiGatewayRulesetAssignmentsAssignBodySubjects(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsAssignBodySubjects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsAssignBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignBody:
        return DashboardInstanceAiGatewayRulesetAssignmentsAssignBody(
        subjects=[mapDashboardInstanceAiGatewayRulesetAssignmentsAssignBodySubjects.from_dict(item) for item in data.get('subjects', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsAssignBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

