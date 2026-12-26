from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerServersCreateOutputAccount:
    id: str
    status: str
    type: str
    label: Optional[str] = None
@dataclass
class ConsumerServersCreateOutputUrls:
    oauth: Optional[str] = None
    direct: Optional[str] = None
@dataclass
class ConsumerServersCreateOutput:
    object: str
    id: str
    status: str
    account: ConsumerServersCreateOutputAccount
    credentials: str
    urls: ConsumerServersCreateOutputUrls
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None


class mapConsumerServersCreateOutputAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersCreateOutputAccount:
        return ConsumerServersCreateOutputAccount(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        type=data.get('type')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersCreateOutputAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersCreateOutputUrls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersCreateOutputUrls:
        return ConsumerServersCreateOutputUrls(
        oauth=data.get('oauth'),
        direct=data.get('direct')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersCreateOutputUrls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersCreateOutput:
        return ConsumerServersCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        account=mapConsumerServersCreateOutputAccount.from_dict(data.get('account')) if data.get('account') else None,
        credentials=data.get('credentials'),
        urls=mapConsumerServersCreateOutputUrls.from_dict(data.get('urls')) if data.get('urls') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerServersCreateBody:
    account_id: str
    connector_id: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None


class mapConsumerServersCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersCreateBody:
        return ConsumerServersCreateBody(
        account_id=data.get('account_id'),
        connector_id=data.get('connector_id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

