from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile] = None


class mapManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup:
        return ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile:
        return ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutput:
        return ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

