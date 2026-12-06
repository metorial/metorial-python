from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayCachePurgeOutput:
    object: str
    purged_count: float
    token_id: Optional[str] = None


class mapDashboardInstanceAiGatewayCachePurgeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCachePurgeOutput:
        return DashboardInstanceAiGatewayCachePurgeOutput(
        object=data.get('object'),
        token_id=data.get('token_id'),
        purged_count=data.get('purged_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCachePurgeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayCachePurgeBody:
    token_id: Optional[str] = None


class mapDashboardInstanceAiGatewayCachePurgeBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCachePurgeBody:
        return DashboardInstanceAiGatewayCachePurgeBody(
        token_id=data.get('token_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCachePurgeBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

