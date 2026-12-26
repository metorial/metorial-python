from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsAudienceGrantsGetOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ConnectorsAudienceGrantsGetOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsAudienceGrantsGetOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ConnectorsAudienceGrantsGetOutputAudience
    consumer_group: ConnectorsAudienceGrantsGetOutputConsumerGroup
    created_at: datetime


class mapConnectorsAudienceGrantsGetOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsGetOutputAudience:
        return ConnectorsAudienceGrantsGetOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsGetOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsGetOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsGetOutputConsumerGroup:
        return ConnectorsAudienceGrantsGetOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsGetOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsAudienceGrantsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsAudienceGrantsGetOutput:
        return ConnectorsAudienceGrantsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapConnectorsAudienceGrantsGetOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapConnectorsAudienceGrantsGetOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsAudienceGrantsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

