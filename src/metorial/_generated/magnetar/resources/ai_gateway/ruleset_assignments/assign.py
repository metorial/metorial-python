from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsAssignOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsAssignOutputItems:
    object: str
    id: str
    ruleset: AiGatewayRulesetAssignmentsAssignOutputItemsRuleset
    subject: AiGatewayRulesetAssignmentsAssignOutputItemsSubject
    created_at: datetime
@dataclass
class AiGatewayRulesetAssignmentsAssignOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsAssignOutput:
    object: str
    items: List[AiGatewayRulesetAssignmentsAssignOutputItems]
    pagination: AiGatewayRulesetAssignmentsAssignOutputPagination


class mapAiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
        return AiGatewayRulesetAssignmentsAssignOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsAssignOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsAssignOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsAssignOutputItemsSubject:
        return AiGatewayRulesetAssignmentsAssignOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsAssignOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsAssignOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsAssignOutputItems:
        return AiGatewayRulesetAssignmentsAssignOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapAiGatewayRulesetAssignmentsAssignOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapAiGatewayRulesetAssignmentsAssignOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsAssignOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsAssignOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsAssignOutputPagination:
        return AiGatewayRulesetAssignmentsAssignOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsAssignOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsAssignOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsAssignOutput:
        return AiGatewayRulesetAssignmentsAssignOutput(
        object=data.get('object'),
        items=[mapAiGatewayRulesetAssignmentsAssignOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayRulesetAssignmentsAssignOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsAssignOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayRulesetAssignmentsAssignBodySubjects:
    kind: str
    id: str
@dataclass
class AiGatewayRulesetAssignmentsAssignBody:
    subjects: List[AiGatewayRulesetAssignmentsAssignBodySubjects]


class mapAiGatewayRulesetAssignmentsAssignBodySubjects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsAssignBodySubjects:
        return AiGatewayRulesetAssignmentsAssignBodySubjects(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsAssignBodySubjects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsAssignBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsAssignBody:
        return AiGatewayRulesetAssignmentsAssignBody(
        subjects=[mapAiGatewayRulesetAssignmentsAssignBodySubjects.from_dict(item) for item in data.get('subjects', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsAssignBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

