from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsAudienceGrantsGetOutputAudience:
    object: str
    id: str
    status: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsAudienceGrantsGetOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsAudienceGrantsGetOutput:
    object: str
    id: str
    connector_id: str
    audience_id: str
    audience: ManagementInstanceConnectorsAudienceGrantsGetOutputAudience
    consumer_group: ManagementInstanceConnectorsAudienceGrantsGetOutputConsumerGroup
    created_at: datetime


class mapManagementInstanceConnectorsAudienceGrantsGetOutputAudience:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsGetOutputAudience:
        return ManagementInstanceConnectorsAudienceGrantsGetOutputAudience(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsGetOutputAudience, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsGetOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsGetOutputConsumerGroup:
        return ManagementInstanceConnectorsAudienceGrantsGetOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsGetOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsAudienceGrantsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsAudienceGrantsGetOutput:
        return ManagementInstanceConnectorsAudienceGrantsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        audience_id=data.get('audience_id'),
        audience=mapManagementInstanceConnectorsAudienceGrantsGetOutputAudience.from_dict(data.get('audience')) if data.get('audience') else None,
        consumer_group=mapManagementInstanceConnectorsAudienceGrantsGetOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsAudienceGrantsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

