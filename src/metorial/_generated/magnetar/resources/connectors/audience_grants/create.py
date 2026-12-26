from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsAudienceGrantsCreateOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ConnectorsAudienceGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsAudienceGrantsCreateOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ConnectorsAudienceGrantsCreateOutputAudience
    consumer_group: ConnectorsAudienceGrantsCreateOutputConsumerGroup
    created_at: datetime


class mapConnectorsAudienceGrantsCreateOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsCreateOutputAudience:
        return ConnectorsAudienceGrantsCreateOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsCreateOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsCreateOutputConsumerGroup:
        return ConnectorsAudienceGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsCreateOutput:
        return ConnectorsAudienceGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapConnectorsAudienceGrantsCreateOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapConnectorsAudienceGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsAudienceGrantsCreateBody:
    audience_id: str
    consumer_group_id: str


class mapConnectorsAudienceGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsCreateBody:
        return ConnectorsAudienceGrantsCreateBody(
        audience_id=data.get('audience_id'),
        consumer_group_id=data.get('consumer_group_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

