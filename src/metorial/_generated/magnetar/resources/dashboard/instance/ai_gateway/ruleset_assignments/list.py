from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsListOutputItems:
    object: str
    id: str
    ruleset: DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset
    subject: DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject
    created_at: datetime
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsListOutput:
    object: str
    items: List[DashboardInstanceAiGatewayRulesetAssignmentsListOutputItems]
    pagination: DashboardInstanceAiGatewayRulesetAssignmentsListOutputPagination


class mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset:
        return DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject:
        return DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsListOutputItems:
        return DashboardInstanceAiGatewayRulesetAssignmentsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsListOutputPagination:
        return DashboardInstanceAiGatewayRulesetAssignmentsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsListOutput:
        return DashboardInstanceAiGatewayRulesetAssignmentsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayRulesetAssignmentsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    ruleset_id: Optional[str] = None
    subject_kind: Optional[str] = None
    subject_id: Optional[str] = None


class mapDashboardInstanceAiGatewayRulesetAssignmentsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsListQuery:
        return DashboardInstanceAiGatewayRulesetAssignmentsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        ruleset_id=data.get('ruleset_id'),
        subject_kind=data.get('subject_kind'),
        subject_id=data.get('subject_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

