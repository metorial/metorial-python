from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItems:
    object: str
    id: str
    ruleset: ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset
    subject: ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject
    created_at: datetime
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsAssignOutput:
    object: str
    items: List[ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItems]
    pagination: ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputPagination


class mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset:
        return ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject:
        return ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItems:
        return ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputPagination:
        return ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsAssignOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsAssignOutput:
        return ManagementInstanceAiGatewayRulesetAssignmentsAssignOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayRulesetAssignmentsAssignOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsAssignOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsAssignBodySubjects:
    kind: str
    id: str
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsAssignBody:
    subjects: List[ManagementInstanceAiGatewayRulesetAssignmentsAssignBodySubjects]


class mapManagementInstanceAiGatewayRulesetAssignmentsAssignBodySubjects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsAssignBodySubjects:
        return ManagementInstanceAiGatewayRulesetAssignmentsAssignBodySubjects(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsAssignBodySubjects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsAssignBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsAssignBody:
        return ManagementInstanceAiGatewayRulesetAssignmentsAssignBody(
        subjects=[mapManagementInstanceAiGatewayRulesetAssignmentsAssignBodySubjects.from_dict(item) for item in data.get('subjects', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsAssignBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

