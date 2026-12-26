from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsGetOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile] = None


class mapDashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
        return DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
        return DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPersonalConnectionGrantsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsGetOutput:
        return DashboardInstanceConnectorsPersonalConnectionGrantsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapDashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapDashboardInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

