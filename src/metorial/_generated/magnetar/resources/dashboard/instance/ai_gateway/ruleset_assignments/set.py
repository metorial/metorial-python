from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItems:
    object: str
    id: str
    ruleset: DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset
    subject: DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject
    created_at: datetime
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsSetOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsSetOutput:
    object: str
    items: List[DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItems]
    pagination: DashboardInstanceAiGatewayRulesetAssignmentsSetOutputPagination


class mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset:
        return DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject:
        return DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItems:
        return DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsSetOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetOutputPagination:
        return DashboardInstanceAiGatewayRulesetAssignmentsSetOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsSetOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetOutput:
        return DashboardInstanceAiGatewayRulesetAssignmentsSetOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsSetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsSetBodySubject:
    kind: str
    id: str
@dataclass
class DashboardInstanceAiGatewayRulesetAssignmentsSetBody:
    subject: DashboardInstanceAiGatewayRulesetAssignmentsSetBodySubject
    ruleset_ids: List[str]


class mapDashboardInstanceAiGatewayRulesetAssignmentsSetBodySubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetBodySubject:
        return DashboardInstanceAiGatewayRulesetAssignmentsSetBodySubject(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsSetBodySubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetAssignmentsSetBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetBody:
        return DashboardInstanceAiGatewayRulesetAssignmentsSetBody(
        subject=mapDashboardInstanceAiGatewayRulesetAssignmentsSetBodySubject.from_dict(data.get('subject')) if data.get('subject') else None,
        ruleset_ids=data.get('ruleset_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetAssignmentsSetBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

