from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConsumerDeviceSettingsUpdateOutput:
    object: str
    instance_id: str
    ai_tool_detection_enabled: bool
    connection_mode: str
    privacy_notice_accepted_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class mapManagementInstanceConsumerDeviceSettingsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumerDeviceSettingsUpdateOutput:
        return ManagementInstanceConsumerDeviceSettingsUpdateOutput(
        object=data.get('object'),
        instance_id=data.get('instance_id'),
        ai_tool_detection_enabled=data.get('ai_tool_detection_enabled'),
        connection_mode=data.get('connection_mode'),
        privacy_notice_accepted_at=datetime.fromisoformat(data.get('privacy_notice_accepted_at').replace('Z', '+00:00')) if data.get('privacy_notice_accepted_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumerDeviceSettingsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConsumerDeviceSettingsUpdateBody:
    ai_tool_detection_enabled: Optional[bool] = None
    privacy_notice_accepted: Optional[bool] = None
    connection_mode: Optional[str] = None


class mapManagementInstanceConsumerDeviceSettingsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConsumerDeviceSettingsUpdateBody:
        return ManagementInstanceConsumerDeviceSettingsUpdateBody(
        ai_tool_detection_enabled=data.get('ai_tool_detection_enabled'),
        privacy_notice_accepted=data.get('privacy_notice_accepted'),
        connection_mode=data.get('connection_mode')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConsumerDeviceSettingsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

