from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerServersUpdateOutputAccount:
    id: str
    status: str
    type: str
    label: Optional[str] = None
@dataclass
class ConsumerServersUpdateOutputUrls:
    oauth: Optional[str] = None
    direct: Optional[str] = None
@dataclass
class ConsumerServersUpdateOutput:
    object: str
    id: str
    status: str
    account: ConsumerServersUpdateOutputAccount
    credentials: str
    urls: ConsumerServersUpdateOutputUrls
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None


class mapConsumerServersUpdateOutputAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersUpdateOutputAccount:
        return ConsumerServersUpdateOutputAccount(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        type=data.get('type')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersUpdateOutputAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersUpdateOutputUrls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersUpdateOutputUrls:
        return ConsumerServersUpdateOutputUrls(
        oauth=data.get('oauth'),
        direct=data.get('direct')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersUpdateOutputUrls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersUpdateOutput:
        return ConsumerServersUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        account=mapConsumerServersUpdateOutputAccount.from_dict(data.get('account')) if data.get('account') else None,
        credentials=data.get('credentials'),
        urls=mapConsumerServersUpdateOutputUrls.from_dict(data.get('urls')) if data.get('urls') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerServersUpdateBody:
    name: Optional[str] = None
    description: Optional[str] = None


class mapConsumerServersUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersUpdateBody:
        return ConsumerServersUpdateBody(
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

