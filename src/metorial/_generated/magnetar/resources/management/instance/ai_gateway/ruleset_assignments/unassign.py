from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItems:
    object: str
    id: str
    ruleset: ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset
    subject: ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject
    created_at: datetime
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutput:
    object: str
    items: List[ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItems]
    pagination: ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination


class mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset:
        return ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject:
        return ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItems:
        return ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination:
        return ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutput:
        return ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayRulesetAssignmentsUnassignOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsUnassignOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects:
    kind: str
    id: str
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsUnassignBody:
    subjects: List[ManagementInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects]


class mapManagementInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects:
        return ManagementInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsUnassignBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsUnassignBody:
        return ManagementInstanceAiGatewayRulesetAssignmentsUnassignBody(
        subjects=[mapManagementInstanceAiGatewayRulesetAssignmentsUnassignBodySubjects.from_dict(item) for item in data.get('subjects', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsUnassignBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

