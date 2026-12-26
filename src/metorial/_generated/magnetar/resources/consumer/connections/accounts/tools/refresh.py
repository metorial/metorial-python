from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsAccountsToolsRefreshOutputToolsInputSchema:
    type: str
    schema: Dict[str, Any]
@dataclass
class ConsumerConnectionsAccountsToolsRefreshOutputToolsOutputSchema:
    type: str
    schema: Dict[str, Any]
@dataclass
class ConsumerConnectionsAccountsToolsRefreshOutputToolsTags:
    destructive: Optional[bool] = None
    read_only: Optional[bool] = None
@dataclass
class ConsumerConnectionsAccountsToolsRefreshOutputTools:
    object: str
    id: str
    type: str
    key: str
    name: str
    capabilities: Dict[str, Any]
    constraints: List[str]
    instructions: List[str]
    tool_category_keys: List[str]
    specification_id: str
    provider_id: str
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    input_schema: Optional[ConsumerConnectionsAccountsToolsRefreshOutputToolsInputSchema] = None
    output_schema: Optional[ConsumerConnectionsAccountsToolsRefreshOutputToolsOutputSchema] = None
    tags: Optional[ConsumerConnectionsAccountsToolsRefreshOutputToolsTags] = None
@dataclass
class ConsumerConnectionsAccountsToolsRefreshOutputToolCategories:
    object: str
    key: str
    name: str
    tool_count: float
    description: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsAccountsToolsRefreshOutput:
    object: str
    status: str
    is_refreshing: bool
    tools: List[ConsumerConnectionsAccountsToolsRefreshOutputTools]
    tool_categories: List[ConsumerConnectionsAccountsToolsRefreshOutputToolCategories]
    discovered_at: Optional[datetime] = None


class mapConsumerConnectionsAccountsToolsRefreshOutputToolsInputSchema:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsRefreshOutputToolsInputSchema:
        return ConsumerConnectionsAccountsToolsRefreshOutputToolsInputSchema(
        type=data.get('type'),
        schema=data.get('schema')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsRefreshOutputToolsInputSchema, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsRefreshOutputToolsOutputSchema:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsRefreshOutputToolsOutputSchema:
        return ConsumerConnectionsAccountsToolsRefreshOutputToolsOutputSchema(
        type=data.get('type'),
        schema=data.get('schema')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsRefreshOutputToolsOutputSchema, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsRefreshOutputToolsTags:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsRefreshOutputToolsTags:
        return ConsumerConnectionsAccountsToolsRefreshOutputToolsTags(
        destructive=data.get('destructive'),
        read_only=data.get('read_only')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsRefreshOutputToolsTags, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsRefreshOutputTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsRefreshOutputTools:
        return ConsumerConnectionsAccountsToolsRefreshOutputTools(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        capabilities=data.get('capabilities'),
        constraints=data.get('constraints', []),
        instructions=data.get('instructions', []),
        input_schema=mapConsumerConnectionsAccountsToolsRefreshOutputToolsInputSchema.from_dict(data.get('input_schema')) if data.get('input_schema') else None,
        output_schema=mapConsumerConnectionsAccountsToolsRefreshOutputToolsOutputSchema.from_dict(data.get('output_schema')) if data.get('output_schema') else None,
        tags=mapConsumerConnectionsAccountsToolsRefreshOutputToolsTags.from_dict(data.get('tags')) if data.get('tags') else None,
        tool_category_keys=data.get('tool_category_keys', []),
        specification_id=data.get('specification_id'),
        provider_id=data.get('provider_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsRefreshOutputTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsRefreshOutputToolCategories:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsRefreshOutputToolCategories:
        return ConsumerConnectionsAccountsToolsRefreshOutputToolCategories(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        image_url=data.get('image_url'),
        tool_count=data.get('tool_count')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsRefreshOutputToolCategories, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsRefreshOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsRefreshOutput:
        return ConsumerConnectionsAccountsToolsRefreshOutput(
        object=data.get('object'),
        status=data.get('status'),
        is_refreshing=data.get('is_refreshing'),
        discovered_at=datetime.fromisoformat(data.get('discovered_at').replace('Z', '+00:00')) if data.get('discovered_at') else None,
        tools=[mapConsumerConnectionsAccountsToolsRefreshOutputTools.from_dict(item) for item in data.get('tools', []) if item],
        tool_categories=[mapConsumerConnectionsAccountsToolsRefreshOutputToolCategories.from_dict(item) for item in data.get('tool_categories', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsRefreshOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

