from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsAudienceConsumerCountGetOutput:
    object: str
    connector_id: str
    audience_ids: List[str]
    consumer_count: float
    consumer_group_count: float


class mapConnectorsAudienceConsumerCountGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceConsumerCountGetOutput:
        return ConnectorsAudienceConsumerCountGetOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        audience_ids=data.get('audience_ids', []),
        consumer_count=data.get('consumer_count'),
        consumer_group_count=data.get('consumer_group_count')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceConsumerCountGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsAudienceConsumerCountGetQuery:
    audience_id: Union[str, List[str]]


class mapConnectorsAudienceConsumerCountGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceConsumerCountGetQuery:
        return ConnectorsAudienceConsumerCountGetQuery(
        audience_id=data.get('audience_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceConsumerCountGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

