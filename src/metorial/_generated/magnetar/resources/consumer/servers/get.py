from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerServersGetOutputAccount:
    id: str
    status: str
    type: str
    label: Optional[str] = None
@dataclass
class ConsumerServersGetOutputUrls:
    oauth: Optional[str] = None
    direct: Optional[str] = None
@dataclass
class ConsumerServersGetOutput:
    object: str
    id: str
    status: str
    account: ConsumerServersGetOutputAccount
    credentials: str
    urls: ConsumerServersGetOutputUrls
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
    connector_id: Optional[str] = None
    integration_id: Optional[str] = None


class mapConsumerServersGetOutputAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersGetOutputAccount:
        return ConsumerServersGetOutputAccount(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        type=data.get('type')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersGetOutputAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersGetOutputUrls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersGetOutputUrls:
        return ConsumerServersGetOutputUrls(
        oauth=data.get('oauth'),
        direct=data.get('direct')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersGetOutputUrls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerServersGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerServersGetOutput:
        return ConsumerServersGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        account=mapConsumerServersGetOutputAccount.from_dict(data.get('account')) if data.get('account') else None,
        credentials=data.get('credentials'),
        urls=mapConsumerServersGetOutputUrls.from_dict(data.get('urls')) if data.get('urls') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerServersGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

