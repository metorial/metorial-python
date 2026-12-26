from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsAudienceGrantsGetOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsAudienceGrantsGetOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsAudienceGrantsGetOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: DashboardInstanceConnectorsAudienceGrantsGetOutputAudience
    consumer_group: DashboardInstanceConnectorsAudienceGrantsGetOutputConsumerGroup
    created_at: datetime


class mapDashboardInstanceConnectorsAudienceGrantsGetOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsGetOutputAudience:
        return DashboardInstanceConnectorsAudienceGrantsGetOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsGetOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsGetOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsGetOutputConsumerGroup:
        return DashboardInstanceConnectorsAudienceGrantsGetOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsGetOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsAudienceGrantsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsAudienceGrantsGetOutput:
        return DashboardInstanceConnectorsAudienceGrantsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapDashboardInstanceConnectorsAudienceGrantsGetOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapDashboardInstanceConnectorsAudienceGrantsGetOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsAudienceGrantsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

