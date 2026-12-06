from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCachePurgeOutput:
    object: str
    purged_count: float
    token_id: Optional[str] = None


class mapAiGatewayCachePurgeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCachePurgeOutput:
        return AiGatewayCachePurgeOutput(
        object=data.get('object'),
        token_id=data.get('token_id'),
        purged_count=data.get('purged_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCachePurgeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCachePurgeBody:
    token_id: Optional[str] = None


class mapAiGatewayCachePurgeBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCachePurgeBody:
        return AiGatewayCachePurgeBody(
        token_id=data.get('token_id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCachePurgeBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

