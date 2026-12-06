from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiToolsPolicyUpdateOutputMaker:
    id: str
    name: str
@dataclass
class AiToolsPolicyUpdateOutputPolicy:
    status: str
    note: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class AiToolsPolicyUpdateOutput:
    object: str
    key: str
    name: str
    description: str
    maker: AiToolsPolicyUpdateOutputMaker
    surfaces: List[str]
    policy: AiToolsPolicyUpdateOutputPolicy
    device_count: float
    people_count: float
    website: Optional[str] = None
    last_seen_at: Optional[datetime] = None
    actively_used: Optional[bool] = None
    last_used_at: Optional[datetime] = None


class mapAiToolsPolicyUpdateOutputMaker:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsPolicyUpdateOutputMaker:
        return AiToolsPolicyUpdateOutputMaker(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiToolsPolicyUpdateOutputMaker, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsPolicyUpdateOutputPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsPolicyUpdateOutputPolicy:
        return AiToolsPolicyUpdateOutputPolicy(
        status=data.get('status'),
        note=data.get('note'),
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolsPolicyUpdateOutputPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolsPolicyUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsPolicyUpdateOutput:
        return AiToolsPolicyUpdateOutput(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        maker=mapAiToolsPolicyUpdateOutputMaker.from_dict(data.get('maker')) if data.get('maker') else None,
        website=data.get('website'),
        surfaces=data.get('surfaces', []),
        policy=mapAiToolsPolicyUpdateOutputPolicy.from_dict(data.get('policy')) if data.get('policy') else None,
        device_count=data.get('device_count'),
        people_count=data.get('people_count'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        actively_used=data.get('actively_used'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolsPolicyUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiToolsPolicyUpdateBody:
    status: Optional[str] = None
    note: Optional[str] = None


class mapAiToolsPolicyUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolsPolicyUpdateBody:
        return AiToolsPolicyUpdateBody(
        status=data.get('status'),
        note=data.get('note')
        )

    @staticmethod
    def to_dict(value: Union[AiToolsPolicyUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

