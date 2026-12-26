from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile] = None


class mapDashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
        return DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
        return DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput:
        return DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapDashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapDashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

