from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerTokensCreateOutput:
    object: str
    id: str
    scope: str
    created_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
    server_id: Optional[str] = None
    secret: Optional[str] = None
    last_used_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None


class mapConsumerTokensCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerTokensCreateOutput:
        return ConsumerTokensCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        scope=data.get('scope'),
        server_id=data.get('server_id'),
        secret=data.get('secret'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerTokensCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerTokensCreateBody:
    name: str
    description: Optional[str] = None
    server_id: Optional[str] = None


class mapConsumerTokensCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerTokensCreateBody:
        return ConsumerTokensCreateBody(
        name=data.get('name'),
        description=data.get('description'),
        server_id=data.get('server_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerTokensCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

