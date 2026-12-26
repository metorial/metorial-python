from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsRejectOutput:
    object: str
    id: str
    consumer_authorization_id: str
    kind: str
    status: str
    integration_name: str
    enable_tools: List[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableTools]
    disable_tools: List[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableTools]
    enable_skills: List[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableSkills]
    disable_skills: List[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableSkills]
    requested_from: str
    expires_at: datetime
    created_at: datetime
    updated_at: datetime
    tool_mode: Optional[str] = None
    skill_mode: Optional[str] = None
    decided_at: Optional[datetime] = None


class mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableTools:
        return ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableTools:
        return ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableSkills:
        return ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableSkills:
        return ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsRejectOutput:
        return ConsumerMagicMcpManagerAccessChangeRequestsRejectOutput(
        object=data.get('object'),
        id=data.get('id'),
        consumer_authorization_id=data.get('consumer_authorization_id'),
        kind=data.get('kind'),
        status=data.get('status'),
        integration_name=data.get('integration_name'),
        tool_mode=data.get('tool_mode'),
        enable_tools=[mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableTools.from_dict(item) for item in data.get('enable_tools', []) if item],
        disable_tools=[mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableTools.from_dict(item) for item in data.get('disable_tools', []) if item],
        skill_mode=data.get('skill_mode'),
        enable_skills=[mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputEnableSkills.from_dict(item) for item in data.get('enable_skills', []) if item],
        disable_skills=[mapConsumerMagicMcpManagerAccessChangeRequestsRejectOutputDisableSkills.from_dict(item) for item in data.get('disable_skills', []) if item],
        requested_from=data.get('requested_from'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsRejectOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerMagicMcpManagerAccessChangeRequestsRejectBody:
    token: str


class mapConsumerMagicMcpManagerAccessChangeRequestsRejectBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerAccessChangeRequestsRejectBody:
        return ConsumerMagicMcpManagerAccessChangeRequestsRejectBody(
        token=data.get('token')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerAccessChangeRequestsRejectBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

