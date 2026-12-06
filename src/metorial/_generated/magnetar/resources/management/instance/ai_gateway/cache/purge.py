from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayCachePurgeOutput:
    object: str
    purged_count: float
    token_id: Optional[str] = None


class mapManagementInstanceAiGatewayCachePurgeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCachePurgeOutput:
        return ManagementInstanceAiGatewayCachePurgeOutput(
        object=data.get('object'),
        token_id=data.get('token_id'),
        purged_count=data.get('purged_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCachePurgeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayCachePurgeBody:
    token_id: Optional[str] = None


class mapManagementInstanceAiGatewayCachePurgeBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCachePurgeBody:
        return ManagementInstanceAiGatewayCachePurgeBody(
        token_id=data.get('token_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCachePurgeBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

