from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiToolsListOutputItemsMaker:
    id: str
    name: str
@dataclass
class ManagementInstanceAiToolsListOutputItemsPolicy:
    status: str
    note: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiToolsListOutputItems:
    object: str
    key: str
    name: str
    description: str
    maker: ManagementInstanceAiToolsListOutputItemsMaker
    surfaces: List[str]
    policy: ManagementInstanceAiToolsListOutputItemsPolicy
    device_count: float
    people_count: float
    website: Optional[str] = None
    last_seen_at: Optional[datetime] = None
    actively_used: Optional[bool] = None
    last_used_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiToolsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiToolsListOutput:
    object: str
    items: List[ManagementInstanceAiToolsListOutputItems]
    pagination: ManagementInstanceAiToolsListOutputPagination


class mapManagementInstanceAiToolsListOutputItemsMaker:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiToolsListOutputItemsMaker:
        return ManagementInstanceAiToolsListOutputItemsMaker(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiToolsListOutputItemsMaker, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiToolsListOutputItemsPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiToolsListOutputItemsPolicy:
        return ManagementInstanceAiToolsListOutputItemsPolicy(
        status=data.get('status'),
        note=data.get('note'),
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiToolsListOutputItemsPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiToolsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiToolsListOutputItems:
        return ManagementInstanceAiToolsListOutputItems(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        maker=mapManagementInstanceAiToolsListOutputItemsMaker.from_dict(data.get('maker')) if data.get('maker') else None,
        website=data.get('website'),
        surfaces=data.get('surfaces', []),
        policy=mapManagementInstanceAiToolsListOutputItemsPolicy.from_dict(data.get('policy')) if data.get('policy') else None,
        device_count=data.get('device_count'),
        people_count=data.get('people_count'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        actively_used=data.get('actively_used'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiToolsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiToolsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiToolsListOutputPagination:
        return ManagementInstanceAiToolsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiToolsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiToolsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiToolsListOutput:
        return ManagementInstanceAiToolsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiToolsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiToolsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiToolsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiToolsListQuery:
    policy_status: Optional[Union[str, List[str]]] = None
    detected: Optional[bool] = None


class mapManagementInstanceAiToolsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiToolsListQuery:
        return ManagementInstanceAiToolsListQuery(
        policy_status=data.get('policy_status'),
        detected=data.get('detected')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiToolsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

