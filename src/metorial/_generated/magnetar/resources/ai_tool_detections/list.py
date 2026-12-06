from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiToolDetectionsListOutputItems:
    object: str
    id: str
    tool_key: str
    tool_name: str
    state: str
    confidence: str
    signal_kinds: List[str]
    stale: bool
    first_seen_at: datetime
    last_seen_at: datetime
    policy_status: str
    consumer_device_id: str
    consumer_device_name: str
    consumer_device_os: str
    consumer_profile_id: str
    consumer_id: str
    consumer_name: str
    consumer_email: str
    version: Optional[str] = None
    gone_at: Optional[datetime] = None
    actively_used: Optional[bool] = None
    last_used_at: Optional[datetime] = None
@dataclass
class AiToolDetectionsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiToolDetectionsListOutput:
    object: str
    items: List[AiToolDetectionsListOutputItems]
    pagination: AiToolDetectionsListOutputPagination


class mapAiToolDetectionsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolDetectionsListOutputItems:
        return AiToolDetectionsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        tool_key=data.get('tool_key'),
        tool_name=data.get('tool_name'),
        state=data.get('state'),
        confidence=data.get('confidence'),
        signal_kinds=data.get('signal_kinds', []),
        version=data.get('version'),
        stale=data.get('stale'),
        first_seen_at=datetime.fromisoformat(data.get('first_seen_at').replace('Z', '+00:00')) if data.get('first_seen_at') else None,
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        policy_status=data.get('policy_status'),
        consumer_device_id=data.get('consumer_device_id'),
        consumer_device_name=data.get('consumer_device_name'),
        consumer_device_os=data.get('consumer_device_os'),
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_id=data.get('consumer_id'),
        consumer_name=data.get('consumer_name'),
        consumer_email=data.get('consumer_email'),
        gone_at=datetime.fromisoformat(data.get('gone_at').replace('Z', '+00:00')) if data.get('gone_at') else None,
        actively_used=data.get('actively_used'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolDetectionsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolDetectionsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolDetectionsListOutputPagination:
        return AiToolDetectionsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiToolDetectionsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiToolDetectionsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolDetectionsListOutput:
        return AiToolDetectionsListOutput(
        object=data.get('object'),
        items=[mapAiToolDetectionsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiToolDetectionsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiToolDetectionsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiToolDetectionsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    consumer_id: Optional[Union[str, List[str]]] = None
    consumer_profile_id: Optional[Union[str, List[str]]] = None
    consumer_device_id: Optional[Union[str, List[str]]] = None
    tool_key: Optional[Union[str, List[str]]] = None
    policy_status: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None


class mapAiToolDetectionsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiToolDetectionsListQuery:
        return AiToolDetectionsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        consumer_id=data.get('consumer_id'),
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_device_id=data.get('consumer_device_id'),
        tool_key=data.get('tool_key'),
        policy_status=data.get('policy_status'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[AiToolDetectionsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

