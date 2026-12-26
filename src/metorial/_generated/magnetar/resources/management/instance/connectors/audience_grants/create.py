from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsAudienceGrantsCreateOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsAudienceGrantsCreateOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ManagementInstanceConnectorsAudienceGrantsCreateOutputAudience
    consumer_group: ManagementInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup
    created_at: datetime


class mapManagementInstanceConnectorsAudienceGrantsCreateOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsCreateOutputAudience:
        return ManagementInstanceConnectorsAudienceGrantsCreateOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsCreateOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup:
        return ManagementInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsCreateOutput:
        return ManagementInstanceConnectorsAudienceGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapManagementInstanceConnectorsAudienceGrantsCreateOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapManagementInstanceConnectorsAudienceGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsAudienceGrantsCreateBody:
    audience_id: str
    consumer_group_id: str


class mapManagementInstanceConnectorsAudienceGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsCreateBody:
        return ManagementInstanceConnectorsAudienceGrantsCreateBody(
        audience_id=data.get('audience_id'),
        consumer_group_id=data.get('consumer_group_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

