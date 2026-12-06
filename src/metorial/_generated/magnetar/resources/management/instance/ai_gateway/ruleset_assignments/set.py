from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset:
    id: str
    kind: str
    priority: float
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject:
    kind: str
    id: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItems:
    object: str
    id: str
    ruleset: ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset
    subject: ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject
    created_at: datetime
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsSetOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsSetOutput:
    object: str
    items: List[ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItems]
    pagination: ManagementInstanceAiGatewayRulesetAssignmentsSetOutputPagination


class mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset:
        return ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        priority=data.get('priority')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject:
        return ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject(
        kind=data.get('kind'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItems:
        return ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        ruleset=mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsRuleset.from_dict(data.get('ruleset')) if data.get('ruleset') else None,
        subject=mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputItemsSubject.from_dict(data.get('subject')) if data.get('subject') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsSetOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsSetOutputPagination:
        return ManagementInstanceAiGatewayRulesetAssignmentsSetOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsSetOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsSetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsSetOutput:
        return ManagementInstanceAiGatewayRulesetAssignmentsSetOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayRulesetAssignmentsSetOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsSetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsSetBodySubject:
    kind: str
    id: str
@dataclass
class ManagementInstanceAiGatewayRulesetAssignmentsSetBody:
    subject: ManagementInstanceAiGatewayRulesetAssignmentsSetBodySubject
    ruleset_ids: List[str]


class mapManagementInstanceAiGatewayRulesetAssignmentsSetBodySubject:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsSetBodySubject:
        return ManagementInstanceAiGatewayRulesetAssignmentsSetBodySubject(
        kind=data.get('kind'),
        id=data.get('id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsSetBodySubject, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetAssignmentsSetBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetAssignmentsSetBody:
        return ManagementInstanceAiGatewayRulesetAssignmentsSetBody(
        subject=mapManagementInstanceAiGatewayRulesetAssignmentsSetBodySubject.from_dict(data.get('subject')) if data.get('subject') else None,
        ruleset_ids=data.get('ruleset_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetAssignmentsSetBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

