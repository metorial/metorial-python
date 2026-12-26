from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ConnectorsPersonalConnectionGrantsDeleteOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: ConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile] = None


class mapConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
        return ConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
        return ConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsDeleteOutput:
        return ConnectorsPersonalConnectionGrantsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

