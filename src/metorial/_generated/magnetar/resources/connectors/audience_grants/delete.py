from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsAudienceGrantsDeleteOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ConnectorsAudienceGrantsDeleteOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsAudienceGrantsDeleteOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ConnectorsAudienceGrantsDeleteOutputAudience
    consumer_group: ConnectorsAudienceGrantsDeleteOutputConsumerGroup
    created_at: datetime


class mapConnectorsAudienceGrantsDeleteOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsDeleteOutputAudience:
        return ConnectorsAudienceGrantsDeleteOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsDeleteOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsDeleteOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsDeleteOutputConsumerGroup:
        return ConnectorsAudienceGrantsDeleteOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsDeleteOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsDeleteOutput:
        return ConnectorsAudienceGrantsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapConnectorsAudienceGrantsDeleteOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapConnectorsAudienceGrantsDeleteOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

