from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerMagicMcpManagerActionsRunOutputError:
    code: str
    message: str
@dataclass
class ConsumerMagicMcpManagerActionsRunOutput:
    object: str
    ok: bool
    result: Any
    state: Any
    change: Any
    token: Optional[str] = None
    error: Optional[ConsumerMagicMcpManagerActionsRunOutputError] = None


class mapConsumerMagicMcpManagerActionsRunOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerActionsRunOutputError:
        return ConsumerMagicMcpManagerActionsRunOutputError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerActionsRunOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerActionsRunOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerActionsRunOutput:
        return ConsumerMagicMcpManagerActionsRunOutput(
        object=data.get('object'),
        ok=data.get('ok'),
        result=data.get('result'),
        state=data.get('state'),
        token=data.get('token'),
        change=data.get('change'),
        error=mapConsumerMagicMcpManagerActionsRunOutputError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerActionsRunOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerMagicMcpManagerActionsRunBody:
    token: str
    method: str
    params: Optional[Dict[str, Any]] = None
    idempotency_key: Optional[str] = None


class mapConsumerMagicMcpManagerActionsRunBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerActionsRunBody:
        return ConsumerMagicMcpManagerActionsRunBody(
        token=data.get('token'),
        method=data.get('method'),
        params=data.get('params'),
        idempotency_key=data.get('idempotency_key')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerActionsRunBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

