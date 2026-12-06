from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayModelAccessSearchTargetsOutputItems:
    object: str
    kind: str
    slug: str
    name: str
    lab_slug: Optional[str] = None
    logo_url: Optional[str] = None
    model_count: Optional[float] = None
@dataclass
class AiGatewayModelAccessSearchTargetsOutput:
    object: str
    items: List[AiGatewayModelAccessSearchTargetsOutputItems]


class mapAiGatewayModelAccessSearchTargetsOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessSearchTargetsOutputItems:
        return AiGatewayModelAccessSearchTargetsOutputItems(
        object=data.get('object'),
        kind=data.get('kind'),
        slug=data.get('slug'),
        name=data.get('name'),
        lab_slug=data.get('lab_slug'),
        logo_url=data.get('logo_url'),
        model_count=data.get('model_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessSearchTargetsOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessSearchTargetsOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessSearchTargetsOutput:
        return AiGatewayModelAccessSearchTargetsOutput(
        object=data.get('object'),
        items=[mapAiGatewayModelAccessSearchTargetsOutputItems.from_dict(item) for item in data.get('items', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessSearchTargetsOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayModelAccessSearchTargetsQuery:
    query: Optional[str] = None
    kind: Optional[Union[str, List[str]]] = None
    limit: Optional[float] = None


class mapAiGatewayModelAccessSearchTargetsQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessSearchTargetsQuery:
        return AiGatewayModelAccessSearchTargetsQuery(
        query=data.get('query'),
        kind=data.get('kind'),
        limit=data.get('limit')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessSearchTargetsQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

