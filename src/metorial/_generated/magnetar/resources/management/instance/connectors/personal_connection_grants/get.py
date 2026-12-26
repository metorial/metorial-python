from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceConnectorsPersonalConnectionGrantsGetOutput:
    object: str
    id: str
    connector_id: str
    consumer_group: ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup
    created_at: datetime
    consumer_profile: Optional[ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile] = None


class mapManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup:
        return ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile:
        return ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsPersonalConnectionGrantsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsPersonalConnectionGrantsGetOutput:
        return ManagementInstanceConnectorsPersonalConnectionGrantsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        consumer_group=mapManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapManagementInstanceConnectorsPersonalConnectionGrantsGetOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsPersonalConnectionGrantsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

