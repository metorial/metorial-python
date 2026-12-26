from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsApplyOutput:
    object: str
    id: str
    consumer_authorization_id: str
    kind: str
    status: str
    integration_name: str
    enable_tools: List[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableTools]
    disable_tools: List[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableTools]
    enable_skills: List[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableSkills]
    disable_skills: List[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableSkills]
    requested_from: str
    expires_at: datetime
    created_at: datetime
    updated_at: datetime
    tool_mode: Optional[str] = None
    skill_mode: Optional[str] = None
    decided_at: Optional[datetime] = None


class mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableTools:
        return ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableTools:
        return ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableSkills:
        return ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableSkills:
        return ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsApplyOutput:
        return ConsumerMagicMcpManagerAccessChangeRequestsApplyOutput(
        object=data.get('object'),
        id=data.get('id'),
        consumer_authorization_id=data.get('consumer_authorization_id'),
        kind=data.get('kind'),
        status=data.get('status'),
        integration_name=data.get('integration_name'),
        tool_mode=data.get('tool_mode'),
        enable_tools=[mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableTools.from_dict(item) for item in data.get('enable_tools', []) if item],
        disable_tools=[mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableTools.from_dict(item) for item in data.get('disable_tools', []) if item],
        skill_mode=data.get('skill_mode'),
        enable_skills=[mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputEnableSkills.from_dict(item) for item in data.get('enable_skills', []) if item],
        disable_skills=[mapConsumerMagicMcpManagerAccessChangeRequestsApplyOutputDisableSkills.from_dict(item) for item in data.get('disable_skills', []) if item],
        requested_from=data.get('requested_from'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsApplyOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsApplyBody:
    token: str
    skip_future_confirmation: Optional[bool] = None


class mapConsumerMagicMcpManagerAccessChangeRequestsApplyBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsApplyBody:
        return ConsumerMagicMcpManagerAccessChangeRequestsApplyBody(
        token=data.get('token'),
        skip_future_confirmation=data.get('skip_future_confirmation')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsApplyBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

