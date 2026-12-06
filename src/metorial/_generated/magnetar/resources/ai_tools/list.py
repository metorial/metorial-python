from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiToolsListOutputItemsMaker:
    id: str
    name: str
@dataclass
class AiToolsListOutputItemsPolicy:
    status: str
    note: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class AiToolsListOutputItems:
    object: str
    key: str
    name: str
    description: str
    maker: AiToolsListOutputItemsMaker
    surfaces: List[str]
    policy: AiToolsListOutputItemsPolicy
    device_count: float
    people_count: float
    website: Optional[str] = None
    last_seen_at: Optional[datetime] = None
    actively_used: Optional[bool] = None
    last_used_at: Optional[datetime] = None
@dataclass
class AiToolsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiToolsListOutput:
    object: str
    items: List[AiToolsListOutputItems]
    pagination: AiToolsListOutputPagination


class mapAiToolsListOutputItemsMaker:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsListOutputItemsMaker:
        return AiToolsListOutputItemsMaker(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiToolsListOutputItemsMaker, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsListOutputItemsPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsListOutputItemsPolicy:
        return AiToolsListOutputItemsPolicy(
        status=data.get('status'),
        note=data.get('note'),
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolsListOutputItemsPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsListOutputItems:
        return AiToolsListOutputItems(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        maker=mapAiToolsListOutputItemsMaker.from_dict(data.get('maker')) if data.get('maker') else None,
        website=data.get('website'),
        surfaces=data.get('surfaces', []),
        policy=mapAiToolsListOutputItemsPolicy.from_dict(data.get('policy')) if data.get('policy') else None,
        device_count=data.get('device_count'),
        people_count=data.get('people_count'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        actively_used=data.get('actively_used'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsListOutputPagination:
        return AiToolsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiToolsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsListOutput:
        return AiToolsListOutput(
        object=data.get('object'),
        items=[mapAiToolsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiToolsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiToolsListQuery:
    policy_status: Optional[Union[str, List[str]]] = None
    detected: Optional[bool] = None


class mapAiToolsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsListQuery:
        return AiToolsListQuery(
        policy_status=data.get('policy_status'),
        detected=data.get('detected')
        )

    @staticmethod
    def to_dict(value: Union[AiToolsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

