from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetAssignmentsSetOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsSetOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsSetOutputItems:
    object: str
    id: str
    ruleset: AiGatewayRulesetAssignmentsSetOutputItemsRuleset
    subject: AiGatewayRulesetAssignmentsSetOutputItemsSubject
    created_at: datetime
@dataclass
class AiGatewayRulesetAssignmentsSetOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsSetOutput:
    object: str
    items: List[AiGatewayRulesetAssignmentsSetOutputItems]
    pagination: AiGatewayRulesetAssignmentsSetOutputPagination


class mapAiGatewayRulesetAssignmentsSetOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsSetOutputItemsRuleset:
        return AiGatewayRulesetAssignmentsSetOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsSetOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsSetOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsSetOutputItemsSubject:
        return AiGatewayRulesetAssignmentsSetOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsSetOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsSetOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsSetOutputItems:
        return AiGatewayRulesetAssignmentsSetOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapAiGatewayRulesetAssignmentsSetOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapAiGatewayRulesetAssignmentsSetOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsSetOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsSetOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsSetOutputPagination:
        return AiGatewayRulesetAssignmentsSetOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsSetOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsSetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsSetOutput:
        return AiGatewayRulesetAssignmentsSetOutput(
        object=data.get('object'),
        items=[mapAiGatewayRulesetAssignmentsSetOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayRulesetAssignmentsSetOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsSetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayRulesetAssignmentsSetBodySubject:
    kind: str
    id: str
@dataclass
class AiGatewayRulesetAssignmentsSetBody:
    subject: AiGatewayRulesetAssignmentsSetBodySubject
    ruleset_ids: List[str]


class mapAiGatewayRulesetAssignmentsSetBodySubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsSetBodySubject:
        return AiGatewayRulesetAssignmentsSetBodySubject(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsSetBodySubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsSetBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsSetBody:
        return AiGatewayRulesetAssignmentsSetBody(
        subject=mapAiGatewayRulesetAssignmentsSetBodySubject.from_dict(data.get('subject')) if data.get('subject') else None,
        ruleset_ids=data.get('ruleset_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsSetBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

