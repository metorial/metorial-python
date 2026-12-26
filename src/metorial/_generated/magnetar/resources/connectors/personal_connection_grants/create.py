from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ConnectorsPersonalConnectionGrantsCreateOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: ConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile] = None


class mapConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup:
        return ConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile:
        return ConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsCreateOutput:
        return ConnectorsPersonalConnectionGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapConnectorsPersonalConnectionGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapConnectorsPersonalConnectionGrantsCreateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsPersonalConnectionGrantsCreateBody:
    consumer_group_id: Optional[str] = None
    consumer_profile_id: Optional[str] = None


class mapConnectorsPersonalConnectionGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsCreateBody:
        return ConnectorsPersonalConnectionGrantsCreateBody(
        consumer_group_id=data.get('consumer_group_id'),
        consumer_profile_id=data.get('consumer_profile_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

