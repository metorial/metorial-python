from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsAudienceGrantsDeleteOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsAudienceGrantsDeleteOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ManagementInstanceConnectorsAudienceGrantsDeleteOutputAudience
    consumer_group: ManagementInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup
    created_at: datetime


class mapManagementInstanceConnectorsAudienceGrantsDeleteOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsDeleteOutputAudience:
        return ManagementInstanceConnectorsAudienceGrantsDeleteOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsDeleteOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup:
        return ManagementInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsDeleteOutput:
        return ManagementInstanceConnectorsAudienceGrantsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapManagementInstanceConnectorsAudienceGrantsDeleteOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapManagementInstanceConnectorsAudienceGrantsDeleteOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

