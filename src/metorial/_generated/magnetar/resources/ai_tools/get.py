from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiToolsGetOutputMaker:
    id: str
    name: str
@dataclass
class AiToolsGetOutputPolicy:
    status: str
    note: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class AiToolsGetOutput:
    object: str
    key: str
    name: str
    description: str
    maker: AiToolsGetOutputMaker
    surfaces: List[str]
    policy: AiToolsGetOutputPolicy
    device_count: float
    people_count: float
    website: Optional[str] = None
    last_seen_at: Optional[datetime] = None
    actively_used: Optional[bool] = None
    last_used_at: Optional[datetime] = None


class mapAiToolsGetOutputMaker:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsGetOutputMaker:
        return AiToolsGetOutputMaker(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiToolsGetOutputMaker, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsGetOutputPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsGetOutputPolicy:
        return AiToolsGetOutputPolicy(
        status=data.get('status'),
        note=data.get('note'),
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolsGetOutputPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsGetOutput:
        return AiToolsGetOutput(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        maker=mapAiToolsGetOutputMaker.from_dict(data.get('maker')) if data.get('maker') else None,
        website=data.get('website'),
        surfaces=data.get('surfaces', []),
        policy=mapAiToolsGetOutputPolicy.from_dict(data.get('policy')) if data.get('policy') else None,
        device_count=data.get('device_count'),
        people_count=data.get('people_count'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        actively_used=data.get('actively_used'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

