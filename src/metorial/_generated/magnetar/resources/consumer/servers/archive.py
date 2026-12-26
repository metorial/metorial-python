from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerServersArchiveOutputAccount:
    id: str
    status: str
    type: str
    label: Optional[str] = None
@dataclass
class ConsumerServersArchiveOutputUrls:
    oauth: Optional[str] = None
    direct: Optional[str] = None
@dataclass
class ConsumerServersArchiveOutput:
    object: str
    id: str
    status: str
    account: ConsumerServersArchiveOutputAccount
    credentials: str
    urls: ConsumerServersArchiveOutputUrls
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None


class mapConsumerServersArchiveOutputAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersArchiveOutputAccount:
        return ConsumerServersArchiveOutputAccount(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        type=data.get('type')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersArchiveOutputAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersArchiveOutputUrls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersArchiveOutputUrls:
        return ConsumerServersArchiveOutputUrls(
        oauth=data.get('oauth'),
        direct=data.get('direct')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersArchiveOutputUrls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersArchiveOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersArchiveOutput:
        return ConsumerServersArchiveOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        account=mapConsumerServersArchiveOutputAccount.from_dict(data.get('account')) if data.get('account') else None,
        credentials=data.get('credentials'),
        urls=mapConsumerServersArchiveOutputUrls.from_dict(data.get('urls')) if data.get('urls') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersArchiveOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

