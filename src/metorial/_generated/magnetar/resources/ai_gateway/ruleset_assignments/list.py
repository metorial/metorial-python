from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetAssignmentsListOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsListOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsListOutputItems:
    object: str
    id: str
    ruleset: AiGatewayRulesetAssignmentsListOutputItemsRuleset
    subject: AiGatewayRulesetAssignmentsListOutputItemsSubject
    created_at: datetime
@dataclass
class AiGatewayRulesetAssignmentsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsListOutput:
    object: str
    items: List[AiGatewayRulesetAssignmentsListOutputItems]
    pagination: AiGatewayRulesetAssignmentsListOutputPagination


class mapAiGatewayRulesetAssignmentsListOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsListOutputItemsRuleset:
        return AiGatewayRulesetAssignmentsListOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsListOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsListOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsListOutputItemsSubject:
        return AiGatewayRulesetAssignmentsListOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsListOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsListOutputItems:
        return AiGatewayRulesetAssignmentsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapAiGatewayRulesetAssignmentsListOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapAiGatewayRulesetAssignmentsListOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsListOutputPagination:
        return AiGatewayRulesetAssignmentsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsListOutput:
        return AiGatewayRulesetAssignmentsListOutput(
        object=data.get('object'),
        items=[mapAiGatewayRulesetAssignmentsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayRulesetAssignmentsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayRulesetAssignmentsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    ruleset_id: Optional[str] = None
    subject_kind: Optional[str] = None
    subject_id: Optional[str] = None


class mapAiGatewayRulesetAssignmentsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsListQuery:
        return AiGatewayRulesetAssignmentsListQuery(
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
    def to_dict(value: Union[AiGatewayRulesetAssignmentsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

