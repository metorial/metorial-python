from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsAudienceGrantsDeleteOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsAudienceGrantsDeleteOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: DashboardInstanceConnectorsAudienceGrantsDeleteOutputAudience
    consumer_group: DashboardInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup
    created_at: datetime


class mapDashboardInstanceConnectorsAudienceGrantsDeleteOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsDeleteOutputAudience:
        return DashboardInstanceConnectorsAudienceGrantsDeleteOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsDeleteOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup:
        return DashboardInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsDeleteOutput:
        return DashboardInstanceConnectorsAudienceGrantsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapDashboardInstanceConnectorsAudienceGrantsDeleteOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapDashboardInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

