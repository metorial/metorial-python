from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsListOutputItems:
    object: str
    id: str
    ruleset: ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset
    subject: ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject
    created_at: datetime
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsListOutput:
    object: str
    items: List[ManagementInstanceAiGatewayRulesetAssignmentsListOutputItems]
    pagination: ManagementInstanceAiGatewayRulesetAssignmentsListOutputPagination


class mapManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset:
        return ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject:
        return ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsListOutputItems:
        return ManagementInstanceAiGatewayRulesetAssignmentsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapManagementInstanceAiGatewayRulesetAssignmentsListOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsListOutputPagination:
        return ManagementInstanceAiGatewayRulesetAssignmentsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsListOutput:
        return ManagementInstanceAiGatewayRulesetAssignmentsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayRulesetAssignmentsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayRulesetAssignmentsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    ruleset_id: Optional[str] = None
    subject_kind: Optional[str] = None
    subject_id: Optional[str] = None


class mapManagementInstanceAiGatewayRulesetAssignmentsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsListQuery:
        return ManagementInstanceAiGatewayRulesetAssignmentsListQuery(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

