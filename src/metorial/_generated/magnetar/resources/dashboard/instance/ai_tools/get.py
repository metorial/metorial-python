from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiToolsGetOutputMaker:
    id: str
    name: str
@dataclass
class DashboardInstanceAiToolsGetOutputPolicy:
    status: str
    note: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiToolsGetOutput:
    object: str
    key: str
    name: str
    description: str
    maker: DashboardInstanceAiToolsGetOutputMaker
    surfaces: List[str]
    policy: DashboardInstanceAiToolsGetOutputPolicy
    device_count: float
    people_count: float
    website: Optional[str] = None
    last_seen_at: Optional[datetime] = None
    actively_used: Optional[bool] = None
    last_used_at: Optional[datetime] = None


class mapDashboardInstanceAiToolsGetOutputMaker:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsGetOutputMaker:
        return DashboardInstanceAiToolsGetOutputMaker(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsGetOutputMaker, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiToolsGetOutputPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsGetOutputPolicy:
        return DashboardInstanceAiToolsGetOutputPolicy(
        status=data.get('status'),
        note=data.get('note'),
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsGetOutputPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiToolsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiToolsGetOutput:
        return DashboardInstanceAiToolsGetOutput(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        maker=mapDashboardInstanceAiToolsGetOutputMaker.from_dict(data.get('maker')) if data.get('maker') else None,
        website=data.get('website'),
        surfaces=data.get('surfaces', []),
        policy=mapDashboardInstanceAiToolsGetOutputPolicy.from_dict(data.get('policy')) if data.get('policy') else None,
        device_count=data.get('device_count'),
        people_count=data.get('people_count'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        actively_used=data.get('actively_used'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiToolsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

