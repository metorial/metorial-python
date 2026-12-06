from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayTokensCreateOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayTokensCreateOutput:
    object: str
    id: str
    name: str
    prefix: str
    secret_redacted: str
    metadata: Dict[str, str]
    created_at: datetime
    secret: Optional[str] = None
    consumer: Optional[AiGatewayTokensCreateOutputConsumer] = None
    last_used_at: Optional[datetime] = None
    last_used_user_agent: Optional[str] = None
    expires_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None


class mapAiGatewayTokensCreateOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayTokensCreateOutputConsumer:
        return AiGatewayTokensCreateOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayTokensCreateOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayTokensCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayTokensCreateOutput:
        return AiGatewayTokensCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix'),
        secret_redacted=data.get('secret_redacted'),
        secret=data.get('secret'),
        consumer=mapAiGatewayTokensCreateOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        metadata=data.get('metadata'),
        last_used_at=datetime.fromisoformat(data.get('last_used_at').replace('Z', '+00:00')) if data.get('last_used_at') else None,
        last_used_user_agent=data.get('last_used_user_agent'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        revoked_at=datetime.fromisoformat(data.get('revoked_at').replace('Z', '+00:00')) if data.get('revoked_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayTokensCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayTokensCreateBody:
    name: str
    consumer_id: Optional[str] = None
    ruleset_ids: Optional[List[str]] = None
    metadata: Optional[Dict[str, str]] = None
    expires_at: Optional[datetime] = None


class mapAiGatewayTokensCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayTokensCreateBody:
        return AiGatewayTokensCreateBody(
        name=data.get('name'),
        consumer_id=data.get('consumer_id'),
        ruleset_ids=data.get('ruleset_ids', []),
        metadata=data.get('metadata'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayTokensCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

