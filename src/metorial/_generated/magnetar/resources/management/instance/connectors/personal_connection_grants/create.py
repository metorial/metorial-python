from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile] = None


class mapManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
        return ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
        return ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutput:
        return ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapManagementInstanceConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsCreateBody:
    consumer_group_id: Optional[str] = None
    consumer_profile_id: Optional[str] = None


class mapManagementInstanceConnectorsPersonalConnectionGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsCreateBody:
        return ManagementInstanceConnectorsPersonalConnectionGrantsCreateBody(
        consumer_group_id=data.get('consumer_group_id'),
        consumer_profile_id=data.get('consumer_profile_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

