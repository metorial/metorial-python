from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsUnassignOutputItems:
    object: str
    id: str
    ruleset: AiGatewayRulesetAssignmentsUnassignOutputItemsRuleset
    subject: AiGatewayRulesetAssignmentsUnassignOutputItemsSubject
    created_at: datetime
@dataclass
class AiGatewayRulesetAssignmentsUnassignOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayRulesetAssignmentsUnassignOutput:
    object: str
    items: List[AiGatewayRulesetAssignmentsUnassignOutputItems]
    pagination: AiGatewayRulesetAssignmentsUnassignOutputPagination


class mapAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
        return AiGatewayRulesetAssignmentsUnassignOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsUnassignOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
        return AiGatewayRulesetAssignmentsUnassignOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsUnassignOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsUnassignOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsUnassignOutputItems:
        return AiGatewayRulesetAssignmentsUnassignOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapAiGatewayRulesetAssignmentsUnassignOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsUnassignOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsUnassignOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsUnassignOutputPagination:
        return AiGatewayRulesetAssignmentsUnassignOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsUnassignOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsUnassignOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsUnassignOutput:
        return AiGatewayRulesetAssignmentsUnassignOutput(
        object=data.get('object'),
        items=[mapAiGatewayRulesetAssignmentsUnassignOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayRulesetAssignmentsUnassignOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsUnassignOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayRulesetAssignmentsUnassignBodySubjects:
    kind: str
    id: str
@dataclass
class AiGatewayRulesetAssignmentsUnassignBody:
    subjects: List[AiGatewayRulesetAssignmentsUnassignBodySubjects]


class mapAiGatewayRulesetAssignmentsUnassignBodySubjects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsUnassignBodySubjects:
        return AiGatewayRulesetAssignmentsUnassignBodySubjects(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsUnassignBodySubjects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetAssignmentsUnassignBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetAssignmentsUnassignBody:
        return AiGatewayRulesetAssignmentsUnassignBody(
        subjects=[mapAiGatewayRulesetAssignmentsUnassignBodySubjects.from_dict(item) for item in data.get('subjects', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetAssignmentsUnassignBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

