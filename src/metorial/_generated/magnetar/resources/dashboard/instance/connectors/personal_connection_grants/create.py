from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile] = None


class mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
        return DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
        return DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput:
        return DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsPersonalConnectionGrantsCreateBody:
    consumer_group_id: Optional[str] = None
    consumer_profile_id: Optional[str] = None


class mapDashboardInstanceConnectorsPersonalConnectionGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsPersonalConnectionGrantsCreateBody:
        return DashboardInstanceConnectorsPersonalConnectionGrantsCreateBody(
        consumer_group_id=data.get('consumer_group_id'),
        consumer_profile_id=data.get('consumer_profile_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsPersonalConnectionGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

