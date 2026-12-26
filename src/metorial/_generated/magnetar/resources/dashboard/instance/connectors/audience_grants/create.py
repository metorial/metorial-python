from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsAudienceGrantsCreateOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsAudienceGrantsCreateOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: DashboardInstanceConnectorsAudienceGrantsCreateOutputAudience
    consumer_group: DashboardInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup
    created_at: datetime


class mapDashboardInstanceConnectorsAudienceGrantsCreateOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsCreateOutputAudience:
        return DashboardInstanceConnectorsAudienceGrantsCreateOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsCreateOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup:
        return DashboardInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsCreateOutput:
        return DashboardInstanceConnectorsAudienceGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapDashboardInstanceConnectorsAudienceGrantsCreateOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapDashboardInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsAudienceGrantsCreateBody:
    audience_id: str
    consumer_group_id: str


class mapDashboardInstanceConnectorsAudienceGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsCreateBody:
        return DashboardInstanceConnectorsAudienceGrantsCreateBody(
        audience_id=data.get('audience_id'),
        consumer_group_id=data.get('consumer_group_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

