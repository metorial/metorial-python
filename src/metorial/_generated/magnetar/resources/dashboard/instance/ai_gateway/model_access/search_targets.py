from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayModelAccessSearchTargetsOutputItems:
    object: str
    kind: str
    slug: str
    name: str
    lab_slug: Optional[str] = None
    logo_url: Optional[str] = None
    model_count: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessSearchTargetsOutput:
    object: str
    items: List[DashboardInstanceAiGatewayModelAccessSearchTargetsOutputItems]


class mapDashboardInstanceAiGatewayModelAccessSearchTargetsOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessSearchTargetsOutputItems:
        return DashboardInstanceAiGatewayModelAccessSearchTargetsOutputItems(
        object=data.get('object'),
        kind=data.get('kind'),
        slug=data.get('slug'),
        name=data.get('name'),
        lab_slug=data.get('lab_slug'),
        logo_url=data.get('logo_url'),
        model_count=data.get('model_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessSearchTargetsOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessSearchTargetsOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessSearchTargetsOutput:
        return DashboardInstanceAiGatewayModelAccessSearchTargetsOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayModelAccessSearchTargetsOutputItems.from_dict(item) for item in data.get('items', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessSearchTargetsOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayModelAccessSearchTargetsQuery:
    query: Optional[str] = None
    kind: Optional[Union[str, List[str]]] = None
    limit: Optional[float] = None


class mapDashboardInstanceAiGatewayModelAccessSearchTargetsQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessSearchTargetsQuery:
        return DashboardInstanceAiGatewayModelAccessSearchTargetsQuery(
        query=data.get('query'),
        kind=data.get('kind'),
        limit=data.get('limit')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessSearchTargetsQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

