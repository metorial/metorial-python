from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ConnectorsPersonalConnectionGrantsGetOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: ConnectorsPersonalConnectionGrantsGetOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ConnectorsPersonalConnectionGrantsGetOutputConsumerProfile] = None


class mapConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
        return ConnectorsPersonalConnectionGrantsGetOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsGetOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
        return ConnectorsPersonalConnectionGrantsGetOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsGetOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsPersonalConnectionGrantsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsPersonalConnectionGrantsGetOutput:
        return ConnectorsPersonalConnectionGrantsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapConnectorsPersonalConnectionGrantsGetOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapConnectorsPersonalConnectionGrantsGetOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsPersonalConnectionGrantsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

