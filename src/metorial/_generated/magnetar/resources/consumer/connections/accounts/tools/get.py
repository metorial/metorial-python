from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConnectionsAccountsToolsGetOutputToolsInputSchema:
    type: str
    schema: Dict[str, Any]
@dataclass
class ConsumerConnectionsAccountsToolsGetOutputToolsOutputSchema:
    type: str
    schema: Dict[str, Any]
@dataclass
class ConsumerConnectionsAccountsToolsGetOutputToolsTags:
    destructive: Optional[bool] = None
    read_only: Optional[bool] = None
@dataclass
class ConsumerConnectionsAccountsToolsGetOutputTools:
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
    input_schema: Optional[ConsumerConnectionsAccountsToolsGetOutputToolsInputSchema] = None
    output_schema: Optional[ConsumerConnectionsAccountsToolsGetOutputToolsOutputSchema] = None
    tags: Optional[ConsumerConnectionsAccountsToolsGetOutputToolsTags] = None
@dataclass
class ConsumerConnectionsAccountsToolsGetOutputToolCategories:
    object: str
    key: str
    name: str
    tool_count: float
    description: Optional[str] = None
    image_url: Optional[str] = None
@dataclass
class ConsumerConnectionsAccountsToolsGetOutput:
    object: str
    status: str
    is_refreshing: bool
    tools: List[ConsumerConnectionsAccountsToolsGetOutputTools]
    tool_categories: List[ConsumerConnectionsAccountsToolsGetOutputToolCategories]
    discovered_at: Optional[datetime] = None


class mapConsumerConnectionsAccountsToolsGetOutputToolsInputSchema:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsGetOutputToolsInputSchema:
        return ConsumerConnectionsAccountsToolsGetOutputToolsInputSchema(
        type=data.get('type'),
        schema=data.get('schema')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsGetOutputToolsInputSchema, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsGetOutputToolsOutputSchema:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsGetOutputToolsOutputSchema:
        return ConsumerConnectionsAccountsToolsGetOutputToolsOutputSchema(
        type=data.get('type'),
        schema=data.get('schema')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsGetOutputToolsOutputSchema, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsGetOutputToolsTags:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsGetOutputToolsTags:
        return ConsumerConnectionsAccountsToolsGetOutputToolsTags(
        destructive=data.get('destructive'),
        read_only=data.get('read_only')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsGetOutputToolsTags, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsGetOutputTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsGetOutputTools:
        return ConsumerConnectionsAccountsToolsGetOutputTools(
        object=data.get('object'),
        id=data.get('id'),
        type=data.get('type'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        capabilities=data.get('capabilities'),
        constraints=data.get('constraints', []),
        instructions=data.get('instructions', []),
        input_schema=mapConsumerConnectionsAccountsToolsGetOutputToolsInputSchema.from_dict(data.get('input_schema')) if data.get('input_schema') else None,
        output_schema=mapConsumerConnectionsAccountsToolsGetOutputToolsOutputSchema.from_dict(data.get('output_schema')) if data.get('output_schema') else None,
        tags=mapConsumerConnectionsAccountsToolsGetOutputToolsTags.from_dict(data.get('tags')) if data.get('tags') else None,
        tool_category_keys=data.get('tool_category_keys', []),
        specification_id=data.get('specification_id'),
        provider_id=data.get('provider_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsGetOutputTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsGetOutputToolCategories:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsGetOutputToolCategories:
        return ConsumerConnectionsAccountsToolsGetOutputToolCategories(
        object=data.get('object'),
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        image_url=data.get('image_url'),
        tool_count=data.get('tool_count')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsGetOutputToolCategories, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConnectionsAccountsToolsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConnectionsAccountsToolsGetOutput:
        return ConsumerConnectionsAccountsToolsGetOutput(
        object=data.get('object'),
        status=data.get('status'),
        is_refreshing=data.get('is_refreshing'),
        discovered_at=datetime.fromisoformat(data.get('discovered_at').replace('Z', '+00:00')) if data.get('discovered_at') else None,
        tools=[mapConsumerConnectionsAccountsToolsGetOutputTools.from_dict(item) for item in data.get('tools', []) if item],
        tool_categories=[mapConsumerConnectionsAccountsToolsGetOutputToolCategories.from_dict(item) for item in data.get('tool_categories', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConnectionsAccountsToolsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

