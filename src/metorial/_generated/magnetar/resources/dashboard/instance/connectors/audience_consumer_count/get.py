from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsAudienceConsumerCountGetOutput:
    object: str
    connector_id: str
    audience_ids: List[str]
    consumer_count: float
    consumer_group_count: float


class mapDashboardInstanceConnectorsAudienceConsumerCountGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceConsumerCountGetOutput:
        return DashboardInstanceConnectorsAudienceConsumerCountGetOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        audience_ids=data.get('audience_ids', []),
        consumer_count=data.get('consumer_count'),
        consumer_group_count=data.get('consumer_group_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceConsumerCountGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsAudienceConsumerCountGetQuery:
    audience_id: Union[str, List[str]]


class mapDashboardInstanceConnectorsAudienceConsumerCountGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceConsumerCountGetQuery:
        return DashboardInstanceConnectorsAudienceConsumerCountGetQuery(
        audience_id=data.get('audience_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceConsumerCountGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

