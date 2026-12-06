from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiToolsListOutputItemsMaker:
    id: str
    name: str
@dataclass
class DashboardInstanceAiToolsListOutputItemsPolicy:
    status: str
    note: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiToolsListOutputItems:
    object: str
    key: str
    name: str
    description: str
    maker: DashboardInstanceAiToolsListOutputItemsMaker
    surfaces: List[str]
    policy: DashboardInstanceAiToolsListOutputItemsPolicy
    device_count: float
    people_count: float
    website: Optional[str] = None
    last_seen_at: Optional[datetime] = None
    actively_used: Optional[bool] = None
    last_used_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiToolsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiToolsListOutput:
    object: str
    items: List[DashboardInstanceAiToolsListOutputItems]
    pagination: DashboardInstanceAiToolsListOutputPagination


class mapDashboardInstanceAiToolsListOutputItemsMaker:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsListOutputItemsMaker:
        return DashboardInstanceAiToolsListOutputItemsMaker(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsListOutputItemsMaker, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiToolsListOutputItemsPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsListOutputItemsPolicy:
        return DashboardInstanceAiToolsListOutputItemsPolicy(
        status=data.get('status'),
        note=data.get('note'),
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsListOutputItemsPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiToolsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsListOutputItems:
        return DashboardInstanceAiToolsListOutputItems(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        maker=mapDashboardInstanceAiToolsListOutputItemsMaker.from_dict(data.get('maker')) if data.get('maker') else None,
        website=data.get('website'),
        surfaces=data.get('surfaces', []),
        policy=mapDashboardInstanceAiToolsListOutputItemsPolicy.from_dict(data.get('policy')) if data.get('policy') else None,
        device_count=data.get('device_count'),
        people_count=data.get('people_count'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        actively_used=data.get('actively_used'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiToolsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsListOutputPagination:
        return DashboardInstanceAiToolsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiToolsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsListOutput:
        return DashboardInstanceAiToolsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiToolsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiToolsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiToolsListQuery:
    policy_status: Optional[Union[str, List[str]]] = None
    detected: Optional[bool] = None


class mapDashboardInstanceAiToolsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsListQuery:
        return DashboardInstanceAiToolsListQuery(
        policy_status=data.get('policy_status'),
        detected=data.get('detected')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

